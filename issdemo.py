# vels' basic iss tracker thing
# june 13 2026
# python 3
# made extremely user readable, a chimpanzee could unserstand this
# use 'pip install geopy' in your terminal if this throws you errors to do with that as this is how the latitiude and longitude are converted to a human-readable location

# import modules
from urllib.request import *
import json
import time
from geopy.geocoders import Nominatim

# define functions
def findcoord(lat, long):
    # init nominatim api
    geolocator = Nominatim(user_agent='findcoord')
    location = geolocator.reverse(lat+','+long)

    # find address and add to address variable
    address = location.raw['address']

    # get information from address
    city = address.get('city', '')
    state = address.get('state', '')
    country = address.get('country', '')
    code = address.get('country_code')
    zipcode = address.get('postcode')

    # print iss location
    print('The ISS is currently over', country)

# send request to api and get response
req = Request("http://api.open-notify.org/iss-now.json")
response = urlopen(req)

# read response from open-notify api
obj = json.loads(response.read())

# unix time value
unix_time = obj['timestamp']

# convert the unix time to utc struct_time object
utc_time_struct = time.gmtime(unix_time)

# format the utc time as a string
formatted_utc_time = time.strftime('%Y-%m-%d %H:%M:%S', utc_time_struct)

# print date and time to terminal in a user-friendly way, stating the utc time and the unix time
print('It is:')
print(formatted_utc_time, ' UTC ', unix_time, ' Unix time')

# print latitude and longitude to terminal
print(obj['iss_position']['latitude'], obj['iss_position']['longitude'])

# define lat and long variables
lati = obj['iss_position']['latitude']
longi = obj['iss_position']['longitude']

# convert latitude and longitude to a country and print this to the terminal, using my function from earlier in the script
findcoord(lati, longi)


