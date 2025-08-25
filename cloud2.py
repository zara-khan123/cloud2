from etherpad_lite import EtherpadLiteClient
from datetime import datetime

etherclient = EtherpadLiteClient(base_params={'api_key' : '0d29a63b7ec3be8bb39f05b6550ad8481f0aec137f56b49885cb6038d9d59674'})

new_pad = etherclient.createPad(padID='paddd', text='Hello Everyone how are you')
print('your new pad is' , new_pad)

create_author = etherclient.createAuthor(name='cloud')
print(create_author)

padcount = etherclient.padUsersCount(padID='paddd')
print(padcount)

timestamp = etherclient.getLastedEdited(padID='paddd')
print(timestamp)
lastedit = timestamp['lastEdited']

data_conversion = datetime.fromtimestamp(lastedit/1000.0)
print('date time: ', date_conversion)

delete_pad = etherclient.deletePad(padID='paddd')
print(delete_pad)