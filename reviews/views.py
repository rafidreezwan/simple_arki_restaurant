
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Review
from .forms import ReviewForm

def reviews_list(request):
    reviews = Review.objects.filter(approved=True)[:20]
    return render(request, 'reviews/reviews_list.html', {'reviews': reviews})

def add_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thanks for your feedback!')
            return redirect('reviews_list')
    else:
        form = ReviewForm()
    return render(request, 'reviews/add_review.html', {'form': form})
