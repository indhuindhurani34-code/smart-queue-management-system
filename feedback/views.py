from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Feedback
from .serializers import FeedbackSerializer

@api_view(['GET', 'POST', 'OPTIONS'])
def feedback_api(request):
    if request.method == 'GET':
        data = Feedback.objects.all().order_by('-id')
        serializer = FeedbackSerializer(data, many=True)
        return Response({
            "status": "success",
            "data": serializer.data
        })

    if request.method == 'POST':
        serializer = FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": "created"}, status=201)
        return Response(serializer.errors, status=400)
