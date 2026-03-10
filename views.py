from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from django.http import JsonResponse
from .models import Category, Question, Choice, UserProfile, QuizAttempt
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()

            # Ensure UserProfile is created only if it doesn't exist
            profile, created = UserProfile.objects.get_or_create(user=user)

            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'quiz/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
    return render(request, 'quiz/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Category, QuizAttempt

@login_required
@login_required
def home_view(request):
    category_id = request.GET.get('category')
    categories_all = Category.objects.all()

    if category_id:
        categories = Category.objects.filter(id=category_id)
    else:
        categories = categories_all

    user_attempts = QuizAttempt.objects.filter(user=request.user)
    
    # Build a dict with highest scores per category
    scores_dict = {}
    for attempt in user_attempts:
        cat_id = attempt.category.id
        if cat_id not in scores_dict or attempt.score > scores_dict[cat_id]:
            scores_dict[cat_id] = attempt.score

    # Convert categories to a list of dicts with previous score attached
    categories_with_scores = []
    for cat in categories:
        categories_with_scores.append({
            'id': cat.id,
            'name': cat.name,
            'description': cat.description,
            'previous_score': scores_dict.get(cat.id)  # None if no score
        })

    return render(request, 'quiz/home.html', {
        'categories_all': categories_all,
        'categories': categories_with_scores,
    })



@login_required
def category_view(request, category_id):
    category = Category.objects.get(id=category_id)
    return render(request, 'quiz/category.html', {'category': category})

@login_required
def start_quiz(request, category_id):
    category = Category.objects.get(id=category_id)
    questions = Question.objects.filter(category=category).order_by('?')[:10]
    question_ids = [q.id for q in questions]
    request.session['question_ids'] = question_ids
    request.session['current_question'] = 0
    request.session['score'] = 0
    request.session['lives'] = 3
    return redirect('quiz_question')

@login_required
def quiz_question(request):
    question_ids = request.session.get('question_ids', [])
    current_idx = request.session.get('current_question', 0)
    
    if not question_ids or current_idx >= len(question_ids):
        return redirect('quiz_result')
    
    question = Question.objects.get(id=question_ids[current_idx])
    choices = question.choices.all()
    
    return render(request, 'quiz/question.html', {
        'question': question,
        'choices': choices,
        'question_number': current_idx + 1,
        'total_questions': len(question_ids),
        'lives': request.session.get('lives', 3),
        'score': request.session.get('score', 0)
    })

@login_required
def check_answer(request):
    if request.method == 'POST':
        choice_id = request.POST.get('choice_id')
        choice = Choice.objects.get(id=choice_id)
        
        is_correct = choice.is_correct
        current_score = request.session.get('score', 0)
        lives = request.session.get('lives', 3)
        
        if is_correct:
            request.session['score'] = current_score + 10
        else:
            request.session['lives'] = lives - 1
        
        request.session['current_question'] = request.session.get('current_question', 0) + 1
        
        if request.session.get('lives', 0) <= 0:
            return redirect('quiz_result')
        
        return redirect('quiz_question')

@login_required
def quiz_result(request):
    score = request.session.get('score', 0)
    category_id = request.session.get('question_ids', [0])[0]
    category = Category.objects.get(id=Question.objects.get(id=category_id).category.id)
    
    coins_earned = score // 2  # Example calculation
    
    # Save attempt
    QuizAttempt.objects.create(
        user=request.user,
        category=category,
        score=score,
        coins_earned=coins_earned
    )
    
    # Update user profile
    profile = UserProfile.objects.get(user=request.user)
    profile.total_score += score
    profile.coins += coins_earned
    profile.save()
    
    return render(request, 'quiz/result.html', {
        'score': score,
        'coins_earned': coins_earned,
        'category': category
    })

@login_required
def leaderboard(request):
    top_players = UserProfile.objects.order_by('-total_score')[:10]
    return render(request, 'quiz/leaderboard.html', {'top_players': top_players})

def lessons(request):
    return render(request, 'quiz/lessons.html')
def general_knowledge(request):
    return render(request, 'lessons/general-knowledge.html')  # Template file path

def sports(request):
    return render(request, 'lessons/sports.html')  # Template file path

def art_culture(request):
    return render(request, 'lessons/art_culture.html')  