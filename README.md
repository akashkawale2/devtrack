# DevTrack Backend API

## How to run the project

1. Clone the repository

2. Create a virtual environment

3. Activate the virtual environment

4. Install Django

5. Run the server

```bash
python manage.py runserver
```

## Endpoints

### Reporter APIs

* POST /api/reporters/
* GET /api/reporters/
* GET /api/reporters/?id=1

### Issue APIs

* POST /api/issues/
* GET /api/issues/
* GET /api/issues/?id=1
* GET /api/issues/?status=open

## Design Decision

I used JSON files instead of a database because the assignment specifically required file storage. This simplified the implementation while still demonstrating OOP, inheritance, validation and API development concepts.

## Screenshots

Add:

* One successful Postman request screenshot
* One failed Postman request screenshot

## Screenshots

### Successful Request

![Success Screenshot](screenshots/success.png)

### Failed Request

![Failure Screenshot](screenshots/failure.png)