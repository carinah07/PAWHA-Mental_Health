from datetime import datetime
from collections import defaultdict

from django.db.models import Count, Avg, Q
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

from .models import SelfAssessment, ChildAssessment, AnalyticsSnapshot


SEVERITY_ORDER = {"Minimal": 0, "Mild": 1, "Moderate": 2, "Moderately Severe": 3, "Severe": 4,
                  "Normal": 0, "Borderline": 1, "Abnormal": 2, "Not classified": -1}

AGE_ORDER = {"Under 18": 0, "18-25": 1, "26-35": 2, "36-45": 3, "46-60": 4, "60+": 5}


def _parse_date(value):
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


def _apply_filters(queryset, params):
    start = _parse_date(params.get("start_date"))
    end = _parse_date(params.get("end_date"))
    age_group = params.get("age_group")
    sex = params.get("sex")
    location = params.get("location")
    assessment_type = params.get("assessment_type")

    if start:
        queryset = queryset.filter(created_at__date__gte=start)
    if end:
        queryset = queryset.filter(created_at__date__lte=end)
    if age_group:
        queryset = queryset.filter(age_group=age_group)
    if sex:
        queryset = queryset.filter(sex=sex)
    if location:
        queryset = queryset.filter(location__icontains=location)
    if assessment_type:
        queryset = queryset.filter(assessment_type=assessment_type)
    return queryset


def _demographic_breakdown(queryset):
    total = queryset.count()
    if total == 0:
        return {"total": 0, "age_groups": {}, "sex": {}, "locations": {}, "severity": {}, "avg_score": 0}

    age_groups = dict(queryset.values_list("age_group").annotate(count=Count("id")).order_by("-count"))
    sex_counts = dict(queryset.values_list("sex").annotate(count=Count("id")).order_by("-count"))
    locations = dict(queryset.values_list("location").annotate(count=Count("id")).order_by("-count")[:20])
    severity = dict(queryset.values_list("severity_level").annotate(count=Count("id")).order_by("-count"))
    avg_score = queryset.aggregate(avg=Avg("score"))["avg"] or 0

    return {
        "total": total,
        "age_groups": _sort_dict(age_groups, AGE_ORDER),
        "sex": sex_counts,
        "locations": locations,
        "severity": _sort_dict(severity, SEVERITY_ORDER),
        "avg_score": round(avg_score, 1),
        "age_groups_pct": {k: round(v / total * 100, 1) for k, v in _sort_dict(age_groups, AGE_ORDER).items()},
        "sex_pct": {k: round(v / total * 100, 1) for k, v in sex_counts.items()},
        "locations_pct": {k: round(v / total * 100, 1) for k, v in locations.items()},
        "severity_pct": {k: round(v / total * 100, 1) for k, v in _sort_dict(severity, SEVERITY_ORDER).items()},
    }


def _sort_dict(d, order):
    sorted_items = sorted(d.items(), key=lambda x: order.get(x[0], 999))
    return dict(sorted_items)


def _save_snapshot(category, data):
    dims = {
        "age_group": ("age_groups", "age_groups_pct"),
        "sex": ("sex", "sex_pct"),
        "severity": ("severity", "severity_pct"),
        "location": ("locations", "locations_pct"),
    }
    for dim, (count_key, pct_key) in dims.items():
        for label, count in data.get(count_key, {}).items():
            pct = data.get(pct_key, {}).get(label, 0)
            AnalyticsSnapshot.objects.create(
                category=category,
                dimension=dim,
                label=str(label),
                count=count,
                percentage=pct,
                total_in_category=data["total"],
                avg_score=data["avg_score"],
            )


def get_analytics_data(params=None):
    if params is None:
        params = {}

    self_qs = _apply_filters(SelfAssessment.objects.all(), params)
    child_qs = _apply_filters(ChildAssessment.objects.all(), params)

    self_data = _demographic_breakdown(self_qs)
    child_data = _demographic_breakdown(child_qs)

    _save_snapshot("self", self_data)
    _save_snapshot("child", child_data)

    return {"self_assessments": self_data, "child_assessments": child_data, "filters": params}


def _add_table(doc, headers, rows, caption=None):
    if caption:
        doc.add_paragraph(caption)
    if not rows:
        doc.add_paragraph("No data available.")
        return
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Light Shading Accent 1"
    for i, h in enumerate(headers):
        table.rows[0].cells[i].text = h
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            table.rows[r_idx + 1].cells[c_idx].text = str(val)


def build_analytics_report(params=None):
    data = get_analytics_data(params)
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    heading = doc.add_heading("MindCare Community Mental Health Analytics Report", level=0)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph(f"Generated: {datetime.now().strftime('%d %B %Y, %H:%M')}")
    filter_str = _format_filters(params)
    if filter_str:
        doc.add_paragraph(f"Filters applied: {filter_str}")
    doc.add_paragraph("")

    for label, key in [("Self-Assessments (PHQ-9 / GAD-7)", "self_assessments"),
                        ("Child Assessments (SDQ)", "child_assessments")]:
        section_data = data[key]
        doc.add_heading(label, level=1)
        doc.add_paragraph(f"Total assessments: {section_data['total']}")
        doc.add_paragraph(f"Average score: {section_data['avg_score']}")

        if section_data["age_groups"]:
            _add_table(doc,
                ["Age Group", "Count"],
                [(k, v) for k, v in section_data["age_groups"].items()],
                "Breakdown by Age Group")
        if section_data["sex"]:
            _add_table(doc,
                ["Sex", "Count"],
                [(k, v) for k, v in section_data["sex"].items()],
                "Breakdown by Sex")
        if section_data["locations"]:
            _add_table(doc,
                ["Location", "Count"],
                [(k, v) for k, v in section_data["locations"].items()],
                "Top Locations")

        doc.add_paragraph("")

    doc.add_heading("Important Notice", level=1)
    doc.add_paragraph(
        "This report contains aggregated, anonymized community mental health data. "
        "No personally identifiable information is included. This data is intended to "
        "help mental health sectors understand community needs and allocate resources effectively."
    )

    import io
    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer


def _format_filters(params):
    parts = []
    for k, v in params.items():
        if v:
            parts.append(f"{k}: {v}")
    return ", ".join(parts) if parts else ""