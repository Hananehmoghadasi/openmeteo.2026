from peewee import *

db = SqliteDatabase('weather.db')


class Weather(Model):
    city = CharField()
    time = DateTimeField()
    temp = FloatField()
    humidity = FloatField()
    pressure = FloatField()
    icon = CharField(max_length= 5 )    
    
    
    class Meta:
        database = db
        
db.create_tables([Weather])