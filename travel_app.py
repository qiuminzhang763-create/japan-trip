import streamlit as st
import random

# ==============================
# 🎨 1. 动森风格设置 (CSS样式)
# ==============================
def set_style():
    st.markdown("""
    <style>
    /* 整体背景：动森草地色 */
    .stApp {
        background-color: #F2F7E5; 
    }
    /* 卡片样式：圆角+奶油色背景 */
    .mission-card {
        background-color: #FFFDF5;
        border: 2px solid #8B5A2B; /* 树干棕色边框 */
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 5px 5px 0px #E0D8B0; /* 可爱的阴影 */
        color: #5A4A42;
    }
    /* 标题样式 */
    h1, h2, h3 {
        color: #556B2F; /* 深橄榄绿 */
        font-family: "Arial Rounded MT Bold", sans-serif;
    }
    /* 按钮样式 */
    .stButton>button {
        background-color: #FFD700; /* 铃钱金 */
        color: #5A4A42;
        border-radius: 20px;
        border: 2px solid #fff;
    }
    </style>
    """, unsafe_allow_html=True)

# ==============================
# 🦆 2. 小黄鸭作战系统
# ==============================
def duck_game():
    st.markdown("---")
    st.subheader("🐤 Special Mission：小黄鸭作战")
    
    st.info("规则：如果你在旅途中发现了藏起来的小黄鸭，请点击下方按钮抽取奖励！")

    rewards = [
        "🫂 奖励：拥抱 10 秒",
        "🥤 奖励：一杯好喝的饮料",
        "🎟️ 奖励：本次旅行中的“免单券” (由 Amin 买单)",
        "🧞‍♂️ 奖励：Amin 的未来愿望响应权 (限小事)",
        "📸 奖励：指定对方做一个搞怪 Pose 拍照",
        "🍦 奖励：便利店冰淇淋一个"
    ]

    if st.button("🦆 我找到鸭鸭了！点击兑换"):
        gift = random.choice(rewards)
        st.balloons()  # 放飞气球特效
        st.success(f"🎉 恭喜！你抽中了：\n\n**{gift}**")

# ==============================
# 🗺️ 3. 每日任务数据
# ==============================
missions = {
    "Day 1: 11/28 (出发)": {
        "loc": "梅田 → 奈良",
        "title": "起点",
        "content": "在染发后拍一张“新身份合照”，记录我们友情的全新阶段。",
        "reward": "获得一件特殊的“光源装备” ",
        "note": "今日可能出现第一只小黄鸭 🐤"
    },
    "Day 2: 11/29 (奈良)": {
        "loc": "奈良 (春日神社/若草山)",
        "title": "鹿鹿喜剧大赛",
        "content": "找到一只“最符合我们幽默感的鹿”，拍下你认为“全场最搞笑”的合照。\n\n比拼：Afei vs Amin，谁拍得更荒诞？",
        "reward": "胜者获得 711 购物免单券",
        "note": "今日会出现小黄鸭 🐤"
    },
    "Day 3: 11/30 (岚山)": {
        "loc": "京都 岚山",
        "title": "竹林里的第一次远行",
        "content": "在竹林中拍摄一张“官方旅行合照”，作为我们第一次出国旅行的认证。",
        "reward": "限定酒杯",
        "note": "留意小黄鸭提示"
    },
    "Day 4: 12/1 (京都)": {
        "loc": "京都 (清水寺/八坂神社)",
        "title": "护身符交换式",
        "content": "挑选一枚御守，写下一个想为对方守护的愿望。",
        "reward": "交换后获得“友情御守袋”",
        "note": "留意小黄鸭提示"
    },
    "Day 5: 12/2 (青森)": {
        "loc": "大阪 ✈️ 青森",
        "title": "北方的风，把旧日吹走",
        "content": "在今天的行程某处写下一段“小日记”。\n将日记折好，放入信封中彼此交换，最后一天统一开启。",
        "reward": "两封信将成为“友情档案核心文物”",
        "note": "提示：雪地、小店边缘、高脚凳附近"
    },
    "Day 6: 12/3 (弘前)": {
        "loc": "弘前",
        "title": "来试试看吧",
        "content": "选一棵你觉得最特别的树或建筑，拍照并说出理由。",
        "reward": "精神共鸣 +1",
        "note": "提示：靠近树木处，几率高"
    },
    "Day 7: 12/4 (美术馆)": {
        "loc": "青森美术馆 → 大阪",
        "title": "艺术给我们的签名",
        "content": "任选一件物品，用一句中二到离谱的话为我们的友情写注解。",
        "reward": "获得一份特殊礼物",
        "note": "留意小黄鸭提示"
    },
    "Day 8: 12/5 (关西)": {
        "loc": "关西",
        "title": "共享心情",
        "content": "睡前分享关于准备这段旅行或者这段时间的心情，互相倾诉拥抱。",
        "reward": "香薰",
        "note": "留意小黄鸭提示"
    },
    "Day 9: 12/7 (归途)": {
        "loc": "大阪 → 广州",
        "title": "远征结束，但故事刚开始",
        "content": "在机场拍一张“友情续作合照”。",
        "reward": "解锁生日礼物线索 🎂",
        "note": "旅途结束，期待下一次冒险"
    }
}

# ==============================
# 📱 4. 主界面逻辑
# ==============================
def main():
    st.set_page_config(page_title="Amin & Afei's Trip", page_icon="✈️")
    set_style() # 应用动森皮肤

    # 标题区
    st.title("🍃 Amin & Afei 的岛屿护照")
    st.caption("2025 Japan Trip | Friendship Mission Passport")

    # 侧边栏选择日期
    st.sidebar.header("🗓️ 选择旅行日期")
    selected_day = st.sidebar.radio("Select Day:", list(missions.keys()))

    # 获取选中任务
    mission = missions[selected_day]

    # 显示卡片
    st.markdown(f"""
    <div class="mission-card">
        <h3>📍 {mission['loc']}</h3>
        <h2>【MISSION】{mission['title']}</h2>
        <hr style="border-top: 1px dashed #8B5A2B;">
        <p><strong>📝 任务内容：</strong><br>{mission['content'].replace(chr(10), '<br>')}</p>
        <p><strong>🎁 奖励：</strong><br>{mission['reward']}</p>
        <p style="font-size:0.9em; color:#888;"><em>💡 {mission['note']}</em></p>
    </div>
    """, unsafe_allow_html=True)

    # 底部小黄鸭游戏
    duck_game()

if __name__ == "__main__":
    main()
