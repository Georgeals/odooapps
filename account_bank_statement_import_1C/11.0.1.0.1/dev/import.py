# -*- coding: utf-8 -*-
"""
Created on Tue Feb 12 01:59:03 2019

@author: George
"""
#todo поиск партнера не срабатывает.

f = open('../account_bank_statement_import_1с/test_file/kl_to_1c.txt', 'r')
file_data = f.read()



data=file_data
data=data.split('КонецРасчСчет')
data[0]=data[0].split('\n')
dicvp=dict()
for l in range(len(data[0])):
    try: 
        t=data[0][l].split('=')
        dicvp[t[0]] = t[1]
    except:
        pass
data[0]=dicvp
data[1]=data[1].split('КонецДокумента')
for i in range(len(data[1])):    
    data[1][i]=data[1][i].split('\n')
    dictran=dict()
    for j in range(len(data[1][i])):    
        try: 
            t=data[1][i][j].split('=')
            dictran[t[0]] = t[1]
        except:
            pass
    data[1][i]=dictran