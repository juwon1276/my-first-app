import streamlit as st
st.title('주원이의 첫앱')
st.write('반가워요 와주어서 감사해요')
```python
import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="🎮 MBTI 포켓몬 추천기",
    page_icon="⚡",
)

# MBTI 데이터
pokemon_data = {
    "INTJ": {
        "pokemon": "뮤츠 🧠",
        "desc": "전략적이고 똑똑한 천재형!",
        "situation": "팀 프로젝트에서 모두가 막혔을 때 해결책을 제시하는 숨은 보스 😎"
    },
    "INTP": {
        "pokemon": "후딘 🔮",
        "desc": "호기심 많고 분석을 좋아하는 발명가!",
        "situation": "밤새 새로운 아이디어를 연구하며 행복해하는 타입 💡"
    },
    "ENTJ": {
        "pokemon": "리자몽 🔥",
        "desc": "강력한 리더십과 추진력을 가진 지휘관!",
        "situation": "어려운 미션을 이끌며 모두를 승리로 이끄는 타입 🏆"
    },
    "ENTP": {
        "pokemon": "피카츄 ⚡",
        "desc": "재치 있고 에너지 넘치는 아이디어 뱅크!",
        "situation": "새로운 도전을 발견하면 가장 먼저 달려가는 타입 🚀"
    },
    "INFJ": {
        "pokemon": "루기아 🌊",
        "desc": "신비롭고 깊은 통찰력을 가진 조언자!",
        "situation": "친구 고민을 진심으로 들어주는 따뜻한 존재 💙"
    },
    "INFP": {
        "pokemon": "이브이 🌈",
        "desc": "감성적이고 상상력이 풍부한 몽상가!",
        "situation": "예술과 창작 속에서 행복을 찾는 타입 🎨"
    },
    "ENFJ": {
        "pokemon": "가디안 ❤️",
        "desc": "사람들을 챙기고 이끄는 따뜻한 리더!",
        "situation": "모두가 즐거운 분위기를 만들 때 가장 빛남 ✨"
    },
    "ENFP": {
        "pokemon": "토게키스 🕊️",
        "desc": "긍정 에너지 폭발! 자유로운 영혼!",
        "situation": "새로운 사람들과 금세 친구가 되는 타입 😆"
    },
    "ISTJ": {
        "pokemon": "거북왕 💦",
        "desc": "책임감 있고 믿음직한 현실주의자!",
        "situation": "중요한 일을 묵묵히 완수하는 타입 📋"
    },
    "ISFJ": {
        "pokemon": "해피너스 🥚",
        "desc": "배려심 넘치고 따뜻한 수호자!",
        "situation": "아픈 친구를 가장 먼저 챙기는 타입 🤗"
    },
    "ESTJ": {
        "pokemon": "괴력몬 💪",
        "desc": "실행력과 책임감이 뛰어난 관리자!",
        "situation": "팀을 체계적으로 정리하는 능력자 📈"
    },
    "ESFJ": {
        "pokemon": "푸린 🎤",
        "desc": "친화력 만렙! 분위기 메이커!",
        "situation": "모임에서 모두를 웃게 만드는 타입 🎉"
    },
    "ISTP": {
        "pokemon": "루카리오 🥋",
        "desc": "냉철하고 실용적인 문제 해결사!",
        "situation": "위기 상황에서 침착하게 해결하는 타입 😎"
    },
    "ISFP": {
        "pokemon": "나인테일 🦊",
        "desc": "감각적이고 자유로운 예술가!",
        "situation": "자신만의 스타일을 멋지게 표현하는 타입 🎵"
    },
    "ESTP": {
        "pokemon": "팬텀 👻",
        "desc": "모험을 사랑하는 액션 히어로!",
        "situation": "재미있는 일이 생기면 가장 먼저 뛰어드는 타입 🎢"
    },
    "ESFP": {
        "pokemon": "파이리 🔥",
        "desc": "에너지 넘치는 슈퍼스타!",
        "situation": "사람들 앞에서 빛나는 무대 체질 🌟"
    }
}

# 제목
st.title("🎮 MBTI 포켓몬 추천기 🐾")
st.markdown("---")

st.write("✨ 당신의 MBTI를 선택하면")
st.write("🐾 가장 잘 어울리는 포켓몬")
st.write("🌈 성격 설명")
st.write("🎭 빛나는 상황")
st.write("을 알려드립니다!")

st.markdown("## 🧩 MBTI 선택")

mbti = st.selectbox(
    "👇 당신의 MBTI는?",
    sorted(pokemon_data.keys())
)

if st.button("🎁 포켓몬 추천받기!"):
    result = pokemon_data[mbti]

    st.balloons()

    st.markdown("---")
    st.subheader("🎉 결과 발표! 🎉")

    st.success(f"🐾 당신에게 가장 잘 어울리는 포켓몬은 **{result['pokemon']}** 입니다!")

    st.markdown(f"""
### ✨ 성격 설명
{result['desc']}

### 🎭 이런 상황에서 빛나요!
{result['situation']}

### 🎮 한 줄 평가
{result['pokemon']}와(과) 함께라면 오늘도 모험 성공! 🚀✨😆
""")

    st.info("💡 친구들의 MBTI도 테스트해 보세요! 🎉🎉🎉")

st.markdown("---")
st.caption("⚡ MBTI × Pokémon Fun App 🐾")
```

`requirements.txt`

```txt
streamlit
```

배포용으로는 이 두 파일만 있으면 Streamlit Community Cloud에서 바로 실행됩니다. 🚀🐾⚡
