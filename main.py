from storage import sql 
s = sql()
exreq = True
while exreq:
    print(f'1.Создать лог | 2. Удалить лог | 3. Просмотр логов | 4. Сохранить в json | 5. Выход\n')
    try:
        answ = int(input('Введите вариант цифровым значением: '))
    except ValueError:
        print('Нажми циферку и энтер')
    if answ == 1:
        s.create_log()
    if answ == 2:
        try:
            del_log_id = int(input('Введите id удаляемого объедка: '))
        except ValueError:
            print('ЦИФРОЙ')
        s.del_log(del_log_id)
        
    if answ == 3:
        s.see_log()
    if answ == 4:
        s.savejson()
    if answ == 5:
        exreq = False