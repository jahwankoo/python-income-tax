import streamlit as st

# 제목
st.title("💰 소득 수준 및 세금 계산기")

# 사용자 입력
income = st.number_input("월 소득을 입력하세요 (달러 기준):", min_value=0, step=100)
tax = 0

# 계산 버튼
if st.button("세금 계산하기"):
    if income >= 7000:
        level = "고소득층"
        tax = income * 0.5   # 50% 세율
    elif income >= 4000:
        level = "중간소득층"
        tax = income * 0.25  # 25% 세율
    else:
        level = "저소득층"
        tax = income * 0.1   # 10% 세율

    # 결과 출력
    st.subheader("결과")
    st.write("소득 수준:", level)
    st.write(f"예상 세금: {tax:.2f} 달러")
