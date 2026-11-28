import os
import pandas as pd
import streamlit as st

# إعداد الصفحة وتغيير الأيقونة
st.set_page_config(
    page_title="نتيجة الامتحان الشامل - English House",
    page_icon="📚",
    layout="centered",
)

# تنسيق CSS مخصص للعنوان الفني وأزرار السهم التفاعلية
st.markdown(
    """
    <style>
    /* جعل خلفية الصفحة بالكامل بيضاء */
    .stApp {
        background-color: #FFFFFF;
    }

    /* تنسيق اسم المستر */
    .instructor-name {
        text-align: center;
        font-size: 22px;
        font-family: 'Brush Script MT', cursive, serif;
        font-weight: bold;
        color: #333333;
        margin-top: 0px;
        margin-bottom: 25px;
        letter-spacing: 1px;
    }

    /* تنسيق العنوان الفني بالمسافة المضبوطة */
    .title-first {
        font-size: 36px !important;
        font-weight: 900 !important;
        color: #000000 !important;
        font-family: 'Cairo', sans-serif;
        margin: 0px;
        line-height: 1.0;
    }

    .title-english {
        font-size: 32px !important;
        font-weight: 900 !important;
        color: #000000 !important;
        font-family: 'Cairo', sans-serif;
        margin-top: 5px;
        margin-right: 25px !important;
    }

    /* تنسيق عنوان "الآن .. نتيجة الامتحان الشامل الاول" */
    .main-title {
        font-size: 32px !important;
        font-weight: 900 !important;
        color: #000000 !important;
        text-align: center;
        margin-bottom: 30px;
        font-family: 'Cairo', sans-serif;
    }

    /* تنسيق النصوص العامة بالأسود */
    h1, h2, h3, p, label {
        color: #000000 !important;
    }

    /* صندوق النتيجة بلون أحمر أنيق */
    .result-box {
        background-color: #FDEDEC;
        border: 2px solid #E74C3C;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        margin-top: 20px;
        box-shadow: 0px 4px 10px rgba(231, 76, 60, 0.15);
    }

    /* تغيير زر "عرض النتيجة" ليكون باللون الأحمر */
    div.stButton > button {
        background-color: #E74C3C;
        color: white;
        font-weight: bold;
        font-size: 16px;
        border-radius: 8px;
        border: none;
        padding: 10px;
    }
    div.stButton > button:hover {
        background-color: #C0392B;
        color: white;
    }

    /* رسالة التنبيه باللون الأحمر */
    .custom-error {
        background-color: #FDEDEC;
        color: #C0392B !important;
        border: 1px solid #F5B7B1;
        padding: 12px;
        border-radius: 8px;
        text-align: center;
        font-weight: bold;
        margin-top: 15px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# إعدادات Google Sheet
SHEET_ID = "1fQDELH52jiOcCXzg8Lgcjj0rLYdr5XowPKj8B3kbvVo"
GID = "766487337"
CSV_URL = (
    f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={GID}"
)


@st.cache_data(ttl=60)
def load_results():
  df = pd.read_csv(CSV_URL, dtype={"Student_Code": str})
  df.columns = [str(c).strip() for c in df.columns]
  if "Student_Code" in df.columns:
    df["Student_Code"] = df["Student_Code"].fillna("").astype(str).str.strip()
  return df


# دالة ذكية للبحث عن الصور في المسارات المختلفة محلياً وعلى الكلاود
def find_image(filename):
  paths = [
      filename,
      os.path.join("English_Tracker", filename),
      os.path.join(".", filename),
  ]
  for p in paths:
    if os.path.exists(p):
      return p
  return filename


# 1. تجميع اللوجو والعنوان الفني
col1, col2 = st.columns([1, 2])

with col1:
  logo_file = find_image("logo.jpeg")
  if os.path.exists(logo_file):
    st.image(logo_file, width=120)
  else:
    st.markdown(
        "<b style='color:#E74C3C; font-size:20px;'>[English House]</b>",
        unsafe_allow_html=True,
    )

with col2:
  st.markdown(
      """
        <div style="margin-top: 5px;">
            <div class="title-first">The first</div>
            <div class="title-english">In english</div>
        </div>
        """,
      unsafe_allow_html=True,
  )

# اسم المستر
st.markdown(
    '<p class="instructor-name">~ Mr. Mohamed El Sayed ~</p>',
    unsafe_allow_html=True,
)

# 2. العنوان الرئيسي
st.markdown(
    '<p class="main-title">الآن .. نتيجة الامتحان الشامل الاول</p>',
    unsafe_allow_html=True,
)

# 3. اختيار الصف الدراسي
grade_level = st.selectbox(
    "اختر الصف الدراسي",
    ["الصف الثالث الثانوي", "الصف الثاني الثانوي", "الصف الأول الثانوي"],
)

# 4. إدخال رقم الجلوس / الكود
seat_no = st.text_input("أدخل رقم الجلوس")

# 5. زر عرض النتيجة
if st.button("عرض النتيجة", use_container_width=True):
  code_input = seat_no.strip()
  if code_input == "":
    st.markdown(
        '<div class="custom-error">⚠️ الرجاء إدخال رقم الجلوس أولاً لعرض'
        " النتيجة!</div>",
        unsafe_allow_html=True,
    )
  else:
    try:
      df = load_results()
      match = df[df["Student_Code"] == code_input]

      if match.empty:
        st.markdown(
            '<div class="custom-error">❌ لم يتم العثور على طالب بهذا الكود.</div>',
            unsafe_allow_html=True,
        )
      else:
        student = match.iloc[0]
        student_name = (
            str(student["Student_Name"]).strip()
            if "Student_Name" in student and pd.notna(student["Student_Name"])
            else "غير مسجل"
        )
        center_name = (
            str(student["المركز"]).strip()
            if "المركز" in student and pd.notna(student["المركز"])
            else grade_level
        )
        score_val = student["Score"] if "Score" in student else ""
        score_display = (
            str(score_val).strip()
            if pd.notna(score_val) and str(score_val).strip() != ""
            else "لم تظهر بعد"
        )
        total_val = student["Total_Score"] if "Total_Score" in student else ""
        total_display = (
            str(total_val).strip()
            if pd.notna(total_val) and str(total_val).strip() != ""
            else ""
        )
        final_score_text = (
            f"{score_display} / {total_display}"
            if (score_display != "لم تظهر بعد" and total_display != "")
            else score_display
        )

        st.markdown(
            f"""
                <div class="result-box">
                    <h2 style="color: #922B21 !important; margin-bottom: 15px;">نتيجة الطالب</h2>
                    <p style="font-size: 18px; margin: 5px 0;"><b>اسم الطالب:</b> {student_name}</p>
                    <p style="font-size: 18px; margin: 5px 0;"><b>الصف الدراسي:</b> {grade_level}</p>
                    <p style="font-size: 18px; margin: 5px 0;"><b>المركز:</b> {center_name}</p>
                    <p style="font-size: 18px; margin: 5px 0;"><b>رقم الجلوس / الكود:</b> {code_input}</p>
                    <hr style="margin: 15px 0; border: 0; border-top: 1px solid #E6B0AA;">
                    <p style="font-size: 22px; color: #C0392B !important; font-weight: bold;">درجة الامتحان: {final_score_text}</p>
                </div>
                """,
            unsafe_allow_html=True,
        )
    except Exception as e:
      st.markdown(
          f'<div class="custom-error">⚠️ تعذر حالياً:'
          f" {e}</div>",
          unsafe_allow_html=True,
      )

# 6. معرض الصور بأزرار أسهم أنيقة (‹ و ›) على الجانبين
st.write("---")


if "img_index" not in st.session_state:
  st.session_state.img_index = 0

images_list = ["mr1.jpeg", "mr2.jpeg"]

col_left, col_img, col_right = st.columns([1, 8, 1])

with col_left:
  st.write("")
  st.write("")
  st.write("")
  if st.button("‹"):
    st.session_state.img_index = (st.session_state.img_index - 1) % len(
        images_list
    )
    st.rerun()

with col_img:
  current_image_name = images_list[st.session_state.img_index]
  resolved_image_path = find_image(current_image_name)
  if os.path.exists(resolved_image_path):
    st.image(resolved_image_path, use_container_width=True)
  else:
    st.info(f"جارٍ تحميل {current_image_name}")

with col_right:
  st.write("")
  st.write("")
  st.write("")
  if st.button("›"):
    st.session_state.img_index = (st.session_state.img_index + 1) % len(
        images_list
    )
    st.rerun()
