from django.db import models
from django.conf import settings

class ParentStudentLink(models.Model):
    parent = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='linked_students', on_delete=models.CASCADE)
    student = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='linked_parents', on_delete=models.CASCADE)

    class Meta:
        unique_together = ('parent', 'student')

    def __str__(self):
        return f'{self.parent} is linked to {self.student}'
