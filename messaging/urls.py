from django.urls import path
from . import views

urlpatterns = [
    path('inbox/', views.inbox, name='inbox'),
    path('send/<int:property_id>/<int:receiver_id>/', views.send_message, name='send_message'),
    path('conversation/<int:property_id>/<int:receiver_id>/', views.conversation, name='conversation'),
]
