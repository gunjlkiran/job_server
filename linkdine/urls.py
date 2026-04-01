
from django.urls import path, include
from . import views
urlpatterns = [
    path("", views.login_page, name="login"),
    path("home", views.home_page, name="home"),
    path("sync_job", views.sync_job, name="sync_job"),
    path("apply_position/<int:pos>", views.apply_pos, name="apply_pos")

]


