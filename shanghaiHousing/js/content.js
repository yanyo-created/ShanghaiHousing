
function fetchData(elementID) {
    let num = 1;
    let input = elementID;
    if (!input) {
        alert("请输入内容，不能为空！");
        return Promise.resolve(null);
    }
    let feedback = fetch("http://127.0.0.1:5000/search", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(input)
    })
    .then(res => res.json())
    .then(result => {
//        console.log(result);
        localStorage.setItem("houseData", JSON.stringify(result));
//        alert('result'+result);

        return result;
    });
    return feedback;
}

// 按钮函数：刷新/搜索
async function refresh(){
    // prompt：网页中的用户输入信息
    let prompt = document.getElementById('prompt').value;
//    console.log("get num: {" + num + "}")
    // 检测用户输入
    if (prompt) {
        // 进行搜索并储存于本地
        let request = await fetchData(prompt);
        localStorage.setItem("houseData", JSON.stringify(request));
        renderHouses();
//        window.location.href = `/content`;
    } else {
        alert('请输入 要求！');
    }
}

// 网页刷新函数
function renderHouses() {
    console.log('refreshing web');
    const list = document.getElementById('house-list');    // 获取前端div的指针

    // 从后端提取数据
    let houses1 = 'None';
    // 错误处理：无对应房源
    houses1 = JSON.parse(localStorage.getItem("houseData"));
//    console.log("houses:【");
//    console.log(houses1);
//    console.log("】");

    if (localStorage.getItem("houseData") == []){
        console.log("yes: []");
    }

    let html = '';
    let houses = houses1;

    if (houses.length <= 0){
        html += `<span class="noCorresponding"> 未找到相应房源～ </span>`
    };
    for (let i = 0; i < houses.length; i++) {
        const h = houses[i]; // 索引提取单个房源
        html += `
        <div class="house-block">
            <h3>${h.title}</h3>
            <div class="info">
                <p><span>房源ID：</span>${h.house_code}</p>
                <p><span>租金：</span>${h.price} 元/月</p>
                <p><span>小区：</span>${h.compound_name}</p>
                <p><span>面积：</span>${h.area_sqm} ㎡</p>
                <p><span>坐标：</span>${h.coordinate}</p><button onclick="map(\'${h.house_code}\')">查看地图</button>
                <p><span>链接：</span><a href="${h.link}" target="_blank">${h.link}</a></p>
            </div>
        </div>
        `;
    }

    list.innerHTML = html;
}

async function map(ID){
    let coordinate = await fetch("/coordinate", {
            method: "POST",
            headers:{ "Content-Type" : "application/json"},
            body: JSON.stringify(ID)
        }
    )
    .then(res => res.json())
    .then(result => {
        return result
    });
    localStorage.setItem("houseCoordinate", JSON.stringify(coordinate));
    window.location.href = `/map`;
}

window.onload = function() {
    renderHouses();
}