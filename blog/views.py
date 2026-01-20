from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Article, Comment
from .forms import ArticleForm, CommentForm, SignUpForm


# ============ Authentication Views ============

def signup(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('article_list')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('article_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = SignUpForm()
    
    return render(request, 'blog/signup.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('article_list')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('article_list')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'blog/login.html')


def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('article_list')


# ============ Article Views ============

def article_list(request):
    """Display list of all articles"""
    articles = Article.objects.all()
    
    # Add liked status for authenticated user
    for article in articles:
        article.user_liked = article.likes.filter(id=request.user.id).exists() if request.user.is_authenticated else False
    
    context = {
        'articles': articles,
    }
    return render(request, 'blog/article_list.html', context)


def article_detail(request, pk):
    """Display article detail with comments"""
    article = get_object_or_404(Article, pk=pk)
    
    # Check if user liked this article
    user_liked = article.likes.filter(id=request.user.id).exists() if request.user.is_authenticated else False
    
    # Get parent comments (non-nested)
    parent_comments = article.comments.filter(parent__isnull=True)
    
    # Process form submission
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'You must be logged in to comment.')
            return redirect('login')
        
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.author = request.user
            
            # Check if replying to a comment
            parent_id = request.POST.get('parent_id')
            if parent_id:
                parent_comment = get_object_or_404(Comment, id=parent_id, article=article)
                comment.parent = parent_comment
            
            comment.save()
            messages.success(request, 'Comment posted successfully!')
            return redirect('article_detail', pk=article.pk)
    else:
        form = CommentForm()
    
    context = {
        'article': article,
        'comments': parent_comments,
        'form': form,
        'user_liked': user_liked,
    }
    return render(request, 'blog/article_detail.html', context)


@login_required(login_url='login')
def create_article(request):
    """Create a new article"""
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            messages.success(request, 'Article created successfully!')
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm()
    
    return render(request, 'blog/create_article.html', {'form': form})


@login_required(login_url='login')
def edit_article(request, pk):
    """Edit an existing article"""
    article = get_object_or_404(Article, pk=pk)
    
    # Check if user is author
    if article.author != request.user and not request.user.is_staff:
        messages.error(request, 'You can only edit your own articles.')
        return redirect('article_detail', pk=article.pk)
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            messages.success(request, 'Article updated successfully!')
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm(instance=article)
    
    return render(request, 'blog/edit_article.html', {'form': form, 'article': article})


@login_required(login_url='login')
def delete_article(request, pk):
    """Delete an article"""
    article = get_object_or_404(Article, pk=pk)
    
    # Check if user is author
    if article.author != request.user and not request.user.is_staff:
        messages.error(request, 'You can only delete your own articles.')
        return redirect('article_detail', pk=article.pk)
    
    if request.method == 'POST':
        article.delete()
        messages.success(request, 'Article deleted successfully!')
        return redirect('article_list')
    
    return render(request, 'blog/delete_article.html', {'article': article})


# ============ Like/Unlike Views ============

@login_required(login_url='login')
@require_POST
def toggle_like(request, pk):
    """Toggle like on an article"""
    article = get_object_or_404(Article, pk=pk)
    
    if article.likes.filter(id=request.user.id).exists():
        article.likes.remove(request.user)
        liked = False
    else:
        article.likes.add(request.user)
        liked = True
    
    likes_count = article.likes.count()
    
    # Return JSON for AJAX, or redirect for non-AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'liked': liked,
            'likes_count': likes_count
        })
    
    return redirect('article_detail', pk=article.pk)


# ============ Comment Views ============

@login_required(login_url='login')
def reply_to_comment(request, article_pk, comment_pk):
    """Reply to a specific comment"""
    article = get_object_or_404(Article, pk=article_pk)
    parent_comment = get_object_or_404(Comment, id=comment_pk, article=article)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.article = article
            reply.author = request.user
            reply.parent = parent_comment
            reply.save()
            messages.success(request, 'Reply posted successfully!')
            return redirect('article_detail', pk=article.pk)
    else:
        form = CommentForm()
    
    context = {
        'form': form,
        'article': article,
        'parent_comment': parent_comment,
    }
    return render(request, 'blog/reply_comment.html', context)


@login_required(login_url='login')
def delete_comment(request, comment_pk):
    """Delete a comment"""
    comment = get_object_or_404(Comment, id=comment_pk)
    article = comment.article
    
    # Check if user is author or admin
    if comment.author != request.user and not request.user.is_staff:
        messages.error(request, 'You can only delete your own comments.')
        return redirect('article_detail', pk=article.pk)
    
    if request.method == 'POST':
        comment.delete()
        messages.success(request, 'Comment deleted successfully!')
        return redirect('article_detail', pk=article.pk)
    
    return render(request, 'blog/delete_comment.html', {'comment': comment})
