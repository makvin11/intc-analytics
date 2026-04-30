from django.db import models

class Review(models.Model):
    SOURCE_CHOICES = [('2gis','2GIS'),('instagram','Instagram'),('vk','ВКонтакте')]
    SENTIMENT_CHOICES = [('positive','Положительный'),('negative','Отрицательный'),('neutral','Нейтральный')]
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES)
    author = models.CharField(max_length=100)
    text = models.TextField()
    rating = models.IntegerField(null=True, blank=True)
    sentiment = models.CharField(max_length=10, choices=SENTIMENT_CHOICES)
    category = models.CharField(max_length=100, blank=True)
    is_answered = models.BooleanField(default=False)
    created_at = models.DateTimeField()
    class Meta:
        ordering = ['-created_at']
    def __str__(self):
        return f"{self.author} [{self.source}]"

class InstagramPost(models.Model):
    caption = models.TextField()
    likes = models.IntegerField(default=0)
    comments = models.IntegerField(default=0)
    reach = models.IntegerField(default=0)
    emoji = models.CharField(max_length=10, default='📸')
    bg_color = models.CharField(max_length=20, default='#fce7f3')
    published_at = models.DateTimeField()
    class Meta:
        ordering = ['-likes']
    def __str__(self):
        return self.caption[:60]

class Competitor(models.Model):
    name = models.CharField(max_length=100)
    rating_2gis = models.FloatField()
    reviews_count = models.IntegerField()
    instagram_followers = models.IntegerField()
    is_us = models.BooleanField(default=False)
    def __str__(self):
        return self.name

class MonthlyStats(models.Model):
    month = models.CharField(max_length=20)
    year = models.IntegerField()
    month_order = models.IntegerField()
    reviews_2gis = models.IntegerField(default=0)
    reviews_instagram = models.IntegerField(default=0)
    ig_reach = models.IntegerField(default=0)
    ig_likes = models.IntegerField(default=0)
    ig_followers = models.IntegerField(default=0)
    class Meta:
        ordering = ['year','month_order']
    def __str__(self):
        return f"{self.month} {self.year}"
