import sqlite3

conn = sqlite3.connect('demo.db')
conn.execute('create table if not exists pen (id integer primary key,name text,pig_count int)')
conn.execute('insert into pen (name,pig_count) values(?,?)',('A1',20))
conn.commit()
print(conn.execute('select * from pen').fetchall())