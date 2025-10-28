import re
import locale
from datetime import datetime, timedelta, time
import pyodbc



locale.setlocale(locale.LC_ALL, '')


def get_month_name(month: str) -> str:
    """
    returns the name of thr month by its first letters
    :param month:
    :return:
    """
    month_dict = {'январь': 'январь',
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
    months = [i for i in month_dict if i.startswith(month.lower())]
    if months:
        month_name = month_dict[months[0]]
    else:
        month_name = ''
    return month_name


def get_date(dat: str) -> datetime | None:
    """
    returns the date in the format datetime
    :param dat: text presumably containing the date in russian format or empty string
    :return: date in the format datetime or date today if dat is empty string
    """
    if dat == '':
        return datetime.now()
    if re.fullmatch(r'\d{6,8}', dat):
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
    except Exception as err:
        print(err)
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
    password = ''
    list_of_ap = ''
    check_list = []
    intervals = []
    while choice:
        obj = input("Выберите город: ")
        if obj == '1':
            server = r'SCUD-U36\SQLSERVER2017'
            database = 'orion'
            password = '123456Bolid'
            print("1) У36")
            print("2) МП33")
            print("3) Н20")
            office = int(input("Выберите офис: "))
            match office:
                case 1:
                    list_of_ap = (161, 191, 150, 192, 193, 194, 195, 196)
                    check_list = (147, 155, 156, 157, 172, 173, 171, 175, 176,
                                  64, 65, 68, 67, 69, 93, 94, 91, 89, 76,
                                  99, 100, 102, 105, 143, 126, 127, 137, 130)
                    list_of_ap = tuple(set(list_of_ap + check_list))
                    intervals = ('19:00', '21:00', '23:00', '01:00', '03:00', '05:00', '07:00')
                    choice = False
                case 2:
                    list_of_ap = (1, 2, 9, 12, 10, 11, 13, 14, 15, 16, 17, 18, 26, 32)
                    check_list = (2, 9, 11, 13, 15, 16, 26)
                    list_of_ap = tuple(set(list_of_ap + check_list))
                    intervals = ('22:30', '04:00')
                    choice = False
                case 3:
                    list_of_ap = (307, 322, 323, 324, 423, 419, 420)
                    check_list = (317, 318, 431, 429, 432, 438, 434, 287, 286, 280, 281, 282, 283,
                                  284, 292, 293, 294, 295, 298, 413, 414, 415, 397, 401, 402, 388,
                                  389, 390, 391, 401, 402, 393, 394, 395, 396, 268, 269, 262, 263,
                                  264, 265, 266, 274, 275, 276, 277, 365, 380, 364, 365, 366, 367,
                                  368, 371, 373, 375, 381, 250, 249, 243, 244, 245, 246, 247, 256,
                                  257, 258, 259, 341, 340, 344, 345, 348, 347, 349, 351, 356, 357,
                                  234, 233, 232, 231, 239, 240, 241, 242, 227, 228, 229, 230, 223,
                                  224, 220, 213, 214, 217, 211, 212, 215, 216)
                    list_of_ap = tuple(set(list_of_ap + check_list))
                    intervals = ('19:00', '21:00', '23:00', '01:00', '03:00', '05:00')
                    choice = False
                case _:
                    print('Неверный выбор!')
        elif obj == '2':
            list_of_ap = (22, 41, 53, 54)
            check_list = (23, 26, 28, 37, 36, 35, 34, 31, 1, 4, 5,
                          7, 8, 6, 14, 15, 16, 21, 18, 10, 9, 30)
            list_of_ap = tuple(set(list_of_ap + check_list))
            intervals = ('01:00', '04:00')
            server = r'SCUD-SPB\SQLSERVER2012'
            password = 'd3H&Xp4-s'
            database = 'OrionTensor2'
            choice = False
        elif obj == '3':
            server = r'NSK-SCUD1\SQLSERVER2012'
            password = 'd3H&Xp4-n'
            database = 'OrionNSK'
            list_of_ap = (39, 41, 42)
            check_list = (53, 72, 26, 28, 34, 30, 31, 14, 22, 18, 20, 2, 10, 8, 4, 5, 59)
            intervals = ('19:00', '00:00', '02:30')
            choice = False
        elif obj == '4':
            server = r'SCUD-KOSTROMA\SQLSERVER2012'
            password = 'd3H&Xp4-q'
            database = 'Orion120'
            print("1) Лесная 11")
            print("2) Лесная 11а")
            office = int(input("Выберите офис: "))
            match office:
                case 1:
                    list_of_ap = (29, 30, 31, 32, 33, 34, 35)
                    check_list = (72, 80, 81, 77, 44, 50, 49, 47, 6, 4, 3, 2,
                                  11, 12, 13, 16, 17, 18, 19, 20, 22, 23, 24, 26)
                    list_of_ap = tuple(set(list_of_ap + check_list))
                    intervals = ('22:30', '04:00')
                    choice = False
                case 2:
                    list_of_ap = (91, 92, 93)
                    check_list = (100, 101, 108, 110, 111, 114, 117, 118,
                                  119, 52, 123, 134, 132, 131, 130, 125, 126)
                    list_of_ap = tuple(set(list_of_ap + check_list))
                    intervals = ('19:00', '00:00', '02:30')
                    choice = False
        elif obj == '5':
            list_of_ap = (1, 2, 3, 8, 10)
            check_list = (4, 5, 6, 7, 12, 14, 16, 17, 19, 20, 24, 25, 28)
            list_of_ap = tuple(set(list_of_ap + check_list))
            intervals = ('08:00', '10:00', '12:00', '14:00', '16:00',
                         '18:00', '20:00', '21:00', '23:00', '00:00',
                         '02:00', '04:00', '06:00')
            server = r'klgd-scud1\SQLSERVER2012'
            password = 'd3H&Xp4-k'
            database = 'klnorion'
            choice = False
        elif obj == '6':
            server = r'SCUD-EKB\SQLSERVER2012'
            password = 'd3H&Xp4-e'
            database = 'ekb_scud'
            print("1) Здание")
            print("2) Цоколь")
            office = int(input("Выберите офис: "))
            match office:
                case 1:
                    list_of_ap = (1, 2, 3, 4, 5)
                    check_list = (10, 16, 27, 26, 25, 63, 30, 29, 38,
                                  36, 37, 40, 43, 42, 41, 49, 50, 56, 55)
                    list_of_ap = tuple(set(list_of_ap + check_list))
                    intervals = ('20:00', '00:00', '02:30', '05:00')
                    choice = False
                case 2:
                    list_of_ap = (1, 2, 3, 4, 5)
                    check_list = (74, 79, 83, 84, 80, 85, 82, 76, 77, 95, 75, 91, 92, 93, 94)
                    list_of_ap = tuple(set(list_of_ap + check_list))
                    intervals = ('19:00', '00:00', '02:30')
                    choice = False
        else:
            print("Неверный выбор!")
    return server, database, password, list_of_ap, check_list, intervals


def get_current_guard_by_date(server: str, database: str, password: str, dt: datetime, list_of_aps: tuple) -> list:
    """
    returns list of guards using access points from list_of_apss during interval dt + 21 hour
    :param server: sever_name for connecting
    :param database: db name for connecting
    :param password: password for connecting to db
    :param dt: date
    :param list_of_aps: list of access points of the current office
    :return: list of tuples with id and name of guards
    """
    connection = fr"""DRIVER={{ODBC Driver 17 for SQL Server}};
                        SERVER={server};
                        DATABASE={database};
                        UID=sa;
                        PWD={password}"""
    with pyodbc.connect(connection) as database:
        cursor = database.cursor()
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


def get_routes(guard_id: str, server: str, database: str, password: str, dt: datetime, check_list: tuple) -> list:
    """
    returns the route of movement of the guard at the specified
    time interval through certain access points
    :param guard_id: the id of the guard from the database
    :param server: server name for connecting
    :param database: database name for connecting
    :param password: password for connecting to database
    :param dt: datetime interval
    :param check_list: list of access points
    :return: list of access points
    """
    connection = fr"""DRIVER={{ODBC Driver 17 for SQL Server}};
                    SERVER={server};
                    DATABASE={database};
                    UID=sa;
                    PWD={password}"""
    with pyodbc.connect(connection) as database:
        cursor = database.cursor()
        date0 = dt.strftime('%Y-%m-%dT%H:%M:%S')
        date1 = dt + timedelta(hours=1)
        date1 = date1.strftime('%Y-%m-%dT%H:%M:%S')
        query = f"""
                    SELECT DISTINCT(DoorIndex)
                    FROM pLogData JOIN pList ON HozOrgan = pList.ID
                    WHERE HozOrgan = {guard_id}
				    AND TimeVal BETWEEN '{date0}' AND '{date1}'
                    AND Event IN (28, 32)
                    AND DoorIndex IN {check_list}
                """
        cursor.execute(query)
        result = [i[0] for i in cursor.fetchall()]
        return result


def check_route(list_of_aps, check_list):
    """
    compares the lists of access points and outputs the result of the tour
    :param list_of_aps:
    :param check_list:
    :return:
    """
    result = [i for i in check_list if i not in list_of_aps]
    if len(result) == 0:
        return 'Обход совершён'
    if len(result) == len(check_list):
        return 'Не пройдена ни одна точка'
    return (f'Обход совершён частично\n'
            f'Пройдено {len(list_of_aps)} точек из {len(check_list)}\n'
            f'Пройдены точки - {list_of_aps}\n'
            f'Не пройдены точки = {result}')


def main() -> None:
    """
    main function
    :return:
    """
    server, database, password, lst_of_ap, check_list, intervals = choose_object()
    resume = 'lдLД'
    while resume in 'lдLД' or resume == '':
        dt = get_date(input("Введите дату: "))
        guards = get_current_guard_by_date(server, database, password, dt, lst_of_ap)
        for guard in guards:
            guard_id, name = guard
            print('\n', name, '\n')
            for i in intervals:
                h, m = map(int, i.split(':'))
                if 9 < h < 24:
                    dt1 = datetime.combine(date=dt, time=time(hour=h, minute=m))
                else:
                    dt1 = dt + timedelta(days=1)
                    dt1 = datetime.combine(date=dt1, time=time(hour=h, minute=m))
                routes = get_routes(guard_id, server, database, password, dt1, check_list)
                print(dt1.strftime('%d.%m.%Y %H:%M:%S'), check_route(routes, check_list))
        resume = input('Продолжить(д/н): ')



try:
    main()
except Exception as err:
    print(err)