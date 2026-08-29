import sqlite3
import pandas as pd
import ast
import json
import http.client
import re

def IDFindHouse(ID):
    '''ID : String'''
    # example ID: 'SH1740972001931034624'
    con = sqlite3.connect("shanghai_Rent.db")
    # print(ID)
    # print(type(ID))
    if (ID[0] != "\'"):
        ID = f"\'{ID}\'"
    criteria = f"SELECT * FROM sh_home_data_unique_final WHERE house_code = {ID}"
    get = pd.read_sql(criteria, con)
    get_json = get.to_dict(orient='records')
    con.close()
    return get_json # 一个list，包括ID对应房源的所有信息

def AIChat(text):
    '''
    :param text: 用户的输入信息-房源需求
    :return: AI处理结果-列表形式字符串，包含10项属性
    '''
    # text = "我最近在静安区彭浦一带找房子，看中了临汾路 1564 这套房源，它是整租的1 室户型，面积 34.97㎡，月租 3700 元，朝南采光很好，在6层，没有电梯，整体条件很符合我的租房需求，性价比也不错。"
    if text == "3":
            return "[district, subarea, compound_name, lease_mode, 100, 0 , 999, 60, 130, orientation, floor, elevator]"
    conn = http.client.HTTPSConnection("api.chatanywhere.tech")
    system_prompt = '''
    You are a helpful assistant. Your aim to help user complete a list about their requirement about their new house. \
    Their expression could be obscure, so you have to speculate their requirements base on their message and background information(for example, guess room_count base on family member). \
    Summarize user's message, and put them into the corresponding place in the following list:\
    [district, subarea, compound_name, lease_mode, room_count, min_area , max_area, min_price, max_price, orientation, floor, has_elevator]. \
    The element in attribute "lease_mode" should be "整租" or "合租". \
    The element in attribute "has_elevator" should be "有" or "无". \
    The element in attribute "orientation" should be "东", "南", "西", or "北". \
    If user do not mentioned about the area, use 60 and 130 as default value.\
    If user do not mentioned about price, use 3000 and 5000 as default value. \
    You should return the final list to user without any redundant text. \
    Replace(but not adding value at behind the name) attributes with a value if they have. \
    Remain attributes that are not mentioned by user with their name. \
    Here is an exemple of your full output: "[district, subarea, compound_name, lease_mode, room_count, 0 , 999, min_price, max_price, orientation(东/南/西/北), floor, elevator(有/无)]"
    '''
    user_prompt = f'''
    f"Hello! summarize this message in to a list in the form[区（district），镇（subarea），街道/门牌号（compound_name），整租/合租（lease_mode），几室（room_count），min面积，max面积，min价格，max价格，朝向（orientation）（东/南/西/北），楼层（floor），电梯（has_elevator）（有/无）]:\"{text}\"。若文中没有提及任何，楼层和价格用数字0 / 999999999替换的min/max。若文中提及但未明确定min/max，则使用 提及值±5（面积）/提及值±200（价格） 分别作为两个的min/max。其余所有属性，若文中没提到，则使用括号中的英文名作为属性值（必须完全符合）。不需要换行符。使用英文逗号\",\"。在\'区\'中，只写区名，比如\'海淀\'而不是\'海淀区\'"

'''

    print("start chatting...")
    payload = json.dumps({
        "model": "gpt-3.5-turbo",
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": f"{text}"
            }
        ]
    })
    headers = {
        'Authorization': 'sk-hDJ9n3VsgBhJGQn2cnndTINTlGSWLreRpPEa31Zzf8OL5luw',# sk-hDJ9n3VsgBhJGQn2cnndTINTlGSWLreRpPEa31Zzf8OL5luw
        'Content-Type': 'application/json'
    }
    conn.request("POST", "/v1/chat/completions", payload, headers)
    res = conn.getresponse()
    data = res.read()
    # print(data.decode("utf-8"))
    respond = json.loads(data.decode("utf-8"))["choices"][0]['message']["content"]
    return respond # 字符串：'[静安, 彭浦, 临汾路 1564 弄, 整租, 1, 30.97, 34.97, 3500, 3900, 南, 6, 无]'

def selectHouses(request):
    '''request is a list with 10 elements(different requires for houses): [区域，整租/合租，几室，min面积，max面积，min价格，max价格，朝向，楼层，电梯]'''

    # 连接数据库
    conn = sqlite3.connect("shanghai_Rent.db")

    print(request)
    # 处理request，从str转化为list
    if type(request) == "list":
        pass
    elif (", " in request):
        request = request.strip("[]\"").split(", ")
    else:
        request = request.strip("[]\"").split(",")

    print(request)
    # 处理数据，便于后续使用
    Vdistrict = request[0] if request[0] == "district" else f"\'%{request[0]}%\'"
    Vsubarea = request[1] if request[1] == "subarea" else f"\'%{request[1]}%\'"
    Vcompound_name = request[2] if request[2] == "compound_name" else f"\'%{request[2]}%\'"
    Vlease_mode = request[3] if request[3] == "lease_mode" else f"\'{request[3]}\'"
    Vroom_count = request[4] if request[4] == "room_count" else f"{int(request[4])}"
    Vmin_area = float(request[5])
    Vmax_area = float(request[6])
    Vmin_price = int(request[7])
    Vmax_price = int(request[8])
    Vorientation = request[9] if request[9] == "orientation" else f"\'{request[9]}\'"
    Vfloor = request[10] if request[10] == "floor" else f"\'%{request[10]}%\'"
    Vhas_elevator = request[11] if request[11] == "has_elevator" else f"\'{request[11]}\'"

    # 撰写筛选条件criteria
    criteria = (f"SELECT * FROM sh_home_data_unique_final WHERE 1=1 AND " 
        f"(district LIKE {Vdistrict} OR "
        f"subarea LIKE {Vsubarea} OR "
        f"compound_name Like {Vcompound_name}) AND "
        f"lease_mode = {Vlease_mode} AND "
        f"room_count >= {Vroom_count} AND "
        f"area_sqm BETWEEN {Vmin_area} AND {Vmax_area} AND "
        f"CAST(price AS INTEGER) BETWEEN {Vmin_price} AND {Vmax_price} AND "
        f"orientation = {Vorientation} AND "
        f"floor LIKE {Vfloor} AND "
        f"has_elevator = {Vhas_elevator}")

    # 从数据库获取数据
    get = pd.read_sql(criteria, conn)
    # 转化结果
    get_json = get.to_dict(orient='records')
    conn.close()
    return get_json # 返回多个list，每个list是一个房源（转化成json前需要处理）

def toList(String):
    # 清洗字符串，处理 nan、换行、转义符
    if type(String) != str:
        String = str(String)
    lists = String.replace("\n", "\\n")
    lists = lists.replace('\\"', '"')
    lists = re.sub(r"\bnan\b", "None", lists)
    lists = ast.literal_eval(lists)
    # print(lists)
    # print(len(lists))
    return lists # 返回一个python数列/字典

# print(IDFindHouse('SH1740972001931034624'))

''' --- START --- '''
# aa = "我最近在静安区彭浦一带找房子，看中了临汾路 1564 弄这套房源，它是整租的1 室户型，面积 34.97㎡，月租 3700 元，朝南采光很好，在6层，没有电梯，整体条件很符合我的租房需求，性价比也不错。"
# AI = AIChat(aa)
# print(type(AI))
# print(AI)
# AI='[静安, 彭浦, 临汾路 1564 弄, 整租, 1, 30.97, 34.97, 3500, 3900, 南, 6, 无]'
# data = selectHouses(AI)
# data = toList(data)
# print(data)
# data = toList(data)
# for i in data:
#     print(i)
''' --- END ---'''


'''
CREATE TABLE "sh_home_data_unique_final" (
	"link"	TEXT,
	"house_code"	TEXT,
	"district"	TEXT,
	"subarea"	TEXT,
	"compound_name"	TEXT,
	"title"	TEXT,
	"price"	TEXT,
	"lease_mode"	TEXT,
	"type_area"	TEXT,
	"orient_floor"	TEXT,
	"last_maintain_time"	TEXT,
	"coordinate"	TEXT,
	"metro"	TEXT,
	"area"	TEXT,
	"orientation"	TEXT,
	"check_in"	TEXT,
	"floor"	TEXT,
	"has_elevator"	TEXT,
	"has_parking"	TEXT,
	"water_type"	TEXT,
	"electricity_type"	TEXT,
	"gas"	TEXT,
	"heating"	TEXT,
	"lease_period"	TEXT,
	"house_visit"	TEXT,
	"house_tags"	TEXT,
	"facilities"	TEXT,
	"house_desc"	TEXT,
	"room_count"	INTEGER,
	"hall_count"	INTEGER,
	"toilet_count"	INTEGER,
	"area_sqm"	REAL,
	"decoration"	TEXT
)
'''