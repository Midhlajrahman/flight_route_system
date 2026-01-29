from django.db import models

class AirportNode(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=180)
    duration = models.PositiveIntegerField(default=0, help_text="Duration/Distance value")
    
    left = models.ForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True, related_name='parent_left'
    )
    right = models.ForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True, related_name='parent_right'
    )

    def __str__(self):
        return f"{self.code}-{self.name} ({self.duration})"