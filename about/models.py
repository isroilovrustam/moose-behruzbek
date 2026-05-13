from django.db import models



class About(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    how_i_work = models.TextField()

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Admin(models.Model):
    full_name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='admin/')
    body = models.TextField()
    twitter = models.URLField()
    instagram = models.URLField()
    facebook = models.URLField()

    def __str__(self):
        return self.full_name
