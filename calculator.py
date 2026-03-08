import streamlit as st

#application name
st.title("Calculator 📱")

#user inputs
number_1 = st.number_input("enter a number",
value=0.0)

number_2 = st.number_input("enter another number",
value=0.0)

#operation selector
operação = st.selectbox(
    "Select the operation",
    ("addition", "subtraction", "multiplication", "division")
)
#Calculation Button
if st.button("calculate"):
    if operação == "addition":
        resultado = number_1+number_2
    
    elif operação == "subtraction":
        resultado = number_1-number_2
    
    elif operação == "multiplication":
        resultado = number_1*number_2
    
    elif operação == "division":
        if number_2 == 0:
            st.error("This operation is not possible.. ❌ ")
        resultado = None
    else:
        number_1/number_2

#result display
if resultado is not None:
    st.success(f"✅ This is result: {resultado}")

    