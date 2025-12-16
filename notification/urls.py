from django.urls import include, path

urlpatterns = [
    path("v1/", include("notification.api.urls.user_urls")),
]
