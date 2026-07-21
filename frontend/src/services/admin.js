import api from '@/services/api'


export async function fetchAnalytics(params = {}) {
  const query = new URLSearchParams()
  Object.entries(params).forEach(([k, v]) => { if (v) query.set(k, v) })
  const { data } = await api.get(`/api/assessment/admin/analytics/?${query}`)
  return data
}

export async function downloadAnalyticsReport(params = {}) {
  const query = new URLSearchParams()
  Object.entries(params).forEach(([k, v]) => { if (v) query.set(k, v) })
  const response = await api.get(`/api/assessment/admin/analytics/download/?${query}`, { responseType: 'blob' })
  const url = window.URL.createObjectURL(new Blob([response.data]))
  const link = document.createElement('a')
  link.href = url
  link.setAttribute('download', `mindcare-analytics-report.docx`)
  document.body.appendChild(link)
  link.click()
  link.remove()
  window.URL.revokeObjectURL(url)
}

export async function fetchUsers() {
  const { data } = await api.get('/api/auth/admin/users/')
  return data
}

export async function createUser(payload) {
  const { data } = await api.post('/api/auth/admin/users/', payload)
  return data
}

export async function deleteUser(userId) {
  await api.delete(`/api/auth/admin/users/${userId}/`)
}

export async function fetchUserReports(userId) {
  const { data } = await api.get(`/api/assessment/admin/users/${userId}/reports/`)
  return data
}

export async function downloadUserReport(userId, reportType, assessmentId) {
  const response = await api.get(
    `/api/assessment/admin/users/${userId}/reports/${reportType}/${assessmentId}/download/`,
    { responseType: 'blob' }
  )

  const url = window.URL.createObjectURL(new Blob([response.data]))
  const link = document.createElement('a')
  link.href = url
  link.setAttribute('download', `mindcare-report-user-${userId}-${assessmentId}.docx`)
  document.body.appendChild(link)
  link.click()
  link.remove()
  window.URL.revokeObjectURL(url)
}
