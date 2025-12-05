#
# url_api.py
#
from django.urls import path
from . import views

# path( 'api/' )
urlpatterns = [
    path( '', views.api_root, name='api_root' ), # api home

    path( 'createDS/',  views.api_CreateDS,  name='createDS'  ),

    # non-authorization
    path( 'checkDS/',   views.api_CheckDS,   name='checkDS'   ),

    # Create new key for current user
    path( 'createKey/', views.api_CreateKey, name='createKey' ),

    # GET list id/info keys of current user
    path( 'key/',       views.api_KeyList,   name='keys' ),

    # GET, DELETE, one key of current user
    path( 'key/<int:key_id>/', views.api_Key, name='key' ),
]
