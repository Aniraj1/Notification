from rest_framework import serializers

NOTIFICATION_TYPE = (
    ("SELF-GENERATED", "SELF-GENERATED"),
    ("EVENT-GENERATED", "EVENT-GENERATED"),
    ("USER-GENERATED", "USER-GENERATED"),
)
MODULE_TYPE = (
    ("File Management", "File Management"),
    ("DEFAULT", "DEFAULT"),
)


class CreateNotificationSerializer(serializers.Serializer):
    notification_detail = serializers.CharField(required=True)
    notification_type = serializers.ChoiceField(choices=NOTIFICATION_TYPE)
    module_type = serializers.ChoiceField(choices=MODULE_TYPE)
    to_roles = serializers.ListField(
        child=serializers.UUIDField(), required=False
    )
    to_groups = serializers.ListField(
        child=serializers.UUIDField(), required=False
    )
    to_users = serializers.ListField(
        child=serializers.UUIDField(), required=False
    )
    to_designations = serializers.ListField(
        child=serializers.UUIDField(), required=False
    )


class ReadNotificationSerializer(serializers.Serializer):
    read_status = serializers.BooleanField(default="True")
