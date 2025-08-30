from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("shop/", views.product_list, name="shop"),
    path("files/", views.product_list1, name="files"),
    path("paper/", views.product_list2, name="paper"),
    path("pen/", views.product_list3, name="pen"),
    path("school/", views.product_list4, name="school"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
    path("cart/", views.cart_view, name="cart"),
    path("cart/add/<int:pk>/", views.add_to_cart_view, name="add_to_cart"),
    path("cart/update/<int:pk>/", views.update_cart_view, name="update_cart"),
    path("cart/remove/<int:pk>/", views.remove_from_cart_view, name="remove_from_cart"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),  # ✅ fixed
    path("about/", views.AboutView.as_view(), name="about"),
    path("contact/", views.ContactView.as_view(), name="contact"),
        path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
]
