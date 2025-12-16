# from authuser.model.user import Group, User
from notification.api import tasks


def send_notification(request):
    """
    Send notification to all users
    """

    # check_users = User.objects.filter(
    #     id__in=request.data.get("to_users", [])
    # ).values_list("id", flat=True)

    # user_in_roles = User.objects.filter(
    #     roles__in=request.data.get("to_roles", [])
    # ).values_list("id", flat=True)

    # users_in_designation = User.objects.filter(
    #     designation__in=request.data.get("to_designations", [])
    # ).values_list("id", flat=True)

    # users_in_group = Group.objects.filter(
    #     id__in=request.data.get("to_groups", [])
    # ).values_list("users__id", flat=True)

    # if (
    #     not check_users
    #     and not user_in_roles
    #     and not users_in_designation
    #     and not users_in_group
    # ):
    #     return True

    # if check_users:
    #     tasks.send_to_all_notification.delay(
    #         list_of_users_id=check_users,
    #         notification_type=request.data.get("notification_type"),
    #         notification_detail=request.data.get("notification_detail"),
    #         module_type=request.data.get("module_type"),
    #     )

    # if user_in_roles:
    #     tasks.send_to_all_notification.delay(
    #         list_of_users_id=user_in_roles,
    #         notification_type=request.data.get("notification_type"),
    #         notification_detail=request.data.get("notification_detail"),
    #         module_type=request.data.get("module_type"),
    #     )

    # if users_in_designation:
    #     tasks.send_to_all_notification.delay(
    #         list_of_users_id=users_in_designation,
    #         notification_type=request.data.get("notification_type"),
    #         notification_detail=request.data.get("notification_detail"),
    #         module_type=request.data.get("module_type"),
    #     )

    # if users_in_group:
    #     tasks.send_to_all_notification.delay(
    #         list_of_users_id=users_in_group,
    #         notification_type=request.data.get("notification_type"),
    #         notification_detail=request.data.get("notification_detail"),
    #         module_type=request.data.get("module_type"),
    #     )
    
    tasks.send_to_all_notification.delay(
            list_of_users_id=[1],
            notification_type=request.data.get("notification_type"),
            notification_detail=request.data.get("notification_detail"),
            module_type=request.data.get("module_type"),
        )
