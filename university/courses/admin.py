from django.contrib import admin
from django.db.models import Count
from .models import Student, Instructor, Course, Enrollment

class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 1
    fields = ("student", "enrollment_date", "grade")  # Removed autocomplete_fields

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    search_fields = ("name", "email")
    list_filter = ("department",)
    list_display = ("name", "email", "department", "enrollment_date")
    ordering = ("name",)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "instructor", "enrolled_count")
    list_select_related = ("instructor",)
    inlines = (EnrollmentInline,)
    search_fields = ("code", "title")
    list_filter = ("instructor", "credits")

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(_enrolled_count=Count("enrollments"))

    def enrolled_count(self, obj):
        return getattr(obj, "_enrolled_count", obj.enrollments.count())
    enrolled_count.short_description = "Enrolled Students"
    enrolled_count.admin_order_field = "_enrolled_count"

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "department", "course_count")
    search_fields = ("name", "email")

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(_course_count=Count("courses"))

    def course_count(self, obj):
        return getattr(obj, "_course_count", obj.courses.count())
    course_count.short_description = "Number of Courses"
    course_count.admin_order_field = "_course_count"

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "enrollment_date", "grade")
    search_fields = ("student__name", "course__code", "course__title")
    list_filter = ("enrollment_date",)
