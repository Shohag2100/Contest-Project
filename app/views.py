from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Contest, Video, Vote, Report
from .serializers import ContestSerializer, VideoSerializer, VoteSerializer, ReportSerializer
from django.shortcuts import get_object_or_404

class ContestListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        contests = Contest.objects.all()
        serializer = ContestSerializer(contests, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ContestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VideoUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        contest_id = request.data.get('contest_id')
        contest = get_object_or_404(Contest, id=contest_id)
        video_serializer = VideoSerializer(data=request.data)
        if video_serializer.is_valid():
            video_serializer.save(user=request.user, contest=contest)
            return Response(video_serializer.data, status=status.HTTP_201_CREATED)
        return Response(video_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VoteView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, video_id):
        video = get_object_or_404(Video, id=video_id)
        vote_type = request.data.get('vote_type')  # like or dislike
        if vote_type not in ['like', 'dislike']:
            return Response({"error": "Invalid vote type."}, status=status.HTTP_400_BAD_REQUEST)

        if Vote.objects.filter(user=request.user, video=video).exists():
            return Response({"error": "You have already voted on this video."}, status=status.HTTP_400_BAD_REQUEST)

        Vote.objects.create(user=request.user, video=video, vote_type=vote_type)
        return Response({"message": f"Vote recorded as {vote_type}"}, status=status.HTTP_200_OK)

class ReportView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, video_id):
        video = get_object_or_404(Video, id=video_id)
        report_serializer = ReportSerializer(data=request.data)
        if report_serializer.is_valid():
            report_serializer.save(user=request.user, video=video)
            return Response(report_serializer.data, status=status.HTTP_201_CREATED)
        return Response(report_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

