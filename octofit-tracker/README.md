# OctoFit Tracker

The OctoFit Tracker is a fitness application designed to help users track their activities, manage teams, and receive personalized workout suggestions. This project is built using Django for the backend and React for the frontend.

## Project Structure

The project is organized into two main directories: `backend` and `frontend`.

### Backend

The backend is built with Django and includes the following components:

- **venv/**: Contains the Python virtual environment for isolating dependencies.
- **requirements.txt**: Lists the required Python packages for the project.
- **manage.py**: Command-line utility for interacting with the Django project.
- **octofit_tracker/**: The main Django application directory, containing:
  - **__init__.py**: Marks the directory as a Python package.
  - **asgi.py**: ASGI configuration for asynchronous server communication.
  - **settings.py**: Configuration settings for the Django project.
  - **urls.py**: URL routing for the Django project.
  - **wsgi.py**: WSGI configuration for traditional server communication.
  - **apps.py**: Configuration for the Django app.
  - **users/**: User management related files.
  - **activities/**: Activity tracking related files.
  - **teams/**: Team management related files.
  - **workouts/**: Workout management related files.

### Frontend

The frontend is built with React and includes the following components:

- **package.json**: Configuration file for npm, listing dependencies and scripts.
- **tsconfig.json**: TypeScript configuration file.
- **src/**: Source directory containing:
  - **index.tsx**: Entry point for the React application.
  - **App.tsx**: Main application component.
  - **components/**: Common components used throughout the application.
  - **services/**: Service files for handling API requests and business logic.

## Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd octofit-tracker
   ```

2. **Set up the backend**:
   - Create a Python virtual environment:
     ```bash
     python3 -m venv backend/venv
     ```
   - Activate the virtual environment:
     ```bash
     source backend/venv/bin/activate
     ```
   - Install the required packages:
     ```bash
     pip install -r backend/requirements.txt
     ```

3. **Run the backend server**:
   ```bash
   python backend/manage.py runserver
   ```

4. **Set up the frontend**:
   - Navigate to the frontend directory and install dependencies:
     ```bash
     cd frontend
     npm install
     ```

5. **Run the frontend application**:
   ```bash
   npm start
   ```

## Goals

The OctoFit Tracker aims to provide users with the following features:

- User authentication and profiles
- Activity logging and tracking
- Team creation and management
- Competitive leader board
- Personalized workout suggestions

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.