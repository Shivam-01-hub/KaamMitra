const API = (import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api').replace(/\/$/, '')
export const token = () => localStorage.getItem('km_token')
async function request(path, options = {}) {
  const headers = { 'Content-Type': 'application/json', ...(token() ? { Authorization: `Token ${token()}` } : {}), ...options.headers }
  const response = await fetch(`${API}${path}`, { ...options, headers })
  const data = await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(data.detail || Object.values(data).flat().join(' ') || 'Something went wrong. Please try again.')
  return data
}
export const api = {
  jobs: (params = {}) => request(`/jobs/?${new URLSearchParams(params)}`),
  createJob: body => request('/jobs/', { method: 'POST', body: JSON.stringify(body) }),
  myJobs: () => request('/jobs/?mine=true'),
  register: body => request('/auth/register/', { method: 'POST', body: JSON.stringify(body) }),
  login: body => request('/auth/login/', { method: 'POST', body: JSON.stringify(body) }),
  bid: (id, body) => request(`/jobs/${id}/bids/`, { method: 'POST', body: JSON.stringify(body) }),
  bids: id => request(`/jobs/${id}/bids/`),
  hire: (id, bid) => request(`/jobs/${id}/hire/${bid}/`, { method: 'POST' }),
  status: (id, value) => request(`/jobs/${id}/status/`, { method: 'PATCH', body: JSON.stringify({ status: value }) }),
  contractors: () => request('/contractors/'),
}
