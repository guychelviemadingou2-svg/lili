# Quick Start Guide - Interactive Blog

## 🚀 Get Started in 5 Minutes

### Option 1: Windows PowerShell

```powershell
# Navigate to project
cd c:\Users\MADINGOU\Desktop\lili

# Start the server
python manage.py runserver
```

Then open: http://127.0.0.1:8000/

### Option 2: Using Virtual Environment (Recommended)

```powershell
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install django pillow

# Start server
python manage.py runserver
```

---

## 🔐 Login Credentials

### For Testing:
```
User 1:
- Username: john
- Password: password123

User 2:
- Username: jane
- Password: password123

Admin:
- Username: admin
- Password: admin123
```

### Admin Panel:
Go to: http://127.0.0.1:8000/admin/

---

## 📖 What to Try First

1. **View Articles**: Open http://127.0.0.1:8000/
   - See 3 test articles
   - Read any article

2. **Like an Article**:
   - Click "Login" if not logged in
   - Login with john/password123
   - Click heart icon to like

3. **Post a Comment**:
   - On article detail, scroll to comments
   - Write and post a comment
   - Reply to an existing comment

4. **Create an Article**:
   - Click "✍️ New Article"
   - Write title and content
   - Click "Publish Article"

5. **Edit/Delete**:
   - Your own articles show edit/delete buttons
   - Try editing one
   - Try deleting one (will ask for confirmation)

---

## 🛠️ Useful Commands

```powershell
# Run server
python manage.py runserver

# Create database
python manage.py migrate

# Make migrations after model changes
python manage.py makemigrations

# Access Django shell
python manage.py shell

# Admin panel
# Go to: http://127.0.0.1:8000/admin/

# Load test data (if needed again)
python manage.py shell -c "exec(open('load_test_data.py').read())"
```

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `blog/models.py` | Article & Comment models |
| `blog/views.py` | All view logic |
| `blog/urls.py` | URL routing |
| `blog/forms.py` | Forms for user input |
| `blog/templates/` | HTML templates |
| `lili/settings.py` | Django settings |
| `manage.py` | Django management |
| `db.sqlite3` | Database file |

---

## ✨ Features At a Glance

| Feature | Status | How to Use |
|---------|--------|-----------|
| View Articles | ✅ | Homepage |
| Register User | ✅ | Click "Sign Up" |
| Login | ✅ | Click "Login" |
| Create Article | ✅ | Click "✍️ New Article" (after login) |
| Edit Article | ✅ | On your article, click "Edit" |
| Delete Article | ✅ | On your article, click "Delete" |
| Like Article | ✅ | Click heart icon (after login) |
| Post Comment | ✅ | Scroll to comments, fill form (after login) |
| Reply to Comment | ✅ | Click "↩️ Reply" (after login) |
| Delete Comment | ✅ | Click "Delete" on your comment |

---

## 🎨 Key URL Patterns

```
/                                    - Article list (homepage)
/signup/                            - Register new account
/login/                             - Login
/logout/                            - Logout
/article/create/                    - Create article
/article/<id>/                      - View article
/article/<id>/edit/                 - Edit article
/article/<id>/delete/               - Delete article
/article/<id>/like/                 - Toggle like
/article/<id>/comment/<cid>/reply/  - Reply to comment
/comment/<id>/delete/               - Delete comment
/admin/                             - Admin panel
```

---

## 🎯 Next Steps

1. **Explore**: Try all features with test accounts
2. **Customize**: 
   - Edit `base.html` to change styling
   - Modify colors in the CSS section
   - Add your own features
3. **Deploy**: When ready, deploy to production
4. **Extend**: Add more features:
   - Search functionality
   - User profiles
   - Email notifications
   - Article categories

---

## 🆘 Troubleshooting

### Server won't start
```powershell
# Make sure you're in correct directory
cd c:\Users\MADINGOU\Desktop\lili

# Try with explicit port
python manage.py runserver 0.0.0.0:8000
```

### Database errors
```powershell
# Reset database
python manage.py migrate

# If that doesn't work, delete db.sqlite3 and run:
python manage.py migrate
# Then reload test data
python manage.py shell -c "exec(open('load_test_data.py').read())"
```

### Can't login
- Check username/password from credentials above
- Try admin/admin123
- Check that server is running

### Pages blank or errors
- Check browser console (F12)
- Check terminal where server is running
- Restart server

---

## 📞 Help

- **Django Docs**: https://docs.djangoproject.com/
- **Bootstrap**: https://getbootstrap.com/docs/5.3/
- **Python**: https://www.python.org/doc/

---

## ✅ Verification Checklist

After starting the server, verify:

- [ ] Can access http://127.0.0.1:8000/
- [ ] Can see 3 articles on homepage
- [ ] Can click on article to see details
- [ ] Can login with john/password123
- [ ] Can see like button after login
- [ ] Can post a comment after login
- [ ] Navbar shows username when logged in
- [ ] Can access admin at /admin/

---

**Enjoy your Interactive Blog! 🎉**

---

*Last Updated: January 20, 2026*
