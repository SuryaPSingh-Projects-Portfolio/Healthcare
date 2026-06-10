import type { Application, Appointment, AppointmentCreate, Provider } from '../types'

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? '/api/v1'

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(init?.headers ?? {}),
    },
    ...init,
  })

  if (!response.ok) {
    const message = await response.text()
    throw new Error(message || `Request failed: ${response.status}`)
  }

  if (response.status === 204) {
    return undefined as T
  }

  return response.json() as Promise<T>
}

export const applicationsApi = {
  list: () => request<Application[]>('/applications'),
}

export const appointmentsApi = {
  list: (appCode: string) => request<Appointment[]>(`/applications/${appCode}/appointments`),
  create: (appCode: string, payload: AppointmentCreate) =>
    request<Appointment>(`/applications/${appCode}/appointments`, {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
  updateStatus: (appCode: string, id: string, status: Appointment['status']) =>
    request<Appointment>(`/applications/${appCode}/appointments/${id}`, {
      method: 'PATCH',
      body: JSON.stringify({ status }),
    }),
}

export const providersApi = {
  list: (appCode: string) => request<Provider[]>(`/applications/${appCode}/providers`),
  create: (appCode: string, payload: Omit<Provider, 'id' | 'created_at'>) =>
    request<Provider>(`/applications/${appCode}/providers`, {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
}
