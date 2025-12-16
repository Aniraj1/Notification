import uuid
from math import ceil

from decouple import config
from pymongo import MongoClient

MONGO_URL = config("MONGO_URL", default="mongodb://localhost:27017/")
MONGO_DB = config("MONGO_DB", default="ai_main")
MONGO_COLLECTION = config("MONGO_COLLECTION", default="Notifications")


class MongoConfig:
    """
    This is mongo configure class to connect to mongodb.
    All logic  related mongo db are in these class and
    should follow all the methods in Notification class
    """

    client: MongoClient = MongoClient(MONGO_URL)
    db_name = MONGO_DB
    collection = MONGO_COLLECTION

    def database_instance(self):
        db = self.client[self.db_name]
        notification = db[self.collection]
        return notification

    def save_notification(self, save_obj, **kwargs):
        notification_obj = save_obj
        notification_obj.update(**kwargs)
        db_instance = self.database_instance()
        notification_id = db_instance.insert_one(notification_obj).inserted_id
        return notification_id

    def get_user_notification(self, user_id, page_size=10, page=1, **kwargs):
        notification_instance = self.database_instance()
        query = {"USER_ID": user_id}
        if "read" in kwargs.get("request").GET:
            read = int(kwargs.get("request").GET.get("read"))
            query["READ_STATUS"] = True if read == 1 else False

        total_notifications = notification_instance.count_documents(query)
        notifications = notification_instance.find(query).sort("CREATED_AT", -1)
        paginated_notifications = notifications.skip(
            page_size * (page - 1)
        ).limit(page_size)

        return {
            "total": total_notifications,
            "total_page": ceil(total_notifications / page_size),
            "results": list(paginated_notifications),
            "page": page,
        }

    def count_unread_notification(self, user_id, **kwargs):
        notification_instance = self.database_instance()
        get_count = notification_instance.count_documents(
            {"USER_ID": user_id, "READ_STATUS": False}
        )
        return {"count": get_count}

    def read_all_notification(self, user_id, **kwargs):
        notification_instance = self.database_instance()
        get_notification = notification_instance.update_many(
            {"USER_ID": user_id, "READ_STATUS": False},
            {"$set": {"READ_STATUS": True}},
        )
        return get_notification

    def read_each_notification(self, notification_id, **kwargs):
        notification_instance = self.database_instance()
        get_notification = notification_instance.update_many(
            {"_id": notification_id},
            {"$set": {"READ_STATUS": True}},
        )
        return get_notification

    def add_in_bulk_notification(self, list_of_users_id, save_obj, **kwargs):
        notification_instance = self.database_instance()
        notifications = [
            dict(save_obj, USER_ID=str(user_id), _id=str(uuid.uuid4()))
            for user_id in list_of_users_id
        ]
        return notification_instance.insert_many(notifications).inserted_ids
