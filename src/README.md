# Mergington High School Activities API

A small educational FastAPI application for viewing and signing up for
extracurricular activities. It demonstrates input validation and in-memory
state; it is not a production registration service.

## Features

- View all available extracurricular activities
- Sign up for activities

## Getting Started

1. Install the dependencies:

   ```
   python -m pip install -r ../requirements.txt -r ../requirements-dev.txt
   ```

2. Run the application:

   ```
   python -m uvicorn app:app --reload
   ```

3. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up for an activity                                             |

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Represented by a normalized email address in each activity's
   participant list.

All data is stored in memory, which means data will be reset when the server restarts.

## Problem and technical decisions

The exercise demonstrates reading available activities and validating a
registration request. FastAPI/Pydantic validate and normalize email addresses;
duplicate registrations and full activities return `409`, invalid email input
returns `422`, missing activities return `404`, and a successful signup returns
`201`.

In-memory data is retained to keep the exercise focused. A database, login
system, email ownership verification, and production rate limiting are
intentionally not implemented; adding them would require a separate production
design rather than demo-only credentials or tokens.

## Threat model and limitations

The server rejects malformed, duplicate, and over-capacity signups. This
educational demo has no authentication or email verification, so a caller can
still register another person's address. Do not deploy it for real users or
enter real personal data. The participant list is returned by the API and is
not private.

## Verification

From the repository root:

```bash
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pytest
python -m uvicorn src.app:app --reload
```
