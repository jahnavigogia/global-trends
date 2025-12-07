from rest_framework import serializers

class ArticleListSerializer(serializers.Serializer):
    title = serializers.CharField()
    author = serializers.CharField(allow_null=True)
    source = serializers.SerializerMethodField()
    published = serializers.SerializerMethodField()
    url = serializers.CharField()

    def get_source(self, obj):
        return obj.get("source", {}).get("name")

    def get_published(self, obj):
        return obj.get("publishedAt", "").replace("T", " ").replace("Z", "")



class ArticleDetailSerializer(serializers.Serializer):
    title = serializers.CharField()
    author = serializers.CharField(allow_null=True)
    description = serializers.CharField(allow_null=True)
    content = serializers.CharField(allow_null=True)
    source = serializers.DictField()
    publishedAt = serializers.CharField()
    url = serializers.CharField()
