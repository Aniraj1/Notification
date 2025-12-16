from __future__ import absolute_import, unicode_literals

from celery import shared_task

from notification.api import const
from notification.notify import Notification


@shared_task(bind=True, max_retries=3)
def send_to_all_notification(
    self, list_of_users_id, notification_type, notification_detail, module_type
):
    try:
        notification = Notification(
            user_id="default",
            notification_type=notification_type,
            notification_detail=notification_detail,
            module_type=module_type,
        )
        notification.add_in_bulk_notification(list_of_users_id=list_of_users_id)
        return True
    except Exception as e:
        raise self.retry(exc=e, countdown=5)


@shared_task(bind=True, max_retries=3)
def access_revoke_notification(
    self,
    list_of_users_id,
    user_detail,
    resource_name,
    action,
):
    try:
        notification = Notification(
            user_id="default",
            notification_type=const.NOTIFICATION_TYPE.get("eventgen"),
            notification_detail=const.access_revoke_delete_message(
                resource_name, user_detail
            )
            if action == "DELETE"
            else const.access_revoke_archived_message(
                resource_name, user_detail
            ),
            module_type=const.MODULE_TYPE.get(
                "access-delete" if action == "DELETE" else "access-archive"
            ),
        )
        notification.add_in_bulk_notification(list_of_users_id=list_of_users_id)

        return True
    except Exception as e:
        raise self.retry(exc=e, countdown=5)


@shared_task(bind=True, max_retries=3)
def user_delete_notification(self, list_of_users_id, username):
    try:
        notification = Notification(
            user_id="default",
            notification_type=const.NOTIFICATION_TYPE.get("eventgen"),
            notification_detail=const.user_delete_message(username),
            module_type=const.MODULE_TYPE.get("fileshare"),
        )
        notification.add_in_bulk_notification(list_of_users_id=list_of_users_id)

        return True
    except Exception as e:
        raise self.retry(exc=e, countdown=5)


@shared_task(bind=True, max_retries=3)
def register_notification(self, user_id):
    try:
        notification = Notification(
            user_id=str(user_id),
            notification_type=const.NOTIFICATION_TYPE.get("eventgen"),
            notification_detail=const.welcome_message(),
            module_type=const.MODULE_TYPE.get("register"),
        )
        notification.save_notification()

        return True
    except Exception as e:
        raise self.retry(exc=e, countdown=5)


@shared_task(bind=True, max_retries=3)
def password_notification(self, user_id, action=None):
    try:
        notification = Notification(
            user_id=str(user_id),
            notification_type=const.NOTIFICATION_TYPE.get("eventgen"),
            notification_detail=const.password_message(),
            module_type=const.MODULE_TYPE.get("change-password")
            if action == "change-password"
            else const.MODULE_TYPE.get("forgot-password"),
        )
        notification.save_notification()

        return True
    except Exception as e:
        raise self.retry(exc=e, countdown=5)


@shared_task(bind=True, max_retries=3)
def notify_shared_associates(
    self, list_of_users, user_detail, serialized_resource
):
    try:
        notification = Notification(
            user_id="default",
            notification_type=const.NOTIFICATION_TYPE.get("eventgen"),
            notification_detail=const.shared_notification_message_multiple(
                user_detail=user_detail, resources=serialized_resource
            )
            if len(serialized_resource) > 1
            else const.shared_notification_message_single(
                user_detail=user_detail, resources=serialized_resource
            ),
            module_type=const.MODULE_TYPE.get("fileshare"),
        )
        notification.add_in_bulk_notification(list_of_users_id=list_of_users)
        return True
    except Exception as e:
        raise self.retry(exc=e, countdown=5)
