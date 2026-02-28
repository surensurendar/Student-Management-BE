# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from .models import Student
# from .serializers import StudentSerializer
# from django.shortcuts import get_object_or_404



# @api_view(['GET', 'POST'])
# def student_list(request):

#     #  GET - List all students
#     # if request.method == 'GET':
#     #     students = Student.objects.all()
#     #     serializer = StudentSerializer(students, many=True)
#     #     return Response(serializer.data)

#     #  POST - Create new student
#     elif request.method == 'POST':
#         serializer = StudentSerializer(data=request.data)
        
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
        
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



# @api_view(['GET'])
# def student_detail(request, pk):
#     student = get_object_or_404(Student, pk=pk)
#     serializer = StudentSerializer(student)
#     return Response(serializer.data)

# @api_view(['GET', 'PUT', 'DELETE'])
# def student_detail(request, pk):

#     try:
#         student = Student.objects.get(pk=pk)
#     except Student.DoesNotExist:
#         # Return 204 even if student not found
#         return Response(status=status.HTTP_204_NO_CONTENT)

#     # GET
#     if request.method == 'GET':
#         serializer = StudentSerializer(student)
#         return Response(serializer.data)

#     # PUT
#     if request.method == 'PUT':
#         serializer = StudentSerializer(student, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     # DELETE
#     if request.method == 'DELETE':
#         Student.objects.filter(pk=pk).delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


from rest_framework.viewsets import ModelViewSet
from .models import Student
from .serializers import StudentSerializer


class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer