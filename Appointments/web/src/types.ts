export type AppointmentStatus =
  | 'scheduled'
  | 'checked_in'
  | 'completed'
  | 'cancelled'
  | 'no_show'

export interface Application {
  id: string
  code: string
  name: string
  description?: string | null
  is_active: boolean
  created_at: string
}

export interface Provider {
  id: string
  external_id: string
  full_name: string
  specialty: string
  created_at: string
}

export interface Appointment {
  id: string
  application_id: string
  attendee_external_id: string
  attendee_display_name: string
  provider_id: string
  provider_name?: string
  scheduled_at: string
  duration_minutes: number
  status: AppointmentStatus
  reason?: string | null
  notes?: string | null
  created_at: string
  updated_at: string
}

export interface AppointmentCreate {
  attendee_external_id: string
  attendee_display_name: string
  provider_id: string
  scheduled_at: string
  duration_minutes: number
  reason?: string
  notes?: string
}
