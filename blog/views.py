


from django.shortcuts import render, get_object_or_404
from blog.models import Article
from blog.forms import CommentForm



def post_detail(request, pk):
    article = get_object_or_404(Article, id=pk)
    comments = article.comments.all().order_by('-created')
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.save()
            form = CommentForm()
    else:
        form = CommentForm()
    context = {
        'article': article,
        'comments': comments,
        'form': form
    }
    return render(request, "blog/post_details.html", context)





