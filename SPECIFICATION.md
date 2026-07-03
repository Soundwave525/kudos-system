
# Kudos System Specification

## Functional Requirements
- Authenticated users can send kudos.
- Users select a colleague, write up to 500 characters, and submit.
- Public feed shows recent visible kudos.
- Admins can hide/delete inappropriate kudos.
- Validation, responsive UI, and error handling included.

## Technical Design
### Kudos table
- id
- sender_id
- receiver_id
- message
- created_at
- is_visible (BOOLEAN DEFAULT TRUE)
- moderated_by
- moderated_at
- moderation_reason

## API
- GET /users
- POST /kudos
- GET /kudos/feed
- PUT /admin/kudos/<id>/hide
- DELETE /admin/kudos/<id>

## Implementation Plan
1. Database
2. Backend API
3. Frontend
4. Moderation
5. Tests
