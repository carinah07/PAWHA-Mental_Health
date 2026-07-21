<template>
  <div class="admin-page">
    <header class="navbar">
      <div class="nav-left">
        <h2 class="brand-name">MindCare Admin</h2>
      </div>
      <nav class="nav-links">
        <span class="user-greeting">{{ $t('welcome_user') }}, {{ auth.displayName }}</span>
        <a @click="handleLogout" class="nav-link">{{ $t('logout') }}</a>
        <ThemeToggle />
      </nav>
    </header>

    <div class="tab-bar">
      <button :class="['tab', { active: activeTab === 'users' }]" @click="activeTab = 'users'">{{ $t('manage_users') }}</button>
      <button :class="['tab', { active: activeTab === 'analytics' }]" @click="activeTab = 'analytics'">{{ $t('analytics') }}</button>
    </div>

    <div v-if="activeTab === 'users'">
      <h1>{{ $t('admin_panel') }}</h1>
      <p class="sub">{{ $t('admin_panel_desc') }}</p>

      <div class="panels">
        <section class="card">
          <h2>{{ $t('add_user') }}</h2>
          <form @submit.prevent="handleCreate">
            <label>{{ $t('full_name') }}</label>
            <input v-model="form.first_name" type="text" required />
            <label>{{ $t('username') }}</label>
            <input v-model="form.username" type="text" required />
            <label>{{ $t('email') }}</label>
            <input v-model="form.email" type="email" required />
            <label>{{ $t('password') }}</label>
            <PasswordInput v-model="form.password" autocomplete="new-password" :minlength="8" required />
            <label>{{ $t('confirm_password') }}</label>
            <PasswordInput v-model="form.password_confirm" autocomplete="new-password" :minlength="8" required />
            <label class="checkbox-row">
              <input v-model="form.is_staff" type="checkbox" /> {{ $t('admin_user') }}
            </label>
            <p v-if="error" class="error">{{ error }}</p>
            <p v-if="success" class="success">{{ success }}</p>
            <button type="submit" :disabled="saving">{{ saving ? $t('please_wait') : $t('add_user') }}</button>
          </form>
        </section>

        <section class="card users-card">
          <h2>{{ $t('manage_users') }}</h2>
          <div v-if="loading" class="muted">{{ $t('please_wait') }}</div>
          <div v-else-if="users.length === 0" class="muted">{{ $t('no_users') }}</div>
          <div v-else class="user-list">
            <div v-for="user in users" :key="user.id" class="user-row">
              <div>
                <strong>{{ user.first_name || user.username }}</strong>
                <p>@{{ user.username }} · {{ user.email }}</p>
                <span class="badge" :class="{ admin: user.is_staff }">{{ user.is_staff ? $t('admin_user') : $t('regular_user') }}</span>
              </div>
              <div class="user-actions">
                <button class="secondary" @click="selectUserForReports(user)">{{ $t('view_reports') }}</button>
                <button v-if="user.id !== auth.user?.id" class="danger" :disabled="deletingId === user.id" @click="handleDelete(user)">{{ $t('remove_user') }}</button>
                <span v-else class="muted small">{{ $t('current_account') }}</span>
              </div>
            </div>
          </div>
        </section>
      </div>

      <section class="card reports-card">
        <h2>{{ $t('user_reports') }}</h2>
        <p class="muted">{{ $t('user_reports_desc') }}</p>
        <label>{{ $t('select_user') }}</label>
        <select v-model="selectedUserId" @change="loadUserReports">
          <option value="">{{ $t('choose_user') }}</option>
          <option v-for="user in users" :key="user.id" :value="user.id">{{ user.first_name || user.username }} (@{{ user.username }})</option>
        </select>
        <div v-if="reportsLoading" class="muted">{{ $t('please_wait') }}</div>
        <div v-else-if="selectedUserId && userReports.length === 0" class="muted">{{ $t('no_user_reports') }}</div>
        <div v-else-if="userReports.length" class="report-list">
          <div v-for="report in userReports" :key="`${report.type}-${report.id}`" class="report-row">
            <div>
              <strong>{{ report.title }}</strong>
              <p>{{ $t('your_score') }}: {{ report.score }} / {{ report.max_score }}</p>
              <p>{{ $t('severity') }}: {{ report.severity }}</p>
              <p class="date">{{ formatDate(report.created_at) }}</p>
            </div>
            <button :disabled="downloadingKey === `${report.type}-${report.id}`" @click="handleDownloadReport(report)">{{ $t('download_report') }}</button>
          </div>
        </div>
      </section>
    </div>

    <div v-if="activeTab === 'analytics'">
      <h1>{{ $t('analytics') }}</h1>
      <p class="sub">{{ $t('analytics_desc') }}</p>

      <section class="card filters-card">
        <div class="filter-grid">
          <div class="filter-item">
            <label>{{ $t('start_date') }}</label>
            <input type="date" v-model="analyticsFilters.start_date" />
          </div>
          <div class="filter-item">
            <label>{{ $t('end_date') }}</label>
            <input type="date" v-model="analyticsFilters.end_date" />
          </div>
          <div class="filter-item">
            <label>{{ $t('age_group') }}</label>
            <select v-model="analyticsFilters.age_group"><option value="">{{ $t('all') }}</option><option value="Under 18">Under 18</option><option value="18-25">18-25</option><option value="26-35">26-35</option><option value="36-45">36-45</option><option value="46-60">46-60</option><option value="60+">60+</option></select>
          </div>
          <div class="filter-item">
            <label>{{ $t('sex') }}</label>
            <select v-model="analyticsFilters.sex"><option value="">{{ $t('all') }}</option><option value="Male">{{ $t('male') }}</option><option value="Female">{{ $t('female') }}</option></select>
          </div>
          <div class="filter-item">
            <label>{{ $t('location') }}</label>
            <input type="text" v-model="analyticsFilters.location" placeholder="e.g. Dar es Salaam" />
          </div>
          <div class="filter-item">
            <label>{{ $t('assessment_type') }}</label>
            <select v-model="analyticsFilters.assessment_type"><option value="">{{ $t('all') }}</option><option value="phq9">PHQ-9</option><option value="gad7">GAD-7</option><option value="sdq">SDQ</option></select>
          </div>
        </div>
        <div class="filter-actions">
          <button :disabled="analyticsLoading" @click="loadAnalytics">{{ $t('apply_filters') }}</button>
          <button class="secondary" @click="clearAnalyticsFilters">{{ $t('clear_filters') }}</button>
          <button class="secondary" :disabled="analyticsDownloading" @click="downloadAnalytics">{{ $t('download_analytics_report') }}</button>
        </div>
      </section>

      <div v-if="analyticsLoading" class="muted" style="margin-top:1rem">{{ $t('please_wait') }}</div>

      <div v-if="analyticsData && !analyticsLoading">
        <p v-if="!hasAnalyticsData" class="muted">{{ $t('no_analytics_data') }}</p>
        <div v-if="analyticsData.self_assessments.total > 0" class="card analytics-card">
          <h2>{{ $t('self_assessments') }}</h2>
          <div class="summary-row">
            <div class="stat"><strong>{{ $t('total') }}:</strong> {{ analyticsData.self_assessments.total }}</div>
            <div class="stat"><strong>{{ $t('avg_score') }}:</strong> {{ analyticsData.self_assessments.avg_score }}</div>
          </div>
          <div class="chart-box"><h4>{{ $t('age_group') }}</h4><div class="bar-chart"><div v-for="(c, l) in analyticsData.self_assessments.age_groups" :key="l" class="bar-row"><span class="bar-label">{{ l }}</span><div class="bar-track"><div class="bar-fill" :style="{ width: barPct(c, analyticsData.self_assessments.total) + '%' }"></div></div><span class="bar-count">{{ c }} ({{ analyticsData.self_assessments.age_groups_pct[l] }}%)</span></div></div></div>
          <div class="chart-box"><h4>{{ $t('sex') }}</h4><div class="bar-chart"><div v-for="(c, l) in analyticsData.self_assessments.sex" :key="l" class="bar-row"><span class="bar-label">{{ l }}</span><div class="bar-track"><div class="bar-fill" :style="{ width: barPct(c, analyticsData.self_assessments.total) + '%' }"></div></div><span class="bar-count">{{ c }} ({{ analyticsData.self_assessments.sex_pct[l] }}%)</span></div></div></div>
          <div class="chart-box" v-if="Object.keys(analyticsData.self_assessments.severity).length"><h4>{{ $t('severity') }}</h4><div class="bar-chart"><div v-for="(c, l) in analyticsData.self_assessments.severity" :key="l" class="bar-row"><span class="bar-label">{{ l }}</span><div class="bar-track"><div class="bar-fill severity" :style="{ width: barPct(c, analyticsData.self_assessments.total) + '%' }"></div></div><span class="bar-count">{{ c }} ({{ analyticsData.self_assessments.severity_pct[l] }}%)</span></div></div></div>
          <div class="chart-box" v-if="Object.keys(analyticsData.self_assessments.locations).length"><h4>{{ $t('location') }}</h4><div class="bar-chart"><div v-for="(c, l) in analyticsData.self_assessments.locations" :key="l" class="bar-row"><span class="bar-label">{{ l }}</span><div class="bar-track"><div class="bar-fill location" :style="{ width: barPct(c, analyticsData.self_assessments.total) + '%' }"></div></div><span class="bar-count">{{ c }} ({{ analyticsData.self_assessments.locations_pct[l] }}%)</span></div></div></div>
        </div>
        <div v-if="analyticsData.child_assessments.total > 0" class="card analytics-card">
          <h2>{{ $t('child_assessments') }}</h2>
          <div class="summary-row">
            <div class="stat"><strong>{{ $t('total') }}:</strong> {{ analyticsData.child_assessments.total }}</div>
            <div class="stat"><strong>{{ $t('avg_score') }}:</strong> {{ analyticsData.child_assessments.avg_score }}</div>
          </div>
          <div class="chart-box"><h4>{{ $t('age_group') }}</h4><div class="bar-chart"><div v-for="(c, l) in analyticsData.child_assessments.age_groups" :key="l" class="bar-row"><span class="bar-label">{{ l }}</span><div class="bar-track"><div class="bar-fill" :style="{ width: barPct(c, analyticsData.child_assessments.total) + '%' }"></div></div><span class="bar-count">{{ c }} ({{ analyticsData.child_assessments.age_groups_pct[l] }}%)</span></div></div></div>
          <div class="chart-box"><h4>{{ $t('sex') }}</h4><div class="bar-chart"><div v-for="(c, l) in analyticsData.child_assessments.sex" :key="l" class="bar-row"><span class="bar-label">{{ l }}</span><div class="bar-track"><div class="bar-fill" :style="{ width: barPct(c, analyticsData.child_assessments.total) + '%' }"></div></div><span class="bar-count">{{ c }} ({{ analyticsData.child_assessments.sex_pct[l] }}%)</span></div></div></div>
          <div class="chart-box" v-if="Object.keys(analyticsData.child_assessments.severity).length"><h4>{{ $t('severity') }}</h4><div class="bar-chart"><div v-for="(c, l) in analyticsData.child_assessments.severity" :key="l" class="bar-row"><span class="bar-label">{{ l }}</span><div class="bar-track"><div class="bar-fill severity" :style="{ width: barPct(c, analyticsData.child_assessments.total) + '%' }"></div></div><span class="bar-count">{{ c }} ({{ analyticsData.child_assessments.severity_pct[l] }}%)</span></div></div></div>
          <div class="chart-box" v-if="Object.keys(analyticsData.child_assessments.locations).length"><h4>{{ $t('location') }}</h4><div class="bar-chart"><div v-for="(c, l) in analyticsData.child_assessments.locations" :key="l" class="bar-row"><span class="bar-label">{{ l }}</span><div class="bar-track"><div class="bar-fill location" :style="{ width: barPct(c, analyticsData.child_assessments.total) + '%' }"></div></div><span class="bar-count">{{ c }} ({{ analyticsData.child_assessments.locations_pct[l] }}%)</span></div></div></div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import ThemeToggle from '@/shared/components/ThemeToggle.vue'
import PasswordInput from '@/shared/components/PasswordInput.vue'
import { fetchUsers, createUser, deleteUser, fetchUserReports, downloadUserReport, fetchAnalytics, downloadAnalyticsReport } from '@/services/admin'

const auth = useAuthStore()
const router = useRouter()

const activeTab = ref('users')

const users = ref([])
const loading = ref(true)
const saving = ref(false)
const deletingId = ref(null)
const error = ref('')
const success = ref('')
const selectedUserId = ref('')
const userReports = ref([])
const reportsLoading = ref(false)
const downloadingKey = ref('')

const form = reactive({
  first_name: '', username: '', email: '', password: '', password_confirm: '', is_staff: false,
})

const analyticsFilters = reactive({ start_date: '', end_date: '', age_group: '', sex: '', location: '', assessment_type: '' })
const analyticsLoading = ref(false)
const analyticsDownloading = ref(false)
const analyticsData = ref(null)

const hasAnalyticsData = computed(() => {
  if (!analyticsData.value) return false
  return analyticsData.value.self_assessments.total > 0 || analyticsData.value.child_assessments.total > 0
})

function barPct(count, total) {
  if (!total) return 0
  return Math.max(5, (count / total) * 100)
}

async function loadUsers() {
  loading.value = true
  try { users.value = await fetchUsers() } finally { loading.value = false }
}

async function handleCreate() {
  error.value = ''; success.value = ''
  if (form.password !== form.password_confirm) { error.value = 'Passwords do not match.'; return }
  saving.value = true
  try {
    await createUser({ ...form })
    success.value = 'User added successfully.'
    form.first_name = ''; form.username = ''; form.email = ''; form.password = ''; form.password_confirm = ''; form.is_staff = false
    await loadUsers()
  } catch (err) {
    const d = err?.response?.data; error.value = d?.username?.[0] || d?.email?.[0] || d?.detail || 'Could not add user.'
  } finally { saving.value = false }
}

async function handleDelete(user) {
  if (!window.confirm(`Remove user "${user.username}"?`)) return
  deletingId.value = user.id; error.value = ''
  try {
    await deleteUser(user.id)
    success.value = `Removed ${user.username}.`
    if (String(selectedUserId.value) === String(user.id)) { selectedUserId.value = ''; userReports.value = [] }
    await loadUsers()
  } catch (err) { error.value = err?.response?.data?.detail || 'Could not remove user.' }
  finally { deletingId.value = null }
}

function formatDate(iso) { return new Date(iso).toLocaleString() }

function selectUserForReports(user) { selectedUserId.value = String(user.id); loadUserReports() }

async function loadUserReports() {
  userReports.value = []; if (!selectedUserId.value) return
  reportsLoading.value = true; error.value = ''
  try { const data = await fetchUserReports(selectedUserId.value); userReports.value = data.reports || [] }
  catch (err) { error.value = err?.response?.data?.error || err?.response?.data?.detail || 'Could not load user reports.' }
  finally { reportsLoading.value = false }
}

async function handleDownloadReport(report) {
  const key = `${report.type}-${report.id}`; downloadingKey.value = key; error.value = ''
  try { await downloadUserReport(selectedUserId.value, report.type, report.id); success.value = 'Report downloaded successfully.' }
  catch (err) { error.value = err?.response?.data?.error || 'Could not download report.' }
  finally { downloadingKey.value = '' }
}

async function loadAnalytics() {
  analyticsLoading.value = true; error.value = ''; analyticsData.value = null
  try {
    const params = {}; Object.entries(analyticsFilters).forEach(([k, v]) => { if (v) params[k] = v })
    analyticsData.value = await fetchAnalytics(params)
  } catch (err) { error.value = err?.response?.data?.detail || 'Could not load analytics.' }
  finally { analyticsLoading.value = false }
}

function clearAnalyticsFilters() {
  analyticsFilters.start_date = ''; analyticsFilters.end_date = ''; analyticsFilters.age_group = ''; analyticsFilters.sex = ''; analyticsFilters.location = ''; analyticsFilters.assessment_type = ''
  analyticsData.value = null
}

async function downloadAnalytics() {
  analyticsDownloading.value = true; error.value = ''
  try { const params = {}; Object.entries(analyticsFilters).forEach(([k, v]) => { if (v) params[k] = v }); await downloadAnalyticsReport(params); success.value = 'Analytics report downloaded successfully.' }
  catch (err) { error.value = err?.response?.data?.error || 'Could not download analytics report.' }
  finally { analyticsDownloading.value = false }
}

function handleLogout() { auth.logout(); router.push('/login') }

onMounted(loadUsers)
</script>

<style scoped>
.admin-page { max-width: 1100px; margin: 0 auto; padding: 1rem 2rem 3rem; }
.navbar { background: var(--bg-navbar); padding: 1rem 1.5rem; border-radius: 16px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; flex-wrap: wrap; gap: 1rem; }
.brand-name { color: var(--primary-teal); margin: 0; }
.nav-links { display: flex; align-items: center; gap: 1rem; flex-wrap: wrap; }
.nav-link { color: var(--primary-teal); font-weight: 600; cursor: pointer; }
.user-greeting { color: var(--primary-teal-dark); font-weight: 600; }
.tab-bar { display: flex; gap: 0.5rem; margin-bottom: 1.5rem; }
.tab { padding: 0.6rem 1.5rem; border: 1px solid var(--primary-teal); background: transparent; color: var(--primary-teal); border-radius: 8px; cursor: pointer; font-weight: 600; }
.tab.active { background: var(--primary-teal); color: white; }
h1 { color: var(--primary-teal-dark); margin-bottom: 0.25rem; }
.sub { color: var(--text-muted); margin-bottom: 1.5rem; }
.panels { display: grid; grid-template-columns: 1fr 1.2fr; gap: 1.5rem; }
.card { background: var(--bg-card); border-radius: 16px; padding: 1.5rem; box-shadow: 0 4px 18px var(--shadow-card); border-left: 5px solid var(--primary-teal); margin-bottom: 1.5rem; }
form { display: flex; flex-direction: column; gap: 0.35rem; }
label { font-weight: 600; color: var(--primary-teal); font-size: 0.9rem; }
input[type='text'], input[type='email'], input[type='date'], select { padding: 0.7rem 1rem; border: 1px solid var(--border-input); border-radius: 10px; margin-bottom: 0.35rem; background: var(--bg-card); color: var(--text-dark); }
select { max-width: 100%; margin: 0; }
.checkbox-row { display: flex; align-items: center; gap: 0.5rem; margin: 0.5rem 0; }
button { margin-top: 0.5rem; padding: 0.8rem; background: var(--primary-teal); color: white; border: none; border-radius: 10px; font-weight: 700; cursor: pointer; }
button.danger { background: var(--danger); margin-top: 0; padding: 0.55rem 0.9rem; }
button.secondary { background: var(--primary-teal-dark); margin-top: 0; padding: 0.55rem 0.9rem; }
.user-actions { display: flex; flex-direction: column; gap: 0.5rem; align-items: flex-end; }
.reports-card { margin-top: 1.5rem; }
.report-list { display: flex; flex-direction: column; gap: 0.85rem; }
.report-row { display: flex; justify-content: space-between; align-items: center; gap: 1rem; padding: 0.9rem 1rem; border: 1px solid var(--border-card); border-radius: 12px; }
.report-row p { margin: 0.15rem 0; color: var(--text-secondary); font-size: 0.9rem; }
.date { font-size: 0.82rem; color: var(--text-footer); }
.user-list { display: flex; flex-direction: column; gap: 0.85rem; }
.user-row { display: flex; justify-content: space-between; align-items: center; gap: 1rem; padding: 0.9rem 1rem; border: 1px solid var(--border-card); border-radius: 12px; }
.user-row p { margin: 0.2rem 0; color: var(--text-secondary); font-size: 0.9rem; }
.badge { display: inline-block; margin-top: 0.35rem; padding: 0.15rem 0.55rem; border-radius: 999px; background: var(--badge-bg); color: var(--badge-text); font-size: 0.78rem; font-weight: 700; }
.badge.admin { background: var(--bg-hover-teal); color: var(--primary-teal-dark); }
.error { color: var(--danger); }
.success { color: var(--primary-teal-dark); }
.muted { color: var(--text-secondary); }
.small { font-size: 0.85rem; }
.filter-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 1rem; margin-bottom: 0.5rem; }
.filter-item { display: flex; flex-direction: column; gap: 0.3rem; }
.filter-item input, .filter-item select { padding: 0.5rem 0.8rem; border: 1px solid var(--border-input); border-radius: 8px; background: var(--bg-card); color: var(--text-dark); margin: 0; max-width: 100%; }
.filter-actions { display: flex; gap: 0.5rem; margin-top: 1rem; flex-wrap: wrap; }
.filter-actions button { margin-top: 0; }
.summary-row { display: flex; gap: 2rem; margin-bottom: 1rem; }
.stat { font-size: 1rem; }
.chart-box { margin-top: 1rem; }
.chart-box h4 { color: var(--primary-teal-dark); margin-bottom: 0.5rem; }
.bar-chart { display: flex; flex-direction: column; gap: 0.4rem; max-width: 400px; }
.bar-row { display: flex; align-items: center; gap: 0.5rem; }
.bar-label { width: 90px; font-size: 0.85rem; color: var(--text-dark); flex-shrink: 0; }
.bar-track { flex: 1; height: 20px; background: var(--border-input); border-radius: 10px; overflow: hidden; }
.bar-fill { height: 100%; background: var(--primary-teal); border-radius: 10px; transition: width 0.3s ease; }
.bar-fill.severity { background: #e67e22; }
.bar-fill.location { background: #3498db; }
.bar-count { width: 40px; text-align: right; font-size: 0.85rem; font-weight: 600; color: var(--text-dark); }
@media (max-width: 900px) { .panels { grid-template-columns: 1fr; } }
</style>