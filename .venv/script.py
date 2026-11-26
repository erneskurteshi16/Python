from emoji import emojize,LANGUAGES
import pandas

print(emojize('Python is :thumbs_up: , :snake: , :red_heart: , :laughing:',variant="emoji_type"))
print(emojize(':pulgar_hacia_arriba:',language='es'))



df=pandas.DataFrame({'name':['Ernes','Edlira','Rini','Olti'],'age':[17,15,16,18],'gender':['M','F','M',pandas.NA]})

print(df['name'][2])