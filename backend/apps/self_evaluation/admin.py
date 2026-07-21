from django.contrib import admin
from .models import SelfAssessment, ChildAssessment, ModelConfig, FeatureModelAssignment, AnalyticsSnapshot

@admin.register(SelfAssessment)
class SelfAssessmentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "assessment_type", "score", "severity_level", "created_at")
    list_filter = ("assessment_type", "severity_level", "created_at")
    search_fields = ("user__username", "user__email")

@admin.register(ChildAssessment)
class ChildAssessmentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "assessment_type", "score", "severity_level", "created_at")
    list_filter = ("assessment_type", "severity_level", "created_at")
    search_fields = ("user__username",)

@admin.register(ModelConfig)
class ModelConfigAdmin(admin.ModelAdmin):
    list_display = ("name", "provider", "active", "temperature")
    list_filter = ("provider", "active")

@admin.register(FeatureModelAssignment)
class FeatureModelAssignmentAdmin(admin.ModelAdmin):
    list_display = ("feature_key", "model")


@admin.register(AnalyticsSnapshot)
class AnalyticsSnapshotAdmin(admin.ModelAdmin):
    list_display = ("snapshot_date", "category", "dimension", "label", "count", "percentage")
    list_filter = ("category", "dimension", "snapshot_date")
    search_fields = ("label",)
    readonly_fields = ("category", "dimension", "label", "count", "percentage", "total_in_category", "avg_score", "snapshot_date")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
