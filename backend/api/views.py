from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ContactMessage


class ContactCreateView(APIView):
    def post(self, request):
        name = request.data.get("name")
        email = request.data.get("email")
        message = request.data.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

        return Response(
            {"message": "Contact form submitted successfully"},
            status=status.HTTP_201_CREATED
        )