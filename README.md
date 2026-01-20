# Interactive Blog Platform - Django Application

A full-featured interactive blog application built with Django, featuring user authentication, article management, likes system, and hierarchical comments.

## 🎯 Features Implemented

### 1. **User Authentication**
- User registration (Sign Up) with email validation
- User login/logout functionality
- Login-required protection for interactive features
- Admin panel access

### 2. **Article Management (CRUD)**
- **Create**: Authenticated users can publish articles with title, content, and optional cover image
- **Read**: Display articles in chronological order (newest first)
- **Update**: Only article authors can edit their articles
- **Delete**: Only article authors can delete their articles
- Article detail page with full content display

### 3. **Like/Unlike System**
- Authenticated users can like articles
- Toggle like on/off functionality
- Like count displayed on article list and detail pages
- Visual feedback for liked articles

### 4. **Hierarchical Comments**
- Users can post comments on articles
- Users can reply to specific comments
- Nested/indented display of replies under parent comments
- Total comment count (including replies)
- Delete functionality for comment authors
- Comments displayed in chronological order

### 5. **Security & Permissions**
- Only authenticated users can:
  - Publish articles
  - Like articles
  - Post comments or replies
- Only content authors can edit/delete their content
- CSRF protection on all forms
- Admin access with superuser account

## 🛠️ Technology Stack

- **Backend**: Python 3.14 + Django 6.0
- **Database**: SQLite (default, easily configurable)
- **Frontend**: HTML5 + CSS3 + JavaScript
- **CSS Framework**: Bootstrap 5.3
- **ORM**: Django ORM

## 📁 Project Structure

```
lili/
├── manage.py
├── blog/
│   ├── models.py              # Article & Comment models
│   ├── views.py               # All view logic
│   ├── forms.py               # Forms for articles & comments
│   ├── urls.py                # Blog URL routing
│   ├── admin.py               # Admin interface configuration
│   ├── templates/blog/
│   │   ├── base.html          # Base template with navbar
│   │   ├── article_list.html  # Articles listing page
│   │   ├── article_detail.html # Single article with comments
│   │   ├── create_article.html # Create article form
│   │   ├── edit_article.html   # Edit article form
│   │   ├── delete_article.html # Delete confirmation
│   │   ├── signup.html         # User registration
│   │   ├── login.html          # User login
│   │   ├── reply_comment.html  # Reply to comment form
│   │   └── delete_comment.html # Delete comment confirmation
│   └── migrations/
└── lili/
    ├── settings.py            # Django settings
    ├── urls.py                # Main URL routing
    ├── wsgi.py
    └── asgi.py
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Navigate to project directory**:
   ```bash
   cd c:\Users\MADINGOU\Desktop\lili
   ```

2. **Create virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or: source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**:
   ```bash
   pip install django pillow
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create superuser**:
   ```bash
   python manage.py createsuperuser
   ```

6. **Start development server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the application**:
   - Website: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 📋 Database Models

### Article Model
```python
- title: CharField (255 chars)
- content: TextField
- cover_image: ImageField (optional)
- author: ForeignKey(User)
- likes: ManyToManyField(User)
- created_at: DateTimeField (auto-set)
- updated_at: DateTimeField (auto-update)
```

### Comment Model
```python
- article: ForeignKey(Article)
- author: ForeignKey(User)
- body: TextField
- parent: ForeignKey(Comment, null=True, blank=True) # For nested replies
- created_at: DateTimeField (auto-set)
```

## 🔗 URL Routes

### Authentication
- `/signup/` - User registration
- `/login/` - User login
- `/logout/` - User logout

### Articles
- `/` - Article list (homepage)
- `/article/<id>/` - Article detail with comments
- `/article/create/` - Create new article (login required)
- `/article/<id>/edit/` - Edit article (author only)
- `/article/<id>/delete/` - Delete article (author only)

### Interactions
- `/article/<id>/like/` - Toggle like on article (login required)
- `/article/<article_id>/comment/<comment_id>/reply/` - Reply to comment (login required)
- `/comment/<id>/delete/` - Delete comment (author only)

## 👤 Admin Account

- **Username**: admin
- **Email**: admin@example.com
- **Password**: admin123

Access admin panel at: http://127.0.0.1:8000/admin/

## ✨ Key Features Explanation

### 1. Like System
- Uses ManyToManyField for efficient like tracking
- Toggle functionality (click to like/unlike)
- Real-time count updates

### 2. Hierarchical Comments
- Parent comments have `parent=None`
- Replies have `parent` pointing to parent comment
- Visual indentation in templates shows hierarchy
- Related_name='replies' for easy access to all replies

### 3. Permission System
- Authentication required via `@login_required` decorator
- Article edit/delete checks article.author == request.user
- Comment delete checks comment.author == request.user
- Admin users have override access

### 4. Form Validation
- Django built-in form validation
- Email uniqueness check in signup
- CSRF protection on all POST requests
- Bootstrap-styled form fields

## 🎨 User Interface

### Navigation Bar
- Links to home, create article, login/logout
- Shows logged-in username
- Responsive design for mobile

### Article List
- Grid layout with article cards
- Cover image display (if available)
- Like and comment counts
- Author and date information
- "Read More" button for details

### Article Detail
- Full article content
- Like button (shows current like status)
- Comments section with nested replies
- Author information and timestamps
- Edit/Delete buttons (for article author)

### Comment Display
- Comment indentation for replies
- Comment author and timestamp
- Delete button (for comment author)
- Reply button for threading

## 🔒 Security Features

1. **Authentication Required**:
   - Article creation, editing, deletion
   - Comment posting and liking
   - Protected with Django's login_required decorator

2. **Authorization Checks**:
   - Only article author can edit/delete
   - Only comment author can delete
   - Admin override capability

3. **CSRF Protection**:
   - All forms protected with CSRF token
   - Django middleware enabled

4. **Input Validation**:
   - Form validation on all user inputs
   - Email uniqueness validation
   - Password strength requirements

## 📝 Usage Examples

### Creating an Article
1. Click "✍️ New Article" in navbar
2. Fill in title and content
3. Optionally add cover image
4. Click "📤 Publish Article"

### Posting a Comment
1. Scroll to comments section on article
2. Fill in comment text
3. Click "Post Comment"

### Replying to a Comment
1. Click "↩️ Reply" under a comment
2. Fill in reply text
3. Click "Post Reply"

### Liking an Article
1. Click "❤️ Like" button on article
2. Count updates in real-time
3. Click again to unlike

## 🐛 Troubleshooting

### Issue: "No module named 'pillow'"
**Solution**: `pip install pillow`

### Issue: Database errors
**Solution**: 
```bash
python manage.py migrate
```

### Issue: Static files not loading
**Solution**: 
```bash
python manage.py collectstatic --noinput
```

### Issue: Can't create superuser
**Solution**: Delete `db.sqlite3` and run migrations again

## 📊 Future Enhancements

- [ ] Search functionality for articles
- [ ] Article categories/tags
- [ ] User profiles with bio
- [ ] Follow users functionality
- [ ] Email notifications
- [ ] Article editing history
- [ ] Comment likes
- [ ] API endpoints (Django REST Framework)
- [ ] AJAX for instant updates
- [ ] Article export (PDF)

## 📞 Support

For issues or questions, refer to:
- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- Project admin panel for content management

## 📄 License

This project is open source and available under the MIT License.

---

**Last Updated**: January 20, 2026
**Django Version**: 6.0
**Python Version**: 3.14+
