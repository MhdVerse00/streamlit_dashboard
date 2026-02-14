import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Simple Data Dashboard", layout="wide")
st.title("📊 داشبورد تحلیلی ساده با Streamlit")

# مرحله 1: آپلود فایل CSV
uploaded_file = st.file_uploader("لطفاً یک فایل CSV آپلود کنید", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("✅ پیش‌نمایش داده‌ها")
    st.dataframe(df.head())

    # مرحله 2: تحلیل ساده
    st.subheader("📈 تحلیل داده‌ها")
    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    
    if numeric_cols:
        st.write("ستون‌های عددی موجود:", numeric_cols)
        
        col = st.selectbox("ستون موردنظر برای تحلیل:", numeric_cols)
        st.write(f"میانگین: {df[col].mean():.2f}")
        st.write(f"حداقل: {df[col].min():.2f}")
        st.write(f"حداکثر: {df[col].max():.2f}")
        
        # مرحله 3: نمودار تعاملی
        st.subheader("📊 نمودار تعاملی")
        fig = px.histogram(df, x=col, title=f"Histogram of {col}")
        st.plotly_chart(fig)
    else:
        st.warning("ستونی با داده عددی پیدا نشد!")

    # مرحله 4: دانلود گزارش CSV
    st.subheader("💾 دانلود داده‌ها")
    st.download_button(
        "دانلود فایل CSV پردازش شده",
        data=df.to_csv(index=False).encode('utf-8'),
        file_name="processed_data.csv",
        mime="text/csv"
    )
