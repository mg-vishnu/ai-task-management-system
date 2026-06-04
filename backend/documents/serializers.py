from rest_framework import serializers

from .models import Document


class DocumentSerializer(
    serializers.ModelSerializer
):

    uploaded_by_name = serializers.CharField(
        source="uploaded_by.username",
        read_only=True
    )

    class Meta:

        model = Document

        fields = [
            "id",
            "title",
            "file",
            "content",
            "vector_id",
            "uploaded_by",
            "uploaded_by_name",
            "created_at"
        ]

        read_only_fields = [
            "title",
            "content",
            "vector_id",
            "uploaded_by",
            "created_at"
        ]

    def create(
        self,
        validated_data
    ):

        uploaded_file = validated_data[
            "file"
        ]

        content = (
            uploaded_file.read()
            .decode("utf-8")
        )

        title = uploaded_file.name

        document = Document.objects.create(
            title=title,
            file=uploaded_file,
            content=content,
            uploaded_by=self.context[
                "request"
            ].user
        )

        return document