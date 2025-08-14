from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer

@api_view(["GET", "POST"])
def books(request):
    if request.method == "GET":
        qs = Book.objects.all()
        return Response(BookSerializer(qs, many=True).data, status=status.HTTP_200_OK)

    # POST
    serializer = BookSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
