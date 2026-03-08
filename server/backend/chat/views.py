from google import genai
from django.conf import settings
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from .serializers import ChatSerializer


client = genai.Client(api_key=settings.GEMINI_API_KEY)

class ChatbotAPIView(APIView):
    """
    Simple AI chatbot API using Google Gemini.
    """

    def post(self, request):
        message = request.data.get("message")

        if not message:
            return Response(
                {"error": "Message is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Send message to Gemini model
            response = client.models.generate_content(
                model="gemini-3-flash-preview",  # Free tier recommended
                contents=message
            )

            return Response({
                "reply": response.text
            })

        except Exception as e:
            # Catch quota errors or any other exceptions
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
