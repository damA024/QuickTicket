#!/usr/bin/env python3
"""Verification HTTP et livraison d'un billet. Cree une commande de test locale."""
import json,os,time,urllib.request,urllib.error
base='http://127.0.0.1:'+os.getenv('WEB_PORT','8080')
mail='http://127.0.0.1:'+os.getenv('MAIL_PORT','8025')
def req(url,data=None):
 request=urllib.request.Request(url,data=None if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json'})
 try:
  with urllib.request.urlopen(request,timeout=10) as r:return r.status,r.read().decode()
 except urllib.error.HTTPError as e:return e.code,e.read().decode()
code,raw=req(base+'/api/concerts');assert code==200
concerts=json.loads(raw);assert len(concerts)==6
code,raw=req(base+'/api/about');assert code==200
about=json.loads(raw);assert about['deployed_by']=='Adam OUACHRA'
code,_=req(base+'/api/orders',{});assert code==400
code,_=req(base+'/api/orders',{'concert_id':99999,'quantity':1,'customer_name':'Test','customer_email':'test@quickticket.test'});assert code==404
code,_=req(base+'/api/orders',{'concert_id':6,'quantity':10,'customer_name':'Test','customer_email':'test@quickticket.test'});assert code==409
for path in ['/concerts/1/reserve','/internal/orders/1/issued']:
 code,_=req(base+path,{'quantity':1,'ticket_code':'INTRUSION'});assert code==405
code,raw=req(base+'/api/orders',{'concert_id':1,'quantity':1,'customer_name':'Adam OUACHRA - verification propre','customer_email':'validation@quickticket.test'})
assert code==202,(code,raw)
created=json.loads(raw);assert created['status']=='pending'
for _ in range(40):
 _,raw=req(base+'/api/orders');order=next(x for x in json.loads(raw) if x['id']==created['id'])
 if order['status']=='issued':break
 time.sleep(1)
else:raise AssertionError('Billet non emis apres 40 secondes')
_,raw=req(mail+'/api/v1/messages');messages=json.loads(raw)['messages']
found=False
for m in messages:
 if order['ticket_code'] in m['Subject']:
  _,raw=req(mail+'/api/v1/message/'+m['ID']);text=json.loads(raw)['Text']
  assert 'Adam OUACHRA' in text and 'worker ' in text
  found=True
assert found,'Mail correspondant introuvable'
print('OK : 6 concerts, identite, commande 202 puis issued, mail correspondant.')
print('OK : donnees invalides 400, concert absent 404, stock insuffisant 409, routes internes 405.')
print('Billet :',order['ticket_code'],'; commande :',order['id'])
