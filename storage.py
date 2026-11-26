import sqlite3
from inf_collect import inf_gath 
from datetime import datetime
import json

c = inf_gath()

class sql():
    def __init__(self):
        self.conn = sqlite3.connect('monitor.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
        CREATE TABLE if NOT EXISTS monitor (
        id INTEGER PRIMARY KEY,
        'Тек. время' TEXT,
        'Имя пк' TEXT,
        'Время работе' TEXT,
        'Общ. RAM' TEXT,
        'Исп. RAM' TEXT,
        'Дост. RAM' TEXT,
        'Общ. SWAP' TEXT,
        'Исп. SWAP' TEXT,
        'Своб. SWAP' TEXT,
        'Размер диска' TEXT,
        'Исп. диска' TEXT,
        'Дост. диска' TEXT,
        'Дост. диска %' TEXT,
        'Ядра' TEXT,
        'Потоки' TEXT,
        'Проц.' TEXT
        )''')   
        self.conn.commit()
        self.jsondata = []
    
    def create_log(self):
        self.datetime = datetime.now()
        c.collect_all()
        self.cursor.execute('''
        INSERT INTO monitor('Тек. время', 'Имя пк', 'Время работе', 'Общ. RAM', 'Исп. RAM', 'Дост. RAM', 'Общ. SWAP', 'Исп. SWAP', 'Своб. SWAP', 'Размер диска', 'Исп. диска', 'Дост. диска', 'Дост. диска %', 'Ядра', 'Потоки', 'Проц.')
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''',(self.datetime, c.hostname, c.uptime, c.total_mem, c.used_mem, c.av_mem, c.total_swap, c.used_swap, c.free_swap, c.sizedisk, c.usedisk, c.avdisk, c.percusdisk, c.cores, c.threads, c.model_name))
        self.conn.commit()
    
    def del_log(self, dels):
        self.cursor.execute('''
        DELETE
        From monitor
        Where id = ?
        ''', (dels,))
    
    def see_log(self):
        self.cursor.execute('SELECT * From monitor')
        result = self.cursor.fetchall()
        columns = self.cursor.description
        self.jsondata.clear()
        for res in result: # копаемся в результате
            for values, col in zip(res, columns): # values это копка на каждый результат, кол это копание в именах колон
                self.base = (f'{col[0]}:{values}') # в итоге мы говорим выведу нам имена колон и поставь их рядом с выкопанными значениями колон
                self.jsondata.append(self.base)
                print(self.base)
    
    def savejson(self):
        with open ('monitor.json', 'w', encoding='utf-8') as monitorj:
            json.dump(self.jsondata, monitorj, indent=1, ensure_ascii=False)
