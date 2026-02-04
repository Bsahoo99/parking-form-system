from django.db import models


class Region(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Ticket(models.Model):
    time = models.DateTimeField()
    street_address = models.CharField(max_length=200)
    day_of_week = models.CharField(max_length=20)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.street_address} ({self.time.strftime('%m/%d/%Y %H:%M')})"
