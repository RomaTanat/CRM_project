from django.shortcuts import render
from django.views import View
from rest_framework import viewsets, views, response, permissions
from lms_service.models import LessonCompletion, Enrollment, Course
from lms_service.serializers import LessonCompletionSerializer
from .models import ParentStudentLink
from .serializers import ParentStudentLinkSerializer

class ParentStudentLinkViewSet(viewsets.ModelViewSet):
    queryset = ParentStudentLink.objects.all()
    serializer_class = ParentStudentLinkSerializer
    permission_classes = [permissions.IsAuthenticated]

class StudentProgressView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

class StudentProgressPageView(View):
    def get(self, request):
        parent = request.user
        links = ParentStudentLink.objects.filter(parent=parent)
        students_data = []
        for link in links:
            student = link.student
            enrollments = Enrollment.objects.filter(student=student)
            courses = [enrollment.course for enrollment in enrollments]

            progress_data = []
            for course in courses:
                lessons = course.lessons.all()
                completed_lessons = LessonCompletion.objects.filter(student=student, lesson__in=lessons)

                progress_data.append({
                    'course': course.title,
                    'completed_lessons': completed_lessons.count(),
                    'total_lessons': lessons.count(),
                })

            students_data.append({
                'student': student,
                'progress': progress_data
            })

        return render(request, 'student_progress.html', {'students': students_data})

class StudentProgressAPIView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, student_id):
        parent = request.user
        try:
            link = ParentStudentLink.objects.get(parent=parent, student_id=student_id)
            student = link.student

            enrollments = Enrollment.objects.filter(student=student)
            courses = [enrollment.course for enrollment in enrollments]

            progress_data = []
            for course in courses:
                lessons = course.lessons.all()
                completed_lessons = LessonCompletion.objects.filter(student=student, lesson__in=lessons)

                progress_data.append({
                    'course': course.title,
                    'completed_lessons': completed_lessons.count(),
                    'total_lessons': lessons.count(),
                })

            return response.Response(progress_data)
        except ParentStudentLink.DoesNotExist:
            return response.Response({'error': 'You are not linked to this student.'}, status=403)
