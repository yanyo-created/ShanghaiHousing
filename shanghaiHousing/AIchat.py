import http.client
import json

text = "我最近在静安区彭浦一带找房子，看中了临汾路 1564 弄这套房源，它是整租的1 室户型，面积 34.97㎡，月租 3700 元，朝南采光很好，在6层，没有电梯，整体条件很符合我的租房需求，性价比也不错。"
conn = http.client.HTTPSConnection("api.chatanywhere.tech")
payload = json.dumps({
   "model": "gpt-3.5-turbo",
   "messages": [
      {
         "role": "system",
         "content": "You are a helpful assistant."
      },
      {
         "role": "user",
         "content": f"Hello! summarize this message in to a list in the form[区（district），镇（subarea），街道/门牌号（compound_name），整租/合租（lease_mode），几室（room_count），min面积，max面积，min价格，max价格，朝向（orientation）（东/南/西/北），楼层（floor），电梯（has_elevator）（有/无）]:\"{text}\"。若文中没有提及任何，楼层和价格用数字0 / 999999999替换的min/max。若文中提及但未明确定min/max，则使用 提及值±5（面积）/提及值±200（价格） 分别作为两个的min/max。\"区域\"属性使用街道和门牌号，不要使用区。其余所有属性，若文中没提到，则使用括号中的英文名作为属性值（必须完全符合）。不需要换行符。"
      }
   ]
})
headers = {
   'Authorization': 'sk-CXgSiqZlruvdlEG9CrqjRtiArLy8j4hHOgSijd5tvIdSsZJ2',
   'Content-Type': 'application/json'
}
conn.request("POST", "/v1/chat/completions", payload, headers)
res = conn.getresponse()
data = res.read()
respond = json.loads(data.decode("utf-8"))["choices"][0]['message']["content"]
print(type(respond))
# print(respond)
# print(data.decode("utf-8"))
