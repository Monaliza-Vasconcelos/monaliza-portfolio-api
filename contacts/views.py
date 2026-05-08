from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Contact
from .serializers import ContactSerializer

class ContactView(APIView):

    def post(self, request):
        serializer = ContactSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Mensagem enviada!"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=400)