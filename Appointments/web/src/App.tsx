import { useEffect, useMemo, useState } from 'react'
import type { FormEvent } from 'react'
import { applicationsApi, appointmentsApi, providersApi } from './api/client'
import type { Application, Appointment, AppointmentCreate, Provider } from './types'
import './App.css'

const statusOptions = [
  'scheduled',
  'checked_in',
  'completed',
  'cancelled',
  'no_show',
] as const

const defaultAppCode = import.meta.env.VITE_DEFAULT_APP_CODE ?? 'medic'

function formatDateTime(value: string) {
  return new Date(value).toLocaleString()
}

function App() {
  const [applications, setApplications] = useState<Application[]>([])
  const [selectedAppCode, setSelectedAppCode] = useState(defaultAppCode)
  const [appointments, setAppointments] = useState<Appointment[]>([])
  const [providers, setProviders] = useState<Provider[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [form, setForm] = useState<AppointmentCreate>({
    attendee_external_id: '',
    attendee_display_name: '',
    provider_id: '',
    scheduled_at: '',
    duration_minutes: 30,
    reason: '',
  })

  const selectedApplication = useMemo(
    () => applications.find((app) => app.code === selectedAppCode),
    [applications, selectedAppCode],
  )

  const providerMap = useMemo(
    () => new Map(providers.map((provider) => [provider.id, provider.full_name])),
    [providers],
  )

  async function loadApplications() {
    const apps = await applicationsApi.list()
    setApplications(apps)
    if (!apps.some((app) => app.code === selectedAppCode) && apps[0]) {
      setSelectedAppCode(apps[0].code)
    }
  }

  async function loadAppData(appCode: string) {
    setLoading(true)
    setError(null)
    try {
      const [appointmentData, providerData] = await Promise.all([
        appointmentsApi.list(appCode),
        providersApi.list(appCode),
      ])
      setAppointments(appointmentData)
      setProviders(providerData)
      setForm((current) => ({
        ...current,
        provider_id: providerData[0]?.id ?? '',
      }))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load appointments')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    void loadApplications().catch((err: unknown) => {
      setError(err instanceof Error ? err.message : 'Failed to load applications')
    })
  }, [])

  useEffect(() => {
    if (selectedAppCode) {
      void loadAppData(selectedAppCode)
    }
  }, [selectedAppCode])

  async function handleSubmit(event: FormEvent) {
    event.preventDefault()
    if (!selectedAppCode) return

    setError(null)
    try {
      const created = await appointmentsApi.create(selectedAppCode, {
        ...form,
        scheduled_at: new Date(form.scheduled_at).toISOString(),
      })
      setAppointments((current) =>
        [...current, created].sort(
          (a, b) => new Date(a.scheduled_at).getTime() - new Date(b.scheduled_at).getTime(),
        ),
      )
      setForm((current) => ({
        ...current,
        attendee_external_id: '',
        attendee_display_name: '',
        reason: '',
        notes: '',
      }))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create appointment')
    }
  }

  async function handleStatusChange(id: string, status: Appointment['status']) {
    if (!selectedAppCode) return

    setError(null)
    try {
      const updated = await appointmentsApi.updateStatus(selectedAppCode, id, status)
      setAppointments((current) => current.map((item) => (item.id === id ? updated : item)))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update appointment')
    }
  }

  async function seedProvider() {
    if (!selectedAppCode) return

    setError(null)
    try {
      const provider = await providersApi.create(selectedAppCode, {
        external_id: `prov-${providers.length + 1}`,
        full_name: 'Dr. Avery Chen',
        specialty: 'General Practice',
      })
      setProviders((current) => [...current, provider])
      setForm((current) => ({ ...current, provider_id: provider.id }))
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create provider')
    }
  }

  return (
    <div className="app-shell">
      <header className="app-header">
        <div>
          <p className="eyebrow">Shared scheduling service</p>
          <h1>Appointments</h1>
          <p className="subtitle">
            Generic appointment platform for any application. Each consumer registers with an
            application code and manages its own providers and schedules.
          </p>
        </div>
        <label className="app-selector">
          Application
          <select
            value={selectedAppCode}
            onChange={(event) => setSelectedAppCode(event.target.value)}
          >
            {applications.map((app) => (
              <option key={app.id} value={app.code}>
                {app.name} ({app.code})
              </option>
            ))}
          </select>
        </label>
      </header>

      {selectedApplication && (
        <p className="context-banner">
          Scheduling for <strong>{selectedApplication.name}</strong>. Attendees are referenced by
          external IDs from the consuming application.
        </p>
      )}

      {error && <div className="error-banner">{error}</div>}

      <section className="panel">
        <div className="panel-header">
          <h2>Book appointment</h2>
          {providers.length === 0 && (
            <button type="button" className="ghost-button" onClick={() => void seedProvider()}>
              Add sample provider
            </button>
          )}
        </div>
        <form className="booking-form" onSubmit={handleSubmit}>
          <label>
            Attendee external ID
            <input
              required
              value={form.attendee_external_id}
              onChange={(event) =>
                setForm((current) => ({ ...current, attendee_external_id: event.target.value }))
              }
              placeholder="ID from the consuming application (user, patient, customer, ...)"
            />
          </label>
          <label>
            Attendee display name
            <input
              required
              value={form.attendee_display_name}
              onChange={(event) =>
                setForm((current) => ({ ...current, attendee_display_name: event.target.value }))
              }
            />
          </label>
          <label>
            Provider
            <select
              required
              value={form.provider_id}
              onChange={(event) =>
                setForm((current) => ({ ...current, provider_id: event.target.value }))
              }
            >
              <option value="">Select provider</option>
              {providers.map((provider) => (
                <option key={provider.id} value={provider.id}>
                  {provider.full_name} — {provider.specialty}
                </option>
              ))}
            </select>
          </label>
          <label>
            Date and time
            <input
              required
              type="datetime-local"
              value={form.scheduled_at}
              onChange={(event) =>
                setForm((current) => ({ ...current, scheduled_at: event.target.value }))
              }
            />
          </label>
          <label>
            Duration (minutes)
            <input
              required
              type="number"
              min={15}
              max={240}
              step={15}
              value={form.duration_minutes}
              onChange={(event) =>
                setForm((current) => ({
                  ...current,
                  duration_minutes: Number(event.target.value),
                }))
              }
            />
          </label>
          <label className="full-width">
            Reason
            <input
              value={form.reason ?? ''}
              onChange={(event) =>
                setForm((current) => ({ ...current, reason: event.target.value }))
              }
            />
          </label>
          <button type="submit" className="primary-button" disabled={providers.length === 0}>
            Schedule appointment
          </button>
        </form>
      </section>

      <section className="panel">
        <div className="panel-header">
          <h2>Upcoming appointments</h2>
          <button
            type="button"
            className="ghost-button"
            onClick={() => selectedAppCode && void loadAppData(selectedAppCode)}
          >
            Refresh
          </button>
        </div>

        {loading ? (
          <p>Loading appointments...</p>
        ) : appointments.length === 0 ? (
          <p className="empty-state">No appointments scheduled yet.</p>
        ) : (
          <div className="appointment-grid">
            {appointments.map((appointment) => (
              <article key={appointment.id} className="appointment-card">
                <div className="appointment-card__top">
                  <div>
                    <h3>{appointment.attendee_display_name}</h3>
                    <p className="muted">{appointment.attendee_external_id}</p>
                  </div>
                  <span className={`status-pill status-${appointment.status}`}>
                    {appointment.status.replace('_', ' ')}
                  </span>
                </div>
                <dl>
                  <div>
                    <dt>When</dt>
                    <dd>{formatDateTime(appointment.scheduled_at)}</dd>
                  </div>
                  <div>
                    <dt>Provider</dt>
                    <dd>
                      {appointment.provider_name ??
                        providerMap.get(appointment.provider_id) ??
                        'Unknown'}
                    </dd>
                  </div>
                  <div>
                    <dt>Reason</dt>
                    <dd>{appointment.reason || '—'}</dd>
                  </div>
                </dl>
                <select
                  value={appointment.status}
                  onChange={(event) =>
                    void handleStatusChange(
                      appointment.id,
                      event.target.value as Appointment['status'],
                    )
                  }
                >
                  {statusOptions.map((status) => (
                    <option key={status} value={status}>
                      {status.replace('_', ' ')}
                    </option>
                  ))}
                </select>
              </article>
            ))}
          </div>
        )}
      </section>
    </div>
  )
}

export default App
