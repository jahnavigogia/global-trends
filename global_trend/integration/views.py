from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .services import fetch_all, FetchError
from .serializers import ArticleListSerializer, ArticleDetailSerializer


class HeadlinesListView(APIView):
    """
    Returns list of Top Headlines from NewsAPI.
    Supports filtering using:
    """
    def get(self, request):
        try:
            cache = fetch_all()
        except FetchError as e:
            return Response({"error": str(e)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

        articles = cache.get("headlines", [])

        # filtering by title
        q = request.query_params.get("q")
        if q:
            articles = [a for a in articles if q.lower() in (a.get("title") or "").lower()]

        serializer = ArticleListSerializer(articles, many=True)
        return Response(serializer.data)


class HeadlinesDetailView(APIView):
    """
    Returns a single Top Headlines article using index:
    GET /api/headlines/<index>/
    """
    def get(self, request, index):
        try:
            cache = fetch_all()
        except FetchError as e:
            return Response({"error": str(e)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

        articles = cache.get("headlines", [])

        if index < 0 or index >= len(articles):
            return Response({"error": "Article not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = ArticleDetailSerializer(articles[index])
        return Response(serializer.data)


class TechListView(APIView):
    """
    Returns list of Technology articles from NewsAPI.
    Supports filtering using:
    GET /api/tech/?q=keyword
    """
    def get(self, request):
        try:
            cache = fetch_all()
        except FetchError as e:
            return Response({"error": str(e)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

        articles = cache.get("tech", [])

        # filtering by title
        q = request.query_params.get("q")
        if q:
            articles = [a for a in articles if q.lower() in (a.get("title") or "").lower()]

        serializer = ArticleListSerializer(articles, many=True)
        return Response(serializer.data)


class TechDetailView(APIView):
    """
    Returns a single Technology article using index:
    GET /api/tech/<index>/
    """
    def get(self, request, index):
        try:
            cache = fetch_all()
        except FetchError as e:
            return Response({"error": str(e)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

        articles = cache.get("tech", [])

        if index < 0 or index >= len(articles):
            return Response({"error": "Article not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = ArticleDetailSerializer(articles[index])
        return Response(serializer.data)
