import uuid

from django.utils import timezone

from notification.notification_db_config import MongoConfig


class Notification(MongoConfig):
    """
    This is main class where all methods related to notification are defined.
    """

    def __init__(
        self,
        user_id,
        notification_type="self-generated",
        notification_detail="Default",
        module_type="Default",
    ):
        self.USER_ID = user_id
        self.NOTIFICATION_TYPE = notification_type
        self.NOTIFICATION_DETAIL = notification_detail
        self.MODULE_TYPE = module_type
        self.READ_STATUS = False
        self.CREATED_AT = timezone.now()
        self.MODIFIED_AT = timezone.now()

    def save_obj(self):
        return {
            "_id": str(uuid.uuid4()),
            "USER_ID": self.USER_ID,
            "NOTIFICATION_TYPE": self.NOTIFICATION_TYPE,
            "NOTIFICATION_DETAIL": self.NOTIFICATION_DETAIL,
            "MODULE_TYPE": self.MODULE_TYPE,
            "READ_STATUS": self.READ_STATUS,
            "CREATED_AT": self.CREATED_AT,
            "MODIFIED_AT": self.MODIFIED_AT,
        }

    def save_notification(self, **kwargs):
        return super().save_notification(self.save_obj(), **kwargs)

    def get_user_notification(self, page_size=10, page=1, **kwargs):
        return super().get_user_notification(
            self.USER_ID, page_size=page_size, page=page, **kwargs
        )

    def count_unread_notification(self, **kwargs):
        return super().count_unread_notification(self.USER_ID)

    def read_all_notification(self, **kwargs):
        return super().read_all_notification(self.USER_ID)

    def read_each_notification(self, notification_id, **kwargs):
        return super().read_each_notification(notification_id)

    def add_in_bulk_notification(self, list_of_users_id, **kwargs):
        return super().add_in_bulk_notification(
            list_of_users_id, self.save_obj()
        )
