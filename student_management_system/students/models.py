from django.db import models


class Student(models.Model):

    # Student image
    image = models.ImageField(
        upload_to='students/',
        blank=True,
        null=True
    )

    # Student name
    name = models.CharField(max_length=100)

    # Student email
    email = models.EmailField(unique=True)

    # Course
    course = models.CharField(max_length=100)

    # Age
    age = models.IntegerField()

    # Address
    address = models.TextField()

    # Created date
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name