import folium

# 创建地图（中心点、缩放级别）
m = folium.Map(
    location=[39.9042, 116.4074],  # 北京坐标
    zoom_start=12,
    tiles="OpenStreetMap"
)

# 添加一个标记点
folium.Marker(
    location=[39.9042, 116.4074],
    popup="我在这里!",
    icon=folium.Icon(color="blue", icon="info-sign")
).add_to(m)

# 保存成 HTML 文件
m.save("map.html")
print("地图已保存为 map.html，用浏览器打开即可查看")