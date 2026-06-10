import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "datastructure_quiz.settings")
django.setup()

from quiz.models import Question

Question.objects.all().delete()

questions = [
    ("下列何者的基本操作包含 Find 與 Union？", "堆疊", "佇列", "優先佇列", "不相交集合", "D"),
    ("不相交集合中，Find 的目的為何？", "搜尋資料", "求集合個數", "找到集合代表", "排序位置", "C"),
    ("不相交集合中，Union 的目的為何？", "搜尋資料", "取聯集", "取交集", "取差集", "B"),
    ("每個元素剛開始的代表為何？", "根節點", "元素本身", "第一個元素", "最後元素", "B"),
    ("不相交集合通常使用哪種資料結構實作？", "陣列", "堆疊", "佇列", "二元樹", "A"),
    ("何者適合用來確保迷宮起點與終點路徑存在？", "堆疊", "佇列", "優先佇列", "不相交集合", "D"),
    ("何者適合用來解連通元問題？", "堆疊", "佇列", "優先佇列", "不相交集合", "D"),
    ("若兩個元素 Find 結果相同，代表什麼？", "數值相同", "同一集合", "未初始化", "一定相鄰", "B"),
    ("Union(a,b) 的主要功能是什麼？", "合併兩者所在集合", "比較大小", "刪除資料", "排序資料", "A"),
    ("路徑壓縮的主要目的是什麼？", "增加高度", "減少 Find 時間", "排序資料", "刪除重複資料", "B"),
    ("一開始有 5 個元素，通常會形成幾個集合？", "1", "2", "5", "10", "C"),
    ("下列何者是不相交集合常見應用？", "判斷節點是否連通", "製作動畫", "圖片濾鏡", "大小寫轉換", "A"),
    ("Kruskal 演算法中，不相交集合主要用來做什麼？", "判斷是否形成迴圈", "反向排序", "計算座標", "儲存顏色", "A"),
    ("若 Find(x) 回傳 x 本身，代表 x 可能是什麼？", "代表或根節點", "已刪除", "最後加入", "不在集合中", "A"),
    ("Union by Rank 的主要目的為何？", "美化名稱", "讓樹不要太高", "讓數值相同", "清空陣列", "B"),
]

for q in questions:
    Question.objects.create(
        question_text=q[0],
        choice_a=q[1],
        choice_b=q[2],
        choice_c=q[3],
        choice_d=q[4],
        correct_answer=q[5],
        difficulty="Easy"
    )

print("題庫匯入完成，共", Question.objects.count(), "題")