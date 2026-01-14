from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import hashlib


class ShangriLaCitizenCode(models.Model):
    """Model to store valid Shangri-La Citizen Codes"""
    code = models.CharField(max_length=10, unique=True, primary_key=True)
    is_used = models.BooleanField(default=False)
    used_by = models.OneToOneField('Voter', on_delete=models.SET_NULL, null=True, blank=True, related_name='scc_code')
    
    def __str__(self):
        return self.code
    
    class Meta:
        db_table = 'shangri_la_citizen_codes'


class Voter(models.Model):
    """Model for registered voters"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='voter_profile')
    full_name = models.CharField(max_length=200)
    date_of_birth = models.DateField()
    scc = models.CharField(max_length=10, unique=True)
    registered_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.full_name} ({self.user.email})"
    
    @property
    def age(self):
        from datetime import date
        today = date.today()
        return today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
    
    class Meta:
        db_table = 'voters'


class ElectionCommission(models.Model):
    """Model for Election Commission account"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='ec_profile')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"EC Account - {self.user.email}"
    
    class Meta:
        db_table = 'election_commission'


class Referendum(models.Model):
    """Model for referendums"""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('open', 'Open'),
        ('closed', 'Closed'),
    ]
    
    title = models.TextField()
    description = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    opened_at = models.DateTimeField(null=True, blank=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    is_ever_opened = models.BooleanField(default=False)  # Once opened, title/desc/options become read-only
    
    def __str__(self):
        return self.title[:50]
    
    def total_votes(self):
        return Vote.objects.filter(referendum=self).count()
    
    def check_auto_close(self):
        """Check if referendum should be auto-closed (50% of registered voters voted for one option)"""
        if self.status != 'open':
            return False
        
        total_registered_voters = Voter.objects.count()
        if total_registered_voters == 0:
            return False
        
        threshold = total_registered_voters // 2
        
        # Check if any option has reached 50% threshold
        for option in self.options.all():
            if option.vote_count() >= threshold:
                self.status = 'closed'
                self.closed_at = timezone.now()
                self.save()
                return True
        
        return False
    
    class Meta:
        db_table = 'referendums'
        ordering = ['-created_at']


class ReferendumOption(models.Model):
    """Model for referendum options"""
    referendum = models.ForeignKey(Referendum, on_delete=models.CASCADE, related_name='options')
    option_text = models.TextField()
    option_order = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.referendum.title[:30]} - {self.option_text[:30]}"
    
    def vote_count(self):
        return Vote.objects.filter(option=self).count()
    
    class Meta:
        db_table = 'referendum_options'
        ordering = ['option_order']


class Vote(models.Model):
    """Model for votes cast"""
    voter = models.ForeignKey(Voter, on_delete=models.CASCADE, related_name='votes')
    referendum = models.ForeignKey(Referendum, on_delete=models.CASCADE, related_name='votes')
    option = models.ForeignKey(ReferendumOption, on_delete=models.CASCADE, related_name='votes')
    voted_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'votes'
        unique_together = ('voter', 'referendum')  # Each voter can vote only once per referendum
        ordering = ['-voted_at']
    
    def __str__(self):
        return f"{self.voter.full_name} voted in {self.referendum.title[:30]}"
