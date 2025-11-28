from django.db import models
from django.contrib.auth.models import User


class Article(models.Model):
    author=models.ForeignKey(User,on_delete=models.CASCADE,)#cascade باعث میشه اگر userپاک بشه تمام مقالاتش هم پاک میشه
    title=models.CharField(max_length=100)
    body=models.TextField()
    image=models.ImageField(upload_to="images/articles")
    created=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)

    def __str__(self):

        return f"{self.title} - {self.body[:30]}"
    


class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.name} on {self.article}"
    

