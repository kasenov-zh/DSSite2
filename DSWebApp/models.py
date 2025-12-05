from django.db import models
from rest_framework.serializers import ModelSerializer

'''
СУБД - Система Управления Базой Данных
БД - Базой Данных / Базой Знаний
'''

class UserInfo( models.Model ):
    username = models.CharField( max_length=50, verbose_name='User name', unique=True, db_index=True )
    info     = models.TextField( verbose_name='User information', null=True, blank=True )
    def __str__(self):
        return f'{self.username}'
    class Meta:
        managed = True
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    pass # class UserInfo


class UserKey( models.Model ):
    private_key = models.CharField( max_length=1000, verbose_name='Secret key' )
    # last_date > create_date
    create_date = models.DateTimeField( verbose_name='Create Date', auto_now_add=True )
    last_date   = models.DateTimeField( verbose_name='Due Date' )
    hash_key    = models.CharField( max_length=200, verbose_name='Key HASH Sum')
    id_user     = models.ForeignKey( UserInfo, on_delete = models.CASCADE )
    def __str__( self ):
        return f'{self.id}: {self.hash_key}  {self.create_date} - {self.last_date}'
    class Meta:
        managed = True
        verbose_name = 'Key info'
        verbose_name_plural = 'List of Keys'
        pass
    pass # class UserKey
    
    

class SerUserInfo( ModelSerializer ):
    class Meta:
        model  = UserInfo
        fields = '__all__'
    pass # class SerUserInfo


class SerUserKey( ModelSerializer ):
    class Meta:
        model  = UserKey
        fields = [ 'id_user', 'hash_key', 'create_date', 'last_date' ]
    pass # class SerUserKey
