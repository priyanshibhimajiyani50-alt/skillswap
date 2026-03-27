# SkillSwap - Skill Exchange Platform

A web platform where students can exchange skills and learn from each other. Built with Flask backend and vanilla JavaScript frontend.

## Features

- 👤 User authentication (signup/login/logout)
- 📝 User profiles with bio, university, and major info
- 🎯 Skills management (teach/learn)
- 📅 Session scheduling for skill swaps
- 💬 Messaging system between users
- 🔔 Notifications for new messages and sessions
- 🖼️ Avatar upload with secure filenames

## Technology Stack

### Backend
- **Framework**: Flask
- **ORM**: SQLAlchemy  
- **Database**: SQLite (development), PostgreSQL (production)
- **Authentication**: flask-login (session-based)
- **Forms**: flask-WTF with CSRF protection
- **File Uploads**: Werkzeug + secure_filename
- **Password Hashing**: Werkzeug security utilities

### Frontend
- HTML5, CSS3, JavaScript (ES6+)
- Vanilla JS (no frameworks)
- Responsive design

## Project Structure

```
skillswap/
├── app.py                  # Main Flask application
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
├── models/                 # Database models
│   ├── user.py
│   ├── skill.py
│   ├── session.py
│   ├── message.py
│   └── notification.py
├── routes/                 # API routes (blueprints)
│   ├── auth.py
│   ├── users.py
│   ├── sessions.py
│   ├── messages.py
│   └── notifications.py
├── forms/                  # Flask-WTF forms
│   ├── auth_forms.py
│   ├── profile_forms.py
│   └── message_forms.py
├── static/
│   └── js/
│       └── api.js          # Frontend API utility
├── uploads/                # User uploaded files
├── app.html                # Main frontend page
├── styles.css              # Styles
└── README.md
```

## Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Update `.env` file with your settings:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///skillswap.db
UPLOAD_FOLDER=uploads
FLASK_ENV=development
FLASK_DEBUG=1
```

**Important**: Change `SECRET_KEY` to a random string in production!

### 5. Initialize Database

The database tables will be created automatically when you first run the app.

### 6. Run the Application

```bash
python app.py
```

The Flask server will start on `http://localhost:5000`

### 7. Open Frontend

Open `app.html` in your browser. Make sure the Flask server is running!

You can use any of these methods:
- Double-click `app.html`
- Use a local web server: `python -m http.server 8000`
- Use VS Code Live Server extension

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user
- `GET /api/auth/profile` - Get current user profile
- `GET /api/auth/check` - Check authentication status

### Users
- `GET /api/users/<id>` - Get user by ID
- `PUT /api/users/profile` - Update current user profile
- `GET /api/users/search?q=<query>` - Search users
- `POST /api/users/skills` - Add skill
- `DELETE /api/users/skills/<id>` - Delete skill

### Sessions
- `GET /api/sessions` - Get user's sessions
- `POST /api/sessions` - Create new session
- `PUT /api/sessions/<id>` - Update session
- `DELETE /api/sessions/<id>` - Cancel session

### Messages
- `GET /api/messages/conversations` - Get all conversations
- `GET /api/messages/<user_id>` - Get messages with user
- `POST /api/messages` - Send message
- `PUT /api/messages/<id>/read` - Mark as read

### Notifications
- `GET /api/notifications` - Get notifications
- `PUT /api/notifications/<id>/read` - Mark as read
- `PUT /api/notifications/mark-all-read` - Mark all as read

## Database Schema

### Users
- id, email, password_hash, name
- bio, university, major, avatar_path
- rating, review_count, preference
- created_at, updated_at

### Skills
- id, user_id, name, category
- level (Beginner/Intermediate/Advanced/Expert)
- skill_type (teaching/learning)

### Sessions
- id, user1_id, user2_id
- skill1, skill2, session_date
- duration, location, status

### Messages
- id, sender_id, receiver_id
- content, is_read, conversation_id

### Notifications
- id, user_id, notification_type
- title, content, is_read, related_id

## PostgreSQL Configuration (Production)

To use PostgreSQL instead of SQLite:

1. Install PostgreSQL and create a database:
```bash
createdb skillswap
```

2. Update `.env`:
```env
DATABASE_URL=postgresql://username:password@localhost/skillswap
```

3. Install psycopg2:
```bash
pip install psycopg2-binary
```

## File Uploads

User avatars and certification files are stored in the `uploads/` directory with secure filenames. Allowed extensions: jpg, jpeg, png, gif, pdf.

Max file size: 16 MB

## Security Features

- ✅ Password hashing with Werkzeug
- ✅ CSRF protection with flask-WTF
- ✅ Session-based authentication with flask-login
- ✅ Secure filename handling with Werkzeug
- ✅ Input validation on all forms
- ✅ SQL injection protection via SQLAlchemy ORM

## Development Tips

- Enable debug mode in `.env` for detailed error messages
- Check Flask logs in terminal for backend errors
- Check browser console for frontend errors
- Use browser DevTools Network tab to monitor API calls

## Testing

### Manual Testing
1. Register a new account
2. Login with credentials
3. Update profile information
4. Add skills (teaching and learning)
5. Send messages to other users
6. Check notifications

### API Testing with curl

```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com","password":"password123","preference":"both"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"john@example.com","password":"password123"}' \
  -c cookies.txt

# Get profile (authenticated)
curl http://localhost:5000/api/auth/profile -b cookies.txt
```

## Troubleshooting

### Backend won't start
- Check if port 5000 is already in use
- Verify all dependencies are installed
- Check `.env` configuration

### CORS errors in browser
- Ensure Flask server is running
- Check CORS configuration in `app.py`
- Verify API_BASE_URL in `static/js/api.js`

### Database errors
- Delete `skillswap.db` and restart to recreate tables
- Check database URL in `.env`

## Future Enhancements

- [ ] Real-time messaging with WebSockets
- [ ] Advanced search and filtering
- [ ] Rating and review system
- [ ] Email notifications
- [ ] Calendar integration
- [ ] Video call integration
- [ ] Mobile app

## License

This project is for educational purposes.

## Contributing

Feel free to fork and submit pull requests!

## Support

For issues and questions, please create an issue in the repository.
