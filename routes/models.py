from django.db import models

class AirportRoute(models.Model):
    airport_code = models.CharField(max_length=10)
    position = models.IntegerField()
    duration = models.IntegerField()  

    class Meta:
        ordering = ['position']
        indexes = [
            models.Index(fields=['airport_code', 'position']),
        ]

    def __str__(self):
        return f"{self.airport_code} | Pos {self.position} | {self.duration} mins"
