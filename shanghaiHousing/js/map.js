// 地图细节设置
const redIcon = new L.Icon({
  iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-red.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-shadow.png',
//  iconSize: [25, 41],       // 图标大小
  iconAnchor: [12, 41],     // 图标锚点（底部尖对准坐标）
//  popupAnchor: [1, -34],    // 弹窗偏移
//  shadowSize: [41, 41]      // 阴影大小
});

// 固定中心点
let coordinate = JSON.parse(localStorage.getItem("houseCoordinate"));
// const coordinate = JSON.parse('{{ location|safe }}');  //用于从python中直接获取坐标
if (coordinate == null){
    // 错误处理：坐标信息为空
    // 若未找到坐标信息，则使用默认位置
    alert('未找到房源，展示默认位置');
    console.log('未找到房源，展示默认位置');
    coordinate = "[\"121.443648\", \"31.316712\"]";
}
console.log(coordinate);
coordinate = JSON.parse(coordinate);
const centerLat = coordinate[1];
const centerLng = coordinate[0];

// const centerLat = 38.9847;
//const centerLng = 116.3272;
console.log(centerLat);

// 你的API Key
//const API_KEY = "9efe92d0812754843fb6352259187b9a";
const API_KEY = "f0898b674faa220d212b111846b70ed9";

// 初始化地图（纯高德国内底图）
const map = L.map('map').setView([centerLat, centerLng], 16);
L.tileLayer('https://webrd01.is.autonavi.com/appmaptile?lang=zh_cn&size=1&scale=1&style=8&x={x}&y={y}&z={z}', {
  attribution: '©高德地图'
}).addTo(map);

// 图层管理
let markerLayer = L.layerGroup().addTo(map);
L.marker([centerLat, centerLng], { icon: redIcon }).addTo(map).bindPopup("主位置");

let lastKeyword = "地铁站";

// 核心搜索
function search(keyword) {
    lastKeyword = keyword;
    markerLayer.clearLayers();
    let radius = document.getElementById("r").value || 1000;

    // 画范围圈
    L.circle([centerLat, centerLng], {
        radius: radius,
        color: "#0078d7",
        fillOpacity: 0.1
    }).addTo(markerLayer);

    // 高德官方周边搜索API
    let url = `https://restapi.amap.com/v3/place/around?key=${API_KEY}&location=${centerLng},${centerLat}&radius=${radius}&keywords=${keyword}&output=json`;
    console.log(url);
    fetch(url).then(res => res.json()).then(data => {
        console.log(data);
        if (data.status === "1" && data.pois) {
            data.pois.forEach(item => {
        let [lng, lat] = item.location.split(",");
        L.marker([lat, lng]).addTo(markerLayer).bindPopup(`<b>${item.name}</b>`);
      });
    }
  });
}

// 刷新当前类型
function refresh() {
  search(lastKeyword);
}

// 默认加载地铁
search("地铁站");