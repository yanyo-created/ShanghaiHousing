from flask import Flask, render_template, jsonify, request
from houseFindingFuncs import IDFindHouse, toList, selectHouses, AIChat
import json
app = Flask(__name__, template_folder='.', static_folder='.', static_url_path='')

@app.route("/")
def home():
    return render_template("html/home.html")

@app.route('/user/<name>')
def user(name):
    return render_template("html/greet.html", name=name)

# 搜索结果页面
@app.route('/content')
def content():
    return render_template("html/content.html")

@app.route('/house/<HouseID>')
def house(HouseID):
    return render_template("html/house_detail.html", HouseID=HouseID)

# 地图页面
@app.route('/map')
def map():
    # Information = IDFindHouse(ID)
    # global location
    # location = []
    # if Information != []:
    #     location = Information[0]['coordinate'].split(",")
    #     location = json.dumps(location)
    # return render_template("html/leaflet-3.html", location = location)
    return render_template("html/leaflet-3.html")

# 测试地址
@app.route('/test/')
def test():
    # location = IDFindHouse(ID)[0]['coordinate'].split(",")
    # print(location)
    # print(type(location))
    # location_json = json.dumps(location)
    data = ['http://sh.lianjia.com/zufang/SH1740972001931034624.html', 'SH1740972001931034624', '静安', '彭浦', '临汾路1564弄', '整租·临汾路1564弄 1室0厅 南', '3700', '整租', '1室0厅1卫 34.97㎡', '南 低楼层/6层', '2023-02-26', '121.443648,31.316712', None, '34.97㎡', '南', '随时入住', '低楼层/6层', '无', '暂无数据', '民水', '民电', '有', '自采暖', '2年以内', '需提前预约', '必看好房,官方核验,新上', '洗衣机,空调,电视,床', None, 1, 0, 1, 34.97, '']
    return render_template("test.html")

# 房源搜索
@app.route('/search', methods = ['POST'])
def search():

    # 从前端获取用户的需求 - 字符串
# ---------


    number = request.json
    sourceJson = []
    if number == '1':
        sourceJson = toList([{'link': 'http://sh.lianjia.com/zufang/SH1740972001931034624.html', 'house_code': 'SH1740972001931034624', 'district': '静安', 'subarea': '彭浦', 'compound_name': '临汾路1564弄', 'title': '整租·临汾路1564弄 1室0厅 南', 'price': '3700', 'lease_mode': '整租', 'type_area': '1室0厅1卫 34.97㎡', 'orient_floor': '南 低楼层/6层', 'last_maintain_time': '2023-02-26', 'coordinate': '121.443648,31.316712', 'metro': None, 'area': '34.97㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '低楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,新上', 'facilities': '洗衣机,空调,电视,床', 'house_desc': None, 'room_count': 1, 'hall_count': 0, 'toilet_count': 1, 'area_sqm': 34.97, 'decoration': ''},
                             {'link': 'http://sh.lianjia.com/zufang/SH1722464344249204736.html', 'house_code': 'SH1722464344249204736', 'district': '静安', 'subarea': '彭浦', 'compound_name': '阳景小区', 'title': '整租·阳景小区 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 31.16㎡ 精装修', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-26', 'coordinate': '121.46428,31.324672', 'metro': None, 'area': '31.16㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '租用车位', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '3年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,精装', 'facilities': '洗衣机,冰箱,天然气', 'house_desc': None, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 31.16, 'decoration': ' 精装修'},
                             {'link': 'http://sh.lianjia.com/zufang/SH1712688554091479040.html', 'house_code': 'SH1712688554091479040', 'district': '静安', 'subarea': '彭浦', 'compound_name': '闻喜路1223弄', 'title': '整租·闻喜路1223弄 1室0厅 南', 'price': '3600', 'lease_mode': '整租', 'type_area': '1室0厅1卫 34.25㎡ 精装修', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-27', 'coordinate': '121.448334,31.312907', 'metro': "['1号线 ', ' 彭浦新村', '704m']", 'area': '34.25㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '租用车位', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '3年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,近地铁,精装', 'facilities': '洗衣机,空调,电视,热水器,床', 'house_desc': None, 'room_count': 1, 'hall_count': 0, 'toilet_count': 1, 'area_sqm': 34.25, 'decoration': ' 精装修'},
                             {'link': 'http://sh.lianjia.com/zufang/SH1709418207967707136.html', 'house_code': 'SH1709418207967707136', 'district': '静安', 'subarea': '不夜城', 'compound_name': '兴新小区', 'title': '整租·兴新小区 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 31.21㎡', 'orient_floor': '南 中楼层/6层', 'last_maintain_time': '2023-02-25', 'coordinate': '121.468887,31.259116', 'metro': "['1号线,3号线,4号线 ', ' 上海火车站', '543m'],['8号线 ', ' 中兴路', '631m'],['1号线 ', ' 中山北路', '781m']", 'area': '31.21㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '中楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,近地铁,随时看房', 'facilities': '洗衣机,空调,热水器,床', 'house_desc': None, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 31.21, 'decoration': ''},
                             {'link': 'http://sh.lianjia.com/zufang/SH1737328704696090624.html', 'house_code': 'SH1737328704696090624', 'district': '静安', 'subarea': '彭浦', 'compound_name': '平顺小区', 'title': '整租·平顺小区 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 32.75㎡', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-27', 'coordinate': '121.460091,31.317097', 'metro': "['1号线 ', ' 彭浦新村', '1022m']", 'area': '32.75㎡', 'orientation': '南', 'check_in': '2023-03-01', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '1年以内', 'house_visit': '一般下班后可看', 'house_tags': '官方核验,近地铁', 'facilities': '洗衣机,空调,电视,热水器,床', 'house_desc': None, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 32.75, 'decoration': ''},
                             {'link': 'http://sh.lianjia.com/zufang/SH1712067146692952064.html', 'house_code': 'SH1712067146692952064', 'district': '静安', 'subarea': '彭浦', 'compound_name': '银都一村', 'title': '整租·银都一村 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 34.24㎡ 精装修', 'orient_floor': '南 低楼层/6层', 'last_maintain_time': '2023-02-23', 'coordinate': '121.447218,31.323656', 'metro': None, 'area': '34.24㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '低楼层/6层', 'has_elevator': '无', 'has_parking': '租用车位', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,精装,随时看房', 'facilities': '洗衣机,空调,电视,床,天然气', 'house_desc': None, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 34.24, 'decoration': ' 精装修'},
                             {'link': 'http://sh.lianjia.com/zufang/SH1603414623556468736.html', 'house_code': 'SH1603414623556468736', 'district': '静安', 'subarea': '大宁', 'compound_name': '柳营路1025弄', 'title': '整租·柳营路1025弄 1室0厅 南', 'price': '3700', 'lease_mode': '整租', 'type_area': '1室0厅1卫 34.63㎡', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-26', 'coordinate': '121.4572586,31.26759173', 'metro': None, 'area': '34.63㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '官方核验,随时看房', 'facilities': '洗衣机,空调,衣柜,电视,冰箱,热水器,床,天然气', 'house_desc': None, 'room_count': 1, 'hall_count': 0, 'toilet_count': 1, 'area_sqm': 34.63, 'decoration': ''},
                             {'link': 'http://sh.lianjia.com/zufang/SH1736350885648269312.html', 'house_code': 'SH1736350885648269312', 'district': '静安', 'subarea': '大宁', 'compound_name': '延长中路451弄', 'title': '整租·延长中路451弄 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 31.23㎡', 'orient_floor': '南 中楼层/6层', 'last_maintain_time': '2023-02-27', 'coordinate': '121.458058,31.277689', 'metro': "['1号线 ', ' 延长路', '440m']", 'area': '31.23㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '中楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '集中供暖', 'lease_period': '2年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,业主自荐,近地铁', 'facilities': None, 'house_desc': None, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 31.23, 'decoration': ''},
                             {'link': 'http://sh.lianjia.com/zufang/SH1709451502780678144.html', 'house_code': 'SH1709451502780678144', 'district': '静安', 'subarea': '彭浦', 'compound_name': '银都一村', 'title': '整租·银都一村 1室0厅 南', 'price': '3500', 'lease_mode': '整租', 'type_area': '1室0厅1卫 32.64㎡ 精装修', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-23', 'coordinate': '121.447218,31.323656', 'metro': None, 'area': '32.64㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '租用车位', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '1年以内', 'house_visit': '需提前预约', 'house_tags': '官方核验,精装', 'facilities': '洗衣机,空调,衣柜,冰箱,热水器,床', 'house_desc': '【房源亮点】\n处于小区内部，环境十分安静，次顶楼，采光良好，精装修.....\n\n【装修描述】\n橱柜采用蓝色格调，搭配白色瓷砖显得相宜得章，给人感官十分舒服；\n卧室采用红木色地板，墙体采用白色，现代风格和旧式风格的碰撞。\n\n【周边配套】\n小区内设有充电桩，充电无烦恼，三泉路上有饭馆、超市、奶茶店等，\n出门就是菜鸟驿站和东康集贸市场，不论是日常取快递，买菜都十分便捷；\n生活气息十足，生活便利。\n\n', 'room_count': 1, 'hall_count': 0, 'toilet_count': 1, 'area_sqm': 32.64, 'decoration': ' 精装修'},
                             {'link': 'http://sh.lianjia.com/zufang/SH1739130115327000576.html', 'house_code': 'SH1739130115327000576', 'district': '静安', 'subarea': '彭浦', 'compound_name': '彭新小区', 'title': '整租·彭新小区 1室1厅 南', 'price': '3600', 'lease_mode': '整租', 'type_area': '1室1厅1卫 34.36㎡', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-26', 'coordinate': '121.452328,31.316929', 'metro': "['1号线 ', ' 彭浦新村', '273m']", 'area': '34.36㎡', 'orientation': '南', 'check_in': '2023-02-28', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '1年以内', 'house_visit': '需提前预约', 'house_tags': '必看好房,官方核验,业主自荐,新上,近地铁,随时看房', 'facilities': '洗衣机,空调,衣柜,冰箱,热水器,床,天然气', 'house_desc': None, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 34.36, 'decoration': ''}]
        )
    elif number == '2':
        sourceJson = [{'link': 'http://sh.lianjia.com/zufang/SH1644706795492474880.html', 'house_code': 'SH1644706795492474880', 'district': '静安', 'subarea': '彭浦', 'compound_name': '阳景小区', 'title': '整租·阳景小区 1室1厅 南', 'price': '3500', 'lease_mode': '整租', 'type_area': '1室1厅1卫 31.15㎡', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-27', 'coordinate': '121.46428,31.324672', 'metro': None, 'area': '31.15㎡', 'orientation': '南', 'check_in': '随时入住', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '有', 'heating': '自采暖', 'lease_period': '暂无数据', 'house_visit': '随时可看', 'house_tags': '贝壳省心租,随时看房', 'facilities': '洗衣机,空调,衣柜,冰箱,热水器,床', 'house_desc': None, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 31.15, 'decoration': ''},
                      {'link': 'http://sh.lianjia.com/zufang/SH1607613614326284288.html', 'house_code': 'SH1607613614326284288', 'district': '静安', 'subarea': '闸北公园', 'compound_name': '柳营路319弄', 'title': '整租·柳营路319弄 1室1厅 南', 'price': '3800', 'lease_mode': '整租', 'type_area': '1室1厅1卫 33.90㎡', 'orient_floor': '南 低楼层/6层', 'last_maintain_time': '2023-03-01', 'coordinate': '121.4696658,31.27375379', 'metro': "['1号线 ', ' 延长路', '836m'],['8号线 ', ' 西藏北路', '839m']", 'area': ' 33.90', 'orientation': '南', 'check_in': '随时入住', 'floor': '低楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '无', 'heating': '暂无数据', 'lease_period': '暂无数据', 'house_visit': '随时可看', 'house_tags': '贝壳省心租,官方核验,新上,近地铁,随时看房', 'facilities': '空调,衣柜,电视,冰箱,热水器,床', 'house_desc': '【房源亮点】\n有钥匙随时方便看房，价格低！一口价房源，可长租2年，租期内免费维修、保洁！\n\n【交通出行】\n公共交通：地铁1号线延长路站775米，可以直达徐家汇和上海火车站、人民广场、漕宝路等地，也可以换乘多条轨交线，交通便利。公交937路、959路、66路、107路、767路 2、自驾出行：南北高架、中环高架和内环高架离小区都比较近，出行方便！\n\n【周边配套】\n小区北面出门洛川中路，往西走大宁国际广场（内有大润发）、久光百货，满足小区居民空闲时间购物的需求。从东门出去就是上海大学，步行1公里可到达1号线延长路站马戏城站，地铁前面就是第十人民医院。近南北高架，方便开车的居民出行！配套齐全，生活方便！\n\n【小区介绍】\n该小区以本地居民为主，居住人群稳定，治安好，近地铁，双轨交汇（1/8号线）是在上海这座城市的理想居住地！\n\n', 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 33.9, 'decoration': ''},
                      {'link': 'http://sh.lianjia.com/zufang/SH1741346999602511872.html', 'house_code': 'SH1741346999602511872', 'district': '静安', 'subarea': '闸北公园', 'compound_name': '柳营路319弄', 'title': '整租·柳营路319弄 1室1厅 南', 'price': '3600', 'lease_mode': '整租', 'type_area': '1室1厅1卫 34.13㎡ 精装修', 'orient_floor': '南 高楼层/6层', 'last_maintain_time': '2023-02-28', 'coordinate': '121.4696658,31.27375379', 'metro': "['1号线 ', ' 延长路', '836m'],['8号线 ', ' 西藏北路', '839m']", 'area': ' 34.13', 'orientation': '南', 'check_in': '2023-03-15', 'floor': '高楼层/6层', 'has_elevator': '无', 'has_parking': '暂无数据', 'water_type': '民水', 'electricity_type': '民电', 'gas': '无', 'heating': '暂无数据', 'lease_period': '1年以内', 'house_visit': '需提前预约', 'house_tags': '官方核验,新上,近地铁,精装', 'facilities': '洗衣机,空调,衣柜,冰箱,热水器,床,天然气', 'house_desc': None, 'room_count': 1, 'hall_count': 1, 'toilet_count': 1, 'area_sqm': 34.13, 'decoration': ' 精装修'}]
    # elif number == "3":
    #     sourceJson = []
    else:
        prompt = request.json
        AIPrompt = AIChat(prompt)
        totalSource = selectHouses(AIPrompt)
        sourceJson = toList(totalSource)
        # print(sourceJson)
        # sourceJson = ['none 1']
    # print(sourceJson)




    S = jsonify(sourceJson)
    return jsonify(sourceJson)

# 地址坐标查找
@app.route('/coordinate', methods=['POST'])
def coordinate():
    ID = request.json # 前端传入ID
    Information = IDFindHouse(ID)
    if Information == []:
        return jsonify([])
    location = Information[0]['coordinate'].split(",")
    location = json.dumps(location)
    return jsonify(location) # 返回"[a,b]"字符串

if __name__ == "__main__":
    app.run("0.0.0.0", port=5000)