import sqlite3
import pandas as pd
import json
import ast
import re

def func1():
    # 1. 连接.db文件（替换为你的文件路径）
    conn = sqlite3.connect("shanghai_Rent.db")

    # 2. 获取所有表名
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sh_home_data_unique_final;")
    data = cursor.fetchall() # data 包含表中的所有数据
    tables = [t[0] for t in data]

    # 3. 读取每个表的数据到DataFrame（字典存储，表名=key，数据=value）
    line = 0
    table_data = {}
    for table in tables:
        table_data[table] = pd.read_sql(f"SELECT * FROM sh_home_data_unique_final WHERE 'SH1740972001931034624'", conn)
        # print("*"*(line%5))
        line += 1
        if(line == 10):
            break

    # AI识别需求


    # 用户需求
    request = ['?'] * 10 # [区域，整租/合租，几室，min面积，max面积，min价格，max价格，朝向，楼层，电梯]

    crateria = f"SELECT * FROM sh_home_data_unique_final WHERE 1=1 AND district = \'{request[0]}\' AND lease_mode = \'{request[1]}\' AND room_count >= \'{request[2]}\' AND area_sqm BETWEEN %{request[3]}% AND \'%{request[4]}%\' AND price BETWEEN \'%{request[5]}%\' AND \'%{request[6]}%\' AND orientation = \'%{request[7]}%\' AND floor LIKE \'%{request[8]}%\' AND has_elevator = \'%{request[9]}%\'"
    get = pd.read_sql(f"SELECT * FROM sh_home_data_unique_final WHERE 1=1 AND district = \'{request[0]}\' AND lease_mode = \'{request[1]}\' AND room_count >= \'{request[2]}\' AND area_sqm BETWEEN \'%{request[3]}%\' AND \'%{request[4]}%\' AND price BETWEEN \'%{request[5]}%\' AND \'%{request[6]}%\' AND orientation = \'%{request[7]}%\' AND floor LIKE \'%{request[8]}%\' AND has_elevator = \'%{request[9]}%\'", conn)
    # print(crateria)
    # 4. 关闭连接
    conn.close()

def func3():
    data = json.loads()
    print(data)


def toList(str):
    # 清洗字符串，处理 nan、换行、转义符
    str = '''[{'link': 'http://sh.lianjia.com/zufang/SH1740972001931034624.html', 'house_code': 'SH1740972001931034624', 'district': '静安', 'subarea': '彭浦', 'compound_name': '临汾路1564弄', 'title': '整租·临汾路1564弄 1室0厅 南', 'price': '3700', 'lease_mode': '整租', 'type_area': '1室0厅1卫 34.97㎡', 'orient_floor': '南 低楼层/6层', 'last_maintain_time': '2023-02-26', 'coordinate': '121.443648,31.316712', 'metro': nan, 'area': '34.97㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '低楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,新上', 'facilities': '洗衣机,空调,电视,床', 'house_desc': nan, 'room_count': 1, 'hall_count': 0, 'toilet_count': 1, 'area_sqm': 34.97, 'decoration': ''}, {'link': 'http://sh.lianjia.com/zufang/SH1722464344249204736.html', 'house_code': 'SH1722464344249204736', 'district': '静安', 'subarea': '彭浦', 'compound_name': '阳景小区', 'title': '整租·阳景小区 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 31.16㎡ 精装修', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-26', 'coordinate': '121.46428,31.324672', 'metro': nan, 'area': '31.16㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '租用车位', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '3年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,精装', 'facilities': '洗衣机,冰箱,天然气', 'house_desc': nan, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 31.16, 'decoration': ' 精装修'}, {'link': 'http://sh.lianjia.com/zufang/SH1712688554091479040.html', 'house_code': 'SH1712688554091479040', 'district': '静安', 'subarea': '彭浦', 'compound_name': '闻喜路1223弄', 'title': '整租·闻喜路1223弄 1室0厅 南', 'price': '3600', 'lease_mode': '整租', 'type_area': '1室0厅1卫 34.25㎡ 精装修', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-27', 'coordinate': '121.448334,31.312907', 'metro': \"['1号线 ', ' 彭浦新村', '704m']\", 'area': '34.25㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '租用车位', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '3年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,近地铁,精装', 'facilities': '洗衣机,空调,电视,热水器,床', 'house_desc': nan, 'room_count': 1, 'hall_count': 0, 'toilet_count': 1, 'area_sqm': 34.25, 'decoration': ' 精装修'}, {'link': 'http://sh.lianjia.com/zufang/SH1709418207967707136.html', 'house_code': 'SH1709418207967707136', 'district': '静安', 'subarea': '不夜城', 'compound_name': '兴新小区', 'title': '整租·兴新小区 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 31.21㎡', 'orient_floor': '南 中楼层/6层', 'last_maintain_time': '2023-02-25', 'coordinate': '121.468887,31.259116', 'metro': \"['1号线,3号线,4号线 ', ' 上海火车站', '543m'],['8号线 ', ' 中兴路', '631m'],['1号线 ', ' 中山北路', '781m']\", 'area': '31.21㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '中楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,近地铁,随时看房', 'facilities': '洗衣机,空调,热水器,床', 'house_desc': nan, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 31.21, 'decoration': ''}, {'link': 'http://sh.lianjia.com/zufang/SH1737328704696090624.html', 'house_code': 'SH1737328704696090624', 'district': '静安', 'subarea': '彭浦', 'compound_name': '平顺小区', 'title': '整租·平顺小区 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 32.75㎡', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-27', 'coordinate': '121.460091,31.317097', 'metro': \"['1号线 ', ' 彭浦新村', '1022m']\", 'area': '32.75㎡', 'orientation': '南', 'check_in': '2023-03-01', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '1年以内', 'house_visit': '一般下班后可看', 'house_tags': '官方核验,近地铁', 'facilities': '洗衣机,空调,电视,热水器,床', 'house_desc': nan, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 32.75, 'decoration': ''}, {'link': 'http://sh.lianjia.com/zufang/SH1712067146692952064.html', 'house_code': 'SH1712067146692952064', 'district': '静安', 'subarea': '彭浦', 'compound_name': '银都一村', 'title': '整租·银都一村 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 34.24㎡ 精装修', 'orient_floor': '南 低楼层/6层', 'last_maintain_time': '2023-02-23', 'coordinate': '121.447218,31.323656', 'metro': nan, 'area': '34.24㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '低楼层/6层', 'has_elevator': '无', 'has_parking': '租用车位', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,精装,随时看房', 'facilities': '洗衣机,空调,电视,床,天然气', 'house_desc': nan, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 34.24, 'decoration': ' 精装修'}, {'link': 'http://sh.lianjia.com/zufang/SH1603414623556468736.html', 'house_code': 'SH1603414623556468736', 'district': '静安', 'subarea': '大宁', 'compound_name': '柳营路1025弄', 'title': '整租·柳营路1025弄 1室0厅 南', 'price': '3700', 'lease_mode': '整租', 'type_area': '1室0厅1卫 34.63㎡', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-26', 'coordinate': '121.4572586,31.26759173', 'metro': nan, 'area': '34.63㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '官方核验,随时看房', 'facilities': '洗衣机,空调,衣柜,电视,冰箱,热水器,床,天然气', 'house_desc': nan, 'room_count': 1, 'hall_count': 0, 'toilet_count': 1, 'area_sqm': 34.63, 'decoration': ''}, {'link': 'http://sh.lianjia.com/zufang/SH1736350885648269312.html', 'house_code': 'SH1736350885648269312', 'district': '静安', 'subarea': '大宁', 'compound_name': '延长中路451弄', 'title': '整租·延长中路451弄 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 31.23㎡', 'orient_floor': '南 中楼层/6层', 'last_maintain_time': '2023-02-27', 'coordinate': '121.458058,31.277689', 'metro': \"['1号线 ', ' 延长路', '440m']\", 'area': '31.23㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '中楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '集中供暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,业主自荐,近地铁', 'facilities': nan, 'house_desc': nan, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 31.23, 'decoration': ''}, {'link': 'http://sh.lianjia.com/zufang/SH1709451502780678144.html', 'house_code': 'SH1709451502780678144', 'district': '静安', 'subarea': '彭浦', 'compound_name': '银都一村', 'title': '整租·银都一村 1室0厅 南', 'price': '3500', 'lease_mode': '整租', 'type_area': '1室0厅1卫 32.64㎡ 精装修', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-23', 'coordinate': '121.447218,31.323656', 'metro': nan, 'area': '32.64㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '租用车位', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '1年以内', 'house_visit': '需提前预约', 'house_tags': '官方核验,精装', 'facilities': '洗衣机,空调,衣柜,冰箱,热水器,床', 'house_desc': '【房源亮点】\n处于小区内部，环境十分安静，次顶楼，采光良好，精装修.....\n\n【装修描述】\n橱柜采用蓝色格调，搭配白色瓷砖显得相宜得章，给人感官十分舒服；\n卧室采用红木色地板，墙体采用白色，现代风格和旧式风格的碰撞。\n\n【周边配套】\n小区内设有充电桩，充电无烦恼，三泉路上有饭馆、超市、奶茶店等，\n出门就是菜鸟驿站和东康集贸市场，不论是日常取快递，买菜都十分便捷；\n生活气息十足，生活便利。\n\n', 'room_count': 1, 'hall_count': 0, 'toilet_count': 1, 'area_sqm': 32.64, 'decoration': ' 精装修'}, {'link': 'http://sh.lianjia.com/zufang/SH1739130115327000576.html', 'house_code': 'SH1739130115327000576', 'district': '静安', 'subarea': '彭浦', 'compound_name': '彭新小区', 'title': '整租·彭新小区 1室1厅 南', 'price': '3600', 'lease_mode': '整租', 'type_area': '1室1厅1卫 34.36㎡', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-26', 'coordinate': '121.452328,31.316929', 'metro': \"['1号线 ', ' 彭浦新村', '273m']\", 'area': '34.36㎡', 'orientation': '南', 'check_in': '2023-02-28', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '1年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,业主自荐,新上,近地铁,随时看房', 'facilities': '洗衣机,空调,衣柜,冰箱,热水器,床,天然气', 'house_desc': nan, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 34.36, 'decoration': ''}, {'link': 'http://sh.lianjia.com/zufang/SH1644706795492474880.html', 'house_code': 'SH1644706795492474880', 'district': '静安', 'subarea': '彭浦', 'compound_name': '阳景小区', 'title': '整租·阳景小区 1室1厅 南', 'price': '3500', 'lease_mode': '整租', 'type_area': '1室1厅1卫 31.15㎡', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-27', 'coordinate': '121.46428,31.324672', 'metro': nan, 'area': '31.15㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '暂无数据', 'house_visit': '随时可看', 'house_tags': '贝壳省心租,随时看房', 'facilities': '洗衣机,空调,衣柜,冰箱,热水器,床', 'house_desc': nan, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 31.15, 'decoration': ''}, {'link': 'http://sh.lianjia.com/zufang/SH1607613614326284288.html', 'house_code': 'SH1607613614326284288', 'district': '静安', 'subarea': '闸北公园', 'compound_name': '柳营路319弄', 'title': '整租·柳营路319弄 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 33.90㎡', 'orient_floor': '南 低楼层/6层', 'last_maintain_time': '2023-03-01', 'coordinate': '121.4696658,31.27375379', 'metro': \"['1号线 ', ' 延长路', '836m'],['8号线 ', ' 西藏北路', '839m']\", 'area': ' 33.90', 'orientation': '南', 'check_in': '随时入住', 'floor': '低楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '无', 'heating': '暂无数据', 'lease_period': '暂无数据', 'house_visit': '随时可看', 'house_tags': '贝壳省心租,官方核验,新上,近地铁,随时看房', 'facilities': '空调,衣柜,电视,冰箱,热水器,床', 'house_desc': '【房源亮点】\n有钥匙随时方便看房，价格低！一口价房源，可长租2年，租期内免费维修、保洁！\n\n【交通出行】\n公共交通：地铁1号线延长路站775米，可以直达徐家汇和上海火车站、人民广场、漕宝路等地，也可以换乘多条轨交线，交通便利。公交937路、959路、66路、107路、767路 2、自驾出行：南北高架、中环高架和内环高架离小区都比较近，出行方便！\n\n【周边配套】\n小区北面出门洛川中路，往西走大宁国际广场（内有大润发）、久光百货，满足小区居民空闲时间购物的需求。从东门出去就是上海大学，步行1公里可到达1号线延长路站马戏城站，地铁前面就是第十人民医院。近南北高架，方便开车的居民出行！配套齐全，生活方便！\n\n【小区介绍】\n该小区以本地居民为主，居住人群稳定，治安好，近地铁，双轨交汇（1/8号线）是在上海这座城市的理想居住地！\n\n', 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 33.9, 'decoration': ''}, {'link': 'http://sh.lianjia.com/zufang/SH1741346999602511872.html', 'house_code': 'SH1741346999602511872', 'district': '静安', 'subarea': '闸北公园', 'compound_name': '柳营路319弄', 'title': '整租·柳营路319弄 1室1厅 南', 'price': '3600', 'lease_mode': '整租', 'type_area': '1室1厅1卫 34.13㎡ 精装修', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-28', 'coordinate': '121.4696658,31.27375379', 'metro': \"['1号线 ', ' 延长路', '836m'],['8号线 ', ' 西藏北路', '839m']\", 'area': ' 34.13', 'orientation': '南', 'check_in': '2023-03-15', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '无', 'heating': '暂无数据', 'lease_period': '1年以内', 'house_visit': '需提前预约', 'house_tags': '官方核验,新上,近地铁,精装', 'facilities': '洗衣机,空调,衣柜,冰箱,热水器,床,天然气', 'house_desc': nan, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 34.13, 'decoration': ' 精装修'}]'''

    lists = str.replace("\n", "\\n")
    lists = list.replace('\\"', '"')
    lists = re.sub(r"\bnan\b", "None", lists)
    lists = ast.literal_eval(lists)
    # 解析成 Python 列表
    print(lists)
    print(len(lists))
    return lists



# -------- 基础使用示例 --------
# 查看第一个表的前5行数据
# first_table = tables[0]
# outFile=open('Table.txt', 'w')
# L = [str(i)+"\n" for i in data]
# print(len(L))
# for i in L:
#     outFile.write(i)
# print(table_data[first_table].head())

def func2():

    conn = sqlite3.connect('shanghai_Rent.db')
    # conn = sqlite3.connect("shanghai_Rent.db")

    # 2. 获取所有表名
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sh_home_data_unique_final;")
    data = cursor.fetchall() # data 包含表中的所有数据
    tables = [t[0] for t in data]
    first_table = tables[0]
    outFile=open('Table.txt', 'w')
    L = [str(i)+"\n" for i in data]
    print(len(L))
    for i in L:
        outFile.write(i)

func2()


# 提取指定表（如"orders"）的数据单独分析
# df_orders = table_data["orders"]  # 替换为你的表名
'''CREATE TABLE "sh_home_data_unique_final" (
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


1. 道德崩塌以妥协为起点
2. 银⽩意象与「⼥祭司」—— 尹公馆作为道德真空的祭坛
3. 太太们「诋毁与依附」，选择无视对信念的背叛
4. 舞厅和尹公馆 —— 封闭的利益牢笼使人背弃道德
5. 清醒的妥协 —— 以回忆呈现信念异化的轨迹
6. ⻢⻋是无法逃避的道德实验场，揭示人性常态
7. 从义愤到逼迫再到冷漠，翻转时⾃我感觉良好
8. 来信与牡蛎——维系阶层幻觉的⼯具成刺破虚伪的利刃
9. 于勒因贫富从「福星」变「灾星」，亲情在利益前坍塌
10. 道德信念在看似合理的⼩步骤中被拆解




'''