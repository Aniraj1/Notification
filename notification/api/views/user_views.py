from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.throttling import UserRateThrottle

# from globalutils import custompermissions
from globalutils.returnobject import project_return
from notification.api.serializer import (
    CreateNotificationSerializer,
    ReadNotificationSerializer,
)
from notification.api.utils import send_notification
from notification.notify import Notification


class NotificationViews(GenericAPIView):
    """
    - API to fetch all the notification of the logged in user
    - API to post a new notification
    """

    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated, custompermissions.IsUser]
    # throttle_classes = [UserRateThrottle]

    @extend_schema(
        tags=["notification"],
        parameters=[
            OpenApiParameter(
                name="read",
                type=int,
                description="where 0=False & 1=True.",
                required=False,
            ),
        ],
    )
    def get(self, request, *args, **kwargs):
        notification_instance = Notification(str(request.user.id))
        page = 1
        page_size = 10
        if request.GET.get("page_size"):
            page_size = int(request.GET.get("page_size"))
        if request.GET.get("page"):
            page = int(request.GET.get("page"))
        user_notifications = notification_instance.get_user_notification(
            page_size=page_size, page=page, request=request
        )
        return project_return(
            message="Successfully fetched.",
            data=user_notifications,
            status=status.HTTP_200_OK,
        )

    @extend_schema(tags=["notification"], request=CreateNotificationSerializer)
    def post(self, request, *args, **kwargs):
        serializer = CreateNotificationSerializer(data=request.data)

        if not serializer.is_valid():
            return project_return(
                message="Invalid data.",
                error=serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        notification_response = send_notification(request=request)

        if notification_response is True:
            return project_return(
                message="At leasst one user must be valid in order to send notification.",
                status=status.HTTP_400_BAD_REQUEST,
            )

        return project_return(
            message="Successfully sent.", status=status.HTTP_200_OK
        )


class UnreadNotificationView(GenericAPIView):
    """
    - counts unread notification
    """

    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated, custompermissions.IsUser]
    # throttle_classes = [UserRateThrottle]

    @extend_schema(tags=["notification"])
    def get(self, request, *args, **kwargs):
        notification_instance = Notification(str(request.user.id))
        user_notifications = notification_instance.count_unread_notification()

        return project_return(
            message="Successfully fetched.",
            data=user_notifications,
            status=status.HTTP_200_OK,
        )


class ReadAllNotificationView(GenericAPIView):
    """
    - API to Read all the notification of the logged in user
    """

    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated, custompermissions.IsUser]
    # throttle_classes = [UserRateThrottle]

    @extend_schema(tags=["notification"], request=ReadNotificationSerializer)
    def put(self, request, *args, **kwargs):
        notification_instance = Notification(str(request.user.id))
        notification_instance.read_all_notification()

        return project_return(
            message="Read successful.",
            status=status.HTTP_200_OK,
        )


class ReadEachNotificationView(GenericAPIView):
    """
    - API to Read each notification of the logged in user
    """

    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated, custompermissions.IsUser]
    # throttle_classes = [UserRateThrottle]

    @extend_schema(tags=["notification"], request=ReadNotificationSerializer)
    def put(self, request, *args, **kwargs):
        notification_instance = Notification(str(request.user.id))
        notification_instance.read_each_notification(
            notification_id=kwargs.get("notification_id")
        )

        return project_return(
            message="Read successful.",
            status=status.HTTP_200_OK,
        )
