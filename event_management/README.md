# Event Management Project

## Overview
The Event Management project is a Django-based application designed to manage events, participants, and categories. It provides a user-friendly interface for organizers to create, update, and delete events, as well as manage participants.

## Features
- **CRUD Functionality**: Create, Read, Update, and Delete operations for events, categories, and participants.
- **Organizer Dashboard**: A dedicated dashboard for organizers to view statistics and today's events.
- **Search Feature**: Easily search for events using a search bar.
- **Optimized Queries**: Utilizes Django's `select_related` and `prefetch_related` for efficient database queries.
- **Responsive UI**: Styled with Tailwind CSS for a modern and responsive design.

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd event_management
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install django
   ```

4. Run migrations to set up the database:
   ```
   python manage.py migrate
   ```

5. Start the development server:
   ```
   python manage.py runserver
   ```

## Usage
- Access the application at `http://127.0.0.1:8000/`.
- Use the dashboard to manage events and participants.
- Utilize the search feature to find specific events quickly.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.