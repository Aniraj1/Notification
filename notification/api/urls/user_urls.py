from django.urls import path

from notification.api.views import user_views

urlpatterns = [
    path(
        "notification/",
        user_views.NotificationViews.as_view(),
        name="NotificationViews",
    ),
    path(
        "unread-notification/",
        user_views.UnreadNotificationView.as_view(),
        name="UnreadNotificationView",
    ),
    path(
        "read-all-notification/",
        user_views.ReadAllNotificationView.as_view(),
        name="ReadAllNotificationView",
    ),
    path(
        "read-notification/<str:notification_id>/",
        user_views.ReadEachNotificationView.as_view(),
        name="ReadEachNotificationView",
    ),
]
