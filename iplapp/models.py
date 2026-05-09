from django.db import models

# Create your models here.

class Player(models.Model):
    p_id = models.CharField(primary_key=True)
    jersey_no = models.IntegerField()
    p_name = models.CharField(max_length=100)
    runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)
    t_name = models.CharField(max_length=100)
    SPECIALIZATION_CHOICES = [
        ('batsman', 'Batsman'),
        ('bowler', 'Bowler'),
        ('allrounder', 'Allrounder'),
    ]
    specialization = models.CharField(max_length=20, choices=SPECIALIZATION_CHOICES)
    image_urls = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.p_name
