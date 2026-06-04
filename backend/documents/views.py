from rest_framework import generics
from rest_framework.permissions import (
    IsAuthenticated
)

from .models import Document
from .serializers import (
    DocumentSerializer
)

from accounts.permissions import (
    IsAdmin
)

from logs.utils import create_log

from search.services import (
    generate_embedding
)

from search.faiss_store import (
    add_document,
    index
)


class DocumentUploadView(
    generics.CreateAPIView
):
    permission_classes = [IsAuthenticated]

    queryset = (
        Document.objects.all()
    )

    serializer_class = (
        DocumentSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    def perform_create(
        self,
        serializer
    ):

        document = serializer.save()

        embedding = (
            generate_embedding(
                document.content
            )
        )

        add_document(
            embedding
        )

        document.vector_id = (
            index.ntotal - 1
        )

        document.save()

        create_log(
            self.request.user,
            "DOCUMENT_UPLOAD",
            document.title
        )


class DocumentListView(
    generics.ListAPIView
):
    permission_classes = [IsAuthenticated]

    queryset = (
        Document.objects.all()
    )

    serializer_class = (
        DocumentSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]