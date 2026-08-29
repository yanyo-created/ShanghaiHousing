// Function for test
function goToUserPage() {
    const userName = document.getElementById('UserName').value;
    if (userName) {
        window.location.href = `/user/${userName}`;
    } else {
        alert('请输入用户名！');
    }
}

function handleEnterKey(event) {
    // 1. 只监听回车键（keyCode 13 是回车）
    if (event.keyCode !== 13) return;
    // 2. 关键：判断是否处于输入法组合状态（防中文输入法误触）
    // isComposing 为 true 表示正在输入（比如中文选字），不触发跳转
    if (event.isComposing || event.key === 'Process') {
        return;
    }
    // 3. 非输入法状态的回车，触发跳转
    event.preventDefault(); // 阻止默认行为（比如表单提交）
    goToUserPage();
   }

// Function to find house by user's requirement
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
        console.log(result);
//        alert('result'+result);
//        localStorage.setItem("houseData", JSON.stringify(result));
//        window.location.href = `/content/${data}`;
        return result;
    });
    return feedback;
}

// Function for search house by user's requirement
async function searchHouse(){
    const request = document.getElementById('houseRequire').value;
    if (request) {
        const data = await fetchData(request);
//        alert('Search Done!')
        localStorage.setItem("houseData", JSON.stringify(data));
        window.location.href = `/content`;

    } else {
        alert('请输入 要求！');
    }
}

// Function for finding map
async function map(){
    const HouseID = document.getElementById('houseID').value;
    if (HouseID) {
        let data = await fetch('http://127.0.0.1:5000/coordinate',{
            method: "POST",
            headers: { "Content-Type": "application/json"},
            body: JSON.stringify(HouseID)
        })
        .then(res => res.json())
        .then(result => {
            return result;
        })

        if(data != ''){
            alert('跳转中...');
            alert('data:「' + data + '」');
            localStorage.setItem("houseCoordinate", JSON.stringify(data));
            window.location.href = `/map`;
        } else {
            alert('房屋不存在');
        }
    } else {
        alert('请输入 房屋ID！');
    }
}

function test(){
    window.location.href = `/test`;
}