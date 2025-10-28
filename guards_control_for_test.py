import pyodbc
import re
from datetime import datetime, timedelta, date, time
import locale


locale.setlocale(locale.LC_ALL, '')


def get_month_name(month):
    MONTH_DICT = {'январь': 'январь',
                  'января': 'январь',
                  'февраль': 'февраль',
                  'февраля': 'февраль',
                  'март': 'март',
                  'марта': 'март',
                  'апрель': 'апрель',
                  'апреля': 'апрель',
                  'май': 'май',
                  'мая': 'май',
                  'июнь': 'июнь',
                  'июня': 'июнь',
                  'июль': 'июль',
                  'июля': 'июль',
                  'август': 'август',
                  'августа': 'август',
                  'сентябрь': 'сентябрь',
                  'сентября': 'сентябрь',
                  'октябрь': 'октябрь',
                  'октября': 'октябрь',
                  'ноябрь': 'ноябрь',
                  'ноября': 'ноябрь',
                  'декабрь': 'декабрь',
                  'декабря': 'декабрь'
                  }
    monthes = [i for i in MONTH_DICT if i.startswith(month.lower())]
    if monthes:
        month_name = MONTH_DICT[monthes[0]]
    else:
        month_name = ''
    return month_name

def get_date(dat: str)->datetime:
    """
    returns the date in the format datetime
    :param dat: text presumably containing the date in russian format or empty string
    :return: date in the format datetime or date today if dat is empty string
    """
    if dat == '':
        return date.today()
    elif re.fullmatch(r'\d{6,8}', dat):
        # print(dat, 'digits')
        day = int(dat[:2])
        month = int(dat[2:4])
        year = int(dat[4:])
        year = 2000 + year if year < 100 else year
    elif re.fullmatch(r'\d{1,2}\W+[А-Яа-я]{1,8}\W+\d{2,4}', dat):
        # print(dat, 'date in text')
        dat = re.sub(r'\W+', ' ', dat)
        day, month, year = dat.split()
        day = int(day)
        month = datetime.strptime(get_month_name(month), r'%B').month
        year = 2000 + int(year) if int(year) < 100 else int(year)
    elif re.fullmatch(r'\d{1,2}\W+[А-Яа-я]{1,8}', dat):
        # print(dat, 'date in text without year')
        dat = re.sub(r'\W+', ' ', dat)
        day, month = dat.split()
        day = int(day)
        month = datetime.strptime(get_month_name(month), r'%B').month
        year = datetime.now().year
    elif re.fullmatch(r'\d{1,2}\W+\d{1,2}', dat):
        # print(dat, 'digits with sep without year')
        dat = re.sub(r'\W+', ' ', dat)
        day, month = map(int, dat.split())
        year = datetime.now().year
    elif re.fullmatch(r'\d{1,2}\W+\d{1,2}\W+\d{2,4}', dat):
        # print(dat, 'digits with sep')
        dat = re.sub(r'\W+', ' ', dat)
        day, month, year = map(int, dat.split())
        year = 2000 + year if year < 100 else year
    elif re.fullmatch(r'\d{1,2}[А-Яа-я]{1,8}', dat):
        # print(dat, 'date in text without sep and year')
        day = int(''.join(i for i in dat if i.isdigit()))
        month = ''.join([i for i in dat if i.isalpha()])
        month = datetime.strptime(get_month_name(month), r'%B').month
        year = datetime.now().year
    elif re.fullmatch(r'\d{1,2}[А-Яа-я]{1,8}\d{2,4}', dat):
        # print(dat, 'date in text without sep')
        month = ''.join([i for i in dat if i.isalpha()])
        month = datetime.strptime(get_month_name(month), r'%B').month
        dat = re.sub('[А-Яа-я]+', ' ', dat)
        day, year = map(int, dat.split())
        year = 2000 + year if year < 100 else year
    else:
        # print(dat, 'no matches found'.upper())
        return
    try:
        return datetime(year, month, day)
    except:
        return


def choose_object() -> tuple:
    """
    returns data for connecting to the database and executing sql queries
    :return:
    """
    print()
    print("1) Ярославль")
    print("2) Санкт-Петербург")
    print("3) Новосибирск")
    print("4) Кострома")
    print("5) Калининград")
    print("6) Екатеринбург")
    print()

    choice = True
    server = ''
    database = ''
    while choice:
        object = input("Выберите город: ")
        if object == '1':
            obj_name = 'Ярославль'
            server = r'SCUD-U36\SQLSERVER2017'
            database = 'orion'
            pswd = '123456Bolid'
            print("1) У36")
            print("2) МП33")
            print("3) Н20")
            office = int(input("Выберите офис: "))
            match office:
                case 1:
                    obj_name += "_У36"
                    lst_of_ap = (161, 191, 150, 192, 193, 194, 195, 196)
                    check_list = (
                    147, 155, 156, 157, 172, 173, 171, 175, 176, 64, 65, 68, 67, 69, 93, 94, 91, 89, 76, 99, 100, 102,
                    105, 143, 126, 127, 137, 130)
                    intervals = ('19:00', '21:00', '23:00', '01:00', '03:00', '05:00', '07:00')
                    choice = False
                case 2:
                    obj_name += "_МП33"
                    lst_of_ap = (1, 2, 9, 12, 10, 11, 13, 14, 15, 16, 17, 18, 26, 32)
                    check_list = (2, 9, 11, 13, 15, 16, 26)
                    intervals = ('22:30', '04:00')
                    choice = False
                case 3:
                    obj_name += "_Н20"
                    lst_of_ap = (307, 322, 323, 324, 423, 419, 420)
                    choice = False
                case _:
                    print('Неверный выбор!')
        elif object == '2':
            obj_name = "Санкт-Петербург"
            lst_of_ap = (22, 41, 53, 54)
            server = r'SCUD-SPB\SQLSERVER2012'
            pswd = 'd3H&Xp4-s'
            database = 'OrionTensor2'
            choice = False
        elif object == '3':
            obj_name = "Новосибирск"
            server = r'NSK-SCUD1\SQLSERVER2012'
            pswd = 'd3H&Xp4-n'
            database = 'OrionNSK'
            print()
            print("1) Кавалерийская")
            print("2) Академгородок")
            office = int(input())
            match office:
                case 1:
                    obj_name += "_Кавалерийская"
                    lst_of_ap = (39, 41, 42)
                    choice = False
                case 2:
                    obj_name += "_Академгородок"
                    lst_of_ap = (68, 69, 70, 73)
                    choice = False
                case _:
                    print('Неверный выбор!')
        elif object == '4':
            obj_name = "Кострома"
            lst_of_ap = (29, 30, 31, 32, 33, 34, 35, 91, 92, 93)
            server = r'SCUD-KOSTROMA\SQLSERVER2012'
            pswd = 'd3H&Xp4-q'
            database = 'Orion120'
            choice = False
        elif object == '5':
            obj_name = "Калининград"
            lst_of_ap = (1, 2, 3, 8, 10)
            server = r'klgd-scud1\SQLSERVER2012'
            pswd = 'd3H&Xp4-k'
            database = 'klnorion'
            choice = False
        elif object == '6':
            obj_name = "Екатеринбург"
            lst_of_ap = (1, 2, 3, 4, 5)
            server = r'SCUD-EKB\SQLSERVER2012'
            pswd = 'd3H&Xp4-e'
            database = 'ekb_scud'
            choice = False
        else:
            print("Неверный выбор!")
    return server, database, pswd, lst_of_ap, check_list, obj_name, intervals


def get_guards_id(server, database, pswd):
    """
    return id of employees with GroupID = group_id
    :return: list of ids of guards
    """
    with pyodbc.connect(fr"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server}; DATABASE={database}; UID=sa; PWD={pswd}") as db:
        cursor = db.cursor()
        list_of_ap, obj_name, group_id = choose_object()
        query = f"""SELECT ID
                    FROM pMark
                    WHERE GroupID = {group_id}"""
        cursor.execute(query)
        guards_ids = [i[0] for i in cursor.fetchall()]
        return guards_ids


# def get_group_name(group_id):
#     connect = fr"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server}; DATABASE={db}; UID=sa; PWD={pswd}"
#     with pyodbc.connect(connect) as db:
#         cursor = db.cursor()
#         query = f"""SELECT name FROM Groups """

# def get_current_guard_by_date(server, db, pswd, group_id, dt):
#     connect = fr"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server}; DATABASE={db}; UID=sa; PWD={pswd}"
#     with pyodbc.connect(connect) as db:
#         cursor = db.cursor()
#         date0 = dt.strftime('%Y-%m-%dT08:00:00')
#         date1 = dt.strftime('%Y-%m-%dT23:59:59')
#         query = f"""SELECT TOP 1 pList.ID, (CONCAT(pList.Name, ' ', FirstName, ' ' , MidName)) AS FullName
#                     FROM pLogData JOIN pList ON HozOrgan = pList.ID
#                     WHERE HozOrgan IN (SELECT Owner
#                                         FROM pMark
#                                         WHERE GroupID = {group_id})
#                     AND TimeVal BETWEEN '{date0}' AND '{date1}'
#                     GROUP BY pList.ID, (CONCAT(pList.Name, ' ', FirstName, ' ' , MidName))
#                     ORDER BY COUNT(*) DESC"""
#         print(query)
#         cursor.execute(query)
#         result = cursor.fetchall()
#         if result:
#             id, name = result[0]
#             return id, name
#         else:
#             return None


def get_current_guard_by_date(server:str, db:str, pswd:str, dt:datetime, list_of_aps:tuple) -> list:
    """
    returns list of guards using access points from list_of_apss during interval dt + 21 hour
    :param server: sever_name for connecting
    :param db: db name for connecting
    :param pswd: password for connecting to db
    :param dt: date
    :param list_of_aps: list of access points of the current office
    :return: list of tuples with id and name of guards
    """
    connection = fr"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server}; DATABASE={db}; UID=sa; PWD={pswd}"
    with pyodbc.connect(connection) as db:
        cursor = db.cursor()
        date0 = dt.strftime('%Y-%m-%dT09:00:00')
        date1 = dt + timedelta(days=1)
        date1 = date1.strftime('%Y-%m-%dT06:00:00')
        query = f"""SELECT pList.ID, (CONCAT(pList.Name, ' ', FirstName, ' ' , MidName)) AS FullName
                    FROM pLogData JOIN pList ON HozOrgan = pList.ID
                    WHERE HozOrgan IN (SELECT Owner
                                        FROM pMark
                                        WHERE GroupID IN (SELECT id FROM Groups
										                  WHERE Name LIKE '%Охрана%')
										AND Gtype = 4)
					AND DoorIndex IN {list_of_aps}
                    AND TimeVal BETWEEN '{date0}' AND '{date1}'
                    GROUP BY pList.ID, (CONCAT(pList.Name, ' ', FirstName, ' ' , MidName)) 
                    ORDER BY COUNT(*) DESC"""
        cursor.execute(query)
        result = cursor.fetchall()
        return result if result else None


def get_routes(id, server, db, pswd, dt, check_list):
    connection = fr"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server}; DATABASE={db}; UID=sa; PWD={pswd}"
    with pyodbc.connect(connection) as db:
        cursor = db.cursor()
        date0 = dt.strftime('%Y-%m-%dT%H:%M:%S')
        date1 = dt + timedelta(hours=1)
        date1 = date1.strftime('%Y-%m-%dT%H:%M:%S')
        query = f"""
                    SELECT DISTINCT(DoorIndex)
                    FROM pLogData JOIN pList ON HozOrgan = pList.ID
                    WHERE HozOrgan = {id}
				    AND TimeVal BETWEEN '{date0}' AND '{date1}'
                    AND Event = 28
                    AND DoorIndex IN {check_list}
                """
        cursor.execute(query)
        result = [i[0] for i in cursor.fetchall()]
        return result

def check_route(list_of_aps, check_list):
    result = [i for i in check_list if i not in list_of_aps]
    if len(result) == 0:
        return 'Обход совершён'
    if len(result) == len(check_list):
        return 'Не пройдена ни одна точка'
    else:
        return (f'Обход совершён частично\n'
                f'Пройдено {len(list_of_aps)} точек из {len(check_list)}\n'
                f'Пройдены точки - {list_of_aps}\n'
                f'Не пройдены точки = {result}')


# def main_old():
#     server, db, pswd, lst_of_ap, check_list, obj_name, intervals = choose_object()
#     dt = get_date(input("Введите дату: "))
#     try:
#         for i in intervals:
#             h, m = map(int, i.split(':'))
#             if 9 < h < 24:
#                 dt1 = datetime.combine(date=dt, time=time(hour=h, minute=m))
#             else:
#                 dt1 += timedelta(days=1)
#                 dt1 = datetime.combine(date=dt1, time=time(hour=h, minute=m))
#             id, name = get_current_guard_by_date(server, db, pswd, dt, lst_of_ap)
#             routes = get_routes(id, server, db, pswd, dt1)
#             print(dt1.strftime('%d.%m.%Y %H:%M:%S'), name, check_route(routes, check_list))
#     except Exception as err:
#         print(err)
#         print(dt.strftime('%d.%m.%Y'), 'В это время пропуск охраны в этом офисе не использовался')


def main():
    server, db, pswd, lst_of_ap, check_list, obj_name, intervals = choose_object()
    resume = 'lдLД'
    while resume in 'lдLД':
        dt = get_date(input("Введите дату: "))
        guards = get_current_guard_by_date(server, db, pswd, dt, lst_of_ap)
        try:
            for guard in guards:
                id, name = guard
                print('\n', name, '\n')
                for i in intervals:
                    h, m = map(int, i.split(':'))
                    if 9 < h < 24:
                        dt1 = datetime.combine(date=dt, time=time(hour=h, minute=m))
                    else:
                        dt1 = dt + timedelta(days=1)
                        dt1 = datetime.combine(date=dt1, time=time(hour=h, minute=m))
                    routes = get_routes(id, server, db, pswd, dt1, check_list)
                    print(dt1.strftime('%d.%m.%Y %H:%M:%S'), check_route(routes, check_list))
        except Exception as err:
            print(dt.strftime('%d.%m.%Y'), 'В это время пропуск охраны в этом офисе не использовался')
        resume = input('Продолжить(д/н): ')


main()
