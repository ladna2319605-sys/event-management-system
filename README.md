# EventHub — Participant Registration & Booking Module (Job 4)

**Developer:** Samiira Mahamed Adani

## Project Overview
This module handles participant event registration, duplicate email validation, search functionality, and real-time attendance tracking for EventHub.

## Features
- Participant registration form with custom validation (`clean()`) to prevent duplicate registrations for the same event.
- Live statistics for available events and registered attendees.
- Searchable participant directory with timestamps.

## Setup Instructions
1. Activate virtual environment: `.\venv\Scripts\activate`
2. Run migrations: `python manage.py migrate`
3. Start server: `python manage.py runserver`