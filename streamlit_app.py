import streamlit as st

st.title("마케팅 데이터 분석 앱")

st.write("광고비와 매출을 입력하면 ROI를 계산하고, 고객 구매 금액에 따라 VIP 등급을 분류합니다.")

customer_list = ["김민준", "이서연", "박지후", "최유나", "정하람"]
money_list = [120000, 85000, 150000, 60000, 200000]

ad_cost = st.number_input("광고비를 입력하세요", min_value=1, value=100000)
sales = st.number_input("광고 후 매출을 입력하세요", min_value=0, value=250000)

if st.button("분석하기"):
    profit = sales - ad_cost
    roi = (profit / ad_cost) * 100

    if roi >= 100:
        result = "대성공"
    elif roi >= 0:
        result = "본전"
    else:
        result = "적자"

    st.subheader("광고 성과 분석 결과")
    st.write("광고비:", ad_cost, "원")
    st.write("광고 후 매출:", sales, "원")
    st.write("순이익:", profit, "원")
    st.write("ROI:", round(roi, 1), "%")
    st.write("판단 결과:", result)

    st.subheader("고객 등급 분류")

    for i in range(len(customer_list)):
        name = customer_list[i]
        money = money_list[i]

        if money >= 100000:
            grade = "VIP 고객"
        else:
            grade = "일반 고객"

        st.write(name, "/", money, "원", "/", grade)