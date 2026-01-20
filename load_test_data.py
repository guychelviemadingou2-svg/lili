"""
Script to populate test data for the Interactive Blog

Run with: python manage.py shell < load_test_data.py
"""

from django.contrib.auth.models import User
from blog.models import Article, Comment
from datetime import timedelta
from django.utils import timezone

# Create test users
print("Creating test users...")
users = []

if not User.objects.filter(username='john').exists():
    john = User.objects.create_user(
        username='john',
        email='john@example.com',
        password='password123'
    )
    users.append(john)
    print(f"✓ Created user: john")
else:
    john = User.objects.get(username='john')
    users.append(john)
    print(f"✓ User john already exists")

if not User.objects.filter(username='jane').exists():
    jane = User.objects.create_user(
        username='jane',
        email='jane@example.com',
        password='password123'
    )
    users.append(jane)
    print(f"✓ Created user: jane")
else:
    jane = User.objects.get(username='jane')
    users.append(jane)
    print(f"✓ User jane already exists")

# Create test articles
print("\nCreating test articles...")
articles_to_create = [
    {
        'title': 'Getting Started with Django',
        'content': '''Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. Built by experienced developers, it takes care of much of the hassle of Web development, so you can focus on writing your app without needing to reinvent the wheel.

Key features include:
- Object-Relational Mapper (ORM)
- Automatic admin interface
- Robust URL routing
- Template engine
- Built-in authentication
- Admin panel

In this article, we'll explore the basics of Django and how to get started with your first project.''',
        'author': john,
    },
    {
        'title': 'Best Practices for Web Development',
        'content': '''Web development best practices are guidelines and techniques that should be followed in the design, coding, and testing of web applications to ensure security, performance, and maintainability.

Some key best practices include:

1. **Security First**: Always validate input, use CSRF protection, and keep dependencies updated.
2. **Performance**: Optimize database queries, cache when possible, and minimize HTTP requests.
3. **Code Quality**: Write clean code, use version control, and maintain good documentation.
4. **Testing**: Write unit tests and integration tests for your code.
5. **Accessibility**: Ensure your website is accessible to all users.

Following these practices will lead to better software and happier users.''',
        'author': jane,
    },
    {
        'title': 'Understanding MVC Architecture',
        'content': '''The Model-View-Controller (MVC) architecture is a software design pattern that separates an application into three interconnected components:

- **Model**: Represents the data and business logic
- **View**: Presents the data to the user
- **Controller**: Handles user input and updates the model

This separation of concerns makes applications more maintainable and testable. Django uses a similar pattern called MTV (Model-Template-View).

Let's dive deeper into each component and how Django implements them.''',
        'author': john,
    },
]

articles = []
for article_data in articles_to_create:
    if not Article.objects.filter(title=article_data['title']).exists():
        article = Article.objects.create(**article_data)
        articles.append(article)
        print(f"✓ Created article: {article.title}")
    else:
        article = Article.objects.get(title=article_data['title'])
        articles.append(article)
        print(f"✓ Article already exists: {article.title}")

# Add likes to articles
print("\nAdding likes to articles...")
if articles:
    articles[0].likes.add(john)
    articles[0].likes.add(jane)
    print(f"✓ Added {articles[0].likes.count()} likes to '{articles[0].title}'")
    
    if len(articles) > 1:
        articles[1].likes.add(john)
        print(f"✓ Added {articles[1].likes.count()} likes to '{articles[1].title}'")

# Create comments
print("\nCreating comments...")
if articles:
    article = articles[0]
    
    # Main comments
    if not article.comments.exists():
        comment1 = Comment.objects.create(
            article=article,
            author=jane,
            body="Great introduction to Django! Very helpful for beginners. Looking forward to more articles.",
            parent=None
        )
        print(f"✓ Created comment by {comment1.author.username}")
        
        # Reply to comment
        reply1 = Comment.objects.create(
            article=article,
            author=john,
            body="Thanks Jane! I'm planning to cover more advanced topics in the next articles.",
            parent=comment1
        )
        print(f"✓ Created reply by {reply1.author.username}")
        
        # Another main comment
        comment2 = Comment.objects.create(
            article=article,
            author=john,
            body="Don't forget to mention the importance of virtual environments!",
            parent=None
        )
        print(f"✓ Created comment by {comment2.author.username}")
    else:
        print(f"✓ Comments already exist on '{article.title}'")

print("\n✅ Test data loaded successfully!")
print(f"\nSummary:")
print(f"- Users created: {User.objects.filter(username__in=['john', 'jane']).count()}")
print(f"- Articles created: {Article.objects.count()}")
print(f"- Comments created: {Comment.objects.count()}")
print(f"\nLogin with:")
print(f"- Username: john, Password: password123")
print(f"- Username: jane, Password: password123")
print(f"- Username: admin, Password: admin123")
