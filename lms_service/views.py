from django.shortcuts import render
from django.views import View
from django.views.generic import TemplateView
from rest_framework import viewsets, views, response, permissions
from .models import Course, Lesson, Enrollment, LessonCompletion
from .serializers import CourseSerializer, LessonSerializer, EnrollmentSerializer, LessonCompletionSerializer

class LessonCompletionViewSet(viewsets.ModelViewSet):
    queryset = LessonCompletion.objects.all()
    serializer_class = LessonCompletionSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]

class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticated]

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]

class HomePageView(TemplateView):
    template_name = 'home.html'

class RecommendationView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

class CourseListView(View):
    def get(self, request):
        courses = Course.objects.all()
        return render(request, 'course_list.html', {'courses': courses})

class CourseDetailView(View):
    def get(self, request, course_id):
        course = Course.objects.get(id=course_id)
        lessons = course.lessons.all()
        return render(request, 'course_detail.html', {'course': course, 'lessons': lessons})

class NextLessonAPIView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, course_id):
        student = request.user
        try:
            course = Course.objects.get(id=course_id)
            last_completed_lesson_id = LessonCompletion.objects.filter(
                student=student,
                lesson__course=course
            ).order_by('-lesson__id').values_list('lesson_id', flat=True).first()

            if last_completed_lesson_id:
                next_lesson = Lesson.objects.filter(
                    course=course,
                    id__gt=last_completed_lesson_id
                ).order_by('id').first()
            else:
                next_lesson = Lesson.objects.filter(course=course).order_by('id').first()

            if next_lesson:
                serializer = LessonSerializer(next_lesson)
                return response.Response(serializer.data)
            else:
                return response.Response({'message': 'Course completed!'})
        except Course.DoesNotExist:
            return response.Response({'error': 'Course not found.'}, status=404)
