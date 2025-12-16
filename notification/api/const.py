# from fileshare.model.resource import Resource

NOTIFICATION_TYPE = {
    "selfgen": "SELF-GENERATED",
    "usergen": "USER-GENERATED",
    "eventgen": "EVENT-GENERATED",
}
MODULE_TYPE = {
    "fileshare": "FILE_MANAGEMENT:SHARING",
    "register": "AUTH:ACCOUNT_CREATION",
    "forgot-password": "AUTH:FORGOT_PASSWORD",
    "change-password": "AUTH:CHANGE_PASSWORD",
    "file-delete": "FILE_MANAGEMENT:DELETION",
    "file-archive": "FILE_MANAGEMENT:ARCHIVE",
    "access-delete": "FILE_MANAGEMENT:REVOKE_ACCESS_DELETION",
    "access-archive": "FILE_MANAGEMENT:REVOKE_ACCESS_ARCHIVE",
}


def user_delete_message(username):
    return {
        "message": "All resources shared by #username# has been deleted.",
        "username": username,
    }


def chat_file_deleted_message(resource_name, user_detail):
    # username = user_detail.username
    username = "james"
    return {
        "message": (
            "The file #file_name# shared to you has been deleted by #username#.\n"
            "Related Chat history cleared."
        ),
        "username": username,
        "file_name": "resource_name",
        "full_name": (
            (
                user_detail.user_detail.first_name
                + " "
                + user_detail.user_detail.last_name
            )
            if hasattr(user_detail, "user_detail")
            else None
        ),
        "profile_img": user_detail.profile_img,
    }


def chat_file_archived_message(resource_name, user_detail):
    username = user_detail.username
    return {
        "message": (
            "The file #file_name# shared to you has been deleted by #username#.\n"
            "Related Chat history remains visible."
        ),
        "username": username,
        "file_name": resource_name,
        "full_name": (
            (
                user_detail.user_detail.first_name
                + " "
                + user_detail.user_detail.last_name
            )
            if hasattr(user_detail, "user_detail")
            else None
        ),
        "profile_img": user_detail.profile_img,
    }


def access_revoke_delete_message(resource_name, user_detail):
    username = user_detail.username
    return {
        "message": (
            "Your access to file: #file_name# has been revoked by #username#.\n"
            "Related Chat history cleared."
        ),
        "username": username,
        "file_name": resource_name,
        "full_name": (
            (
                user_detail.user_detail.first_name
                + " "
                + user_detail.user_detail.last_name
            )
            if hasattr(user_detail, "user_detail")
            else None
        ),
        "profile_img": user_detail.profile_img,
    }


def access_revoke_archived_message(resource_name, user_detail):
    username = user_detail.username
    return {
        "message": (
            "Your access to file: #file_name# has been revoked by #username#.\n"
            "Related Chat history remains visible."
        ),
        "username": username,
        "file_name": resource_name,
        "full_name": (
            (
                user_detail.user_detail.first_name
                + " "
                + user_detail.user_detail.last_name
            )
            if hasattr(user_detail, "user_detail")
            else None
        ),
        "profile_img": user_detail.profile_img,
    }


def shared_notification_message_single(user_detail, resources):
    username = user_detail.username
    resource_detail = Resource.objects.get(id__in=resources)
    file_list = [
        {
            "resource_id": str(resource_detail.id),
            "file_name": resource_detail.file_name,
            "file_size": resource_detail.file_size,
        }
    ]
    return {
        "message": "#username# shared a file with you.",
        "file_list": file_list,
        "username": username,
        "full_name": (
            (
                user_detail.user_detail.first_name
                + " "
                + user_detail.user_detail.last_name
            )
            if hasattr(user_detail, "user_detail")
            else None
        ),
        "profile_img": user_detail.profile_img,
    }


def shared_notification_message_multiple(user_detail, resources):
    username = user_detail.username
    resource_detial = Resource.objects.filter(id__in=resources)
    file_list = [
        {
            "resource_id": str(each.id),
            "file_name": each.file_name,
            "file_size": each.file_size,
        }
        for each in resource_detial
    ]
    return {
        "message": "#username# shared multiple files with you.",
        "file_list": file_list,
        "username": username,
        "full_name": (
            (
                user_detail.user_detail.first_name
                + " "
                + user_detail.user_detail.last_name
            )
            if hasattr(user_detail, "user_detail")
            else None
        ),
        "profile_img": user_detail.profile_img,
    }


def welcome_message():
    return {"message": "Welcome aboard to Inteliome."}


def password_message():
    return {"message": "Your password has been successfully changed."}
