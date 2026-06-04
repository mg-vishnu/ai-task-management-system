from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from documents.models import Document
from logs.utils import create_log

from .models import SearchHistory
from .serializers import SearchSerializer
from .services import generate_embedding
from .faiss_store import search_document


class SemanticSearchView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def post(self, request):

        serializer = SearchSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        query = serializer.validated_data[
            "query"
        ]

        # Save search history
        SearchHistory.objects.create(
            user=request.user,
            query=query
        )

        # Activity log
        create_log(
            request.user,
            "SEARCH",
            query
        )

        # Generate embedding
        query_embedding = generate_embedding(
            query
        )

        # Search in FAISS
        results = search_document(
            query_embedding
        )

        documents = []

        for idx in results[0]:

            try:

                document = Document.objects.filter(vector_id=idx).first()
                if document:
                    documents.append({
        "id": document.id,
        "title": document.title,
        "content": document.content[:500]
    })

            except Document.DoesNotExist:
                continue

        return Response(documents)