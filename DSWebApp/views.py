from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse, HttpResponseBadRequest, JsonResponse
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from django.conf.global_settings import DEBUG

from rest_framework            import views, status
from rest_framework.decorators import api_view
from rest_framework.response   import Response

from django.core.signing       import Signer, TimestampSigner, BadSignature, b64_decode, b64_encode

from random   import choice, seed
from datetime import date, datetime, timedelta

from .models  import UserInfo, UserKey, SerUserInfo, SerUserKey


def home( req ):
    return HttpResponse( 'Home page' )

# api

def api_root( req ) -> Response:
    return HttpResponse( 'API home page' )

@login_required
@api_view( ['GET'] )
def api_CreateDS( req ) -> Response: # return id-key
    pass

@api_view( ['GET', 'POST'] )
def api_CheckDS( req ) -> Response: # bool: True/False
    pass

@login_required
@api_view( ['GET', 'POST'] )
def api_CreateKey( req : HttpRequest ) -> Response:
    username = req.user.username

    if DEBUG: print( f'Username: {username}' ) # для отладки

    seed_value = None   # для ини-ции генератора случ. чисел
    if req.method == 'POST':
        seed_value = req.POST.get( 'seed', None )

    choose_list = r'QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm0123456789!@#$%^&()-_+=[]{};\/*|'
    key_len     = 64  # длина ключа
    key_prefix  = username + '-'

    if seed_value is not None:  # ини-ции генератора случ. чисел
        seed( seed_value )
    key_data = key_prefix  if key_prefix   else ''

    for i in range(key_len):
        key_data += choice( choose_list )  # private_key
    # username, key_data, hash_key
    key_hash = str( hash(key_data) ) # строка с хеш значением ключа по алгоритму CRC32
    
    if DEBUG: print( f'Private key: {key_data}' ) # для отладки
    if DEBUG: print( f'Hash of key: {key_hash}' ) # для отладки

    # UserInfo
    # SELECT COUNT(*) FROM UserInfo AS ui WHERE  ui.username = username;
    if UserInfo.objects.filter( username = username ).count() > 0:
        ui = UserInfo.objects.get( username = username )
    else:
        ui = UserInfo()
        ui.username = username
        ui.save()
    # UserKey
    uk = UserKey( id_user = ui )
    uk.private_key = key_data
    uk.last_date   = datetime.now() + timedelta(days=30)
    uk.hash_key    = key_hash
    uk.save()
    return Response( data={ 'message' : 'OK', 'id' : uk.pk }, status=status.HTTP_200_OK )


@login_required
@api_view( ['GET'] )
def api_KeyList( req ) -> Response:
    pass

@login_required
@api_view( ['GET', 'DELETE'] )
def api_Key( req : HttpRequest, key_id : int) -> Response:
    pass
