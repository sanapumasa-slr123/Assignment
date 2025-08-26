# tweets/views.py
from django.shortcuts import render, redirect
from .forms import TweetForm

def create_tweet(request):
    if request.method == 'POST':
        form = TweetForm(request.POST)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user # Assuming a logged-in user
            tweet.save()
            return redirect('some_success_url') # Replace with your success URL
    else:
        form = TweetForm()
    return render(request, 'tweets/create_tweet.html', {'form': form})