from django.db import models

class Expense(models.Model):
    amount = models.IntegerField()
    category = models.CharField(max_length=100)
    date = models.DateField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.category

