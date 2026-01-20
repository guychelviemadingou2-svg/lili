from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Articles
    path('', views.article_list, name='article_list'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('article/create/', views.create_article, name='create_article'),
    path('article/<int:pk>/edit/', views.edit_article, name='edit_article'),
    path('article/<int:pk>/delete/', views.delete_article, name='delete_article'),
    
    # Likes
    path('article/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    
    # Comments
    path('article/<int:article_pk>/comment/<int:comment_pk>/reply/', views.reply_to_comment, name='reply_comment'),
    path('comment/<int:comment_pk>/delete/', views.delete_comment, name='delete_comment'),
]
