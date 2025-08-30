import streamlit as st
import numpy as np

st.title("🧮 Scientific Calculator")

# User input
expression = st.text_input("Enter expression", value="")

# Help section
st.markdown("""
Supported operations:  
- `+  -  *  /` (basic arithmetic)  
- `sin(x), cos(x), tan(x)`  
- `log(x)` → natural log  
- `sqrt(x)` → square root  
- `exp(x)` → e^x  
- `pi, e` constants  
""")

# Safe dictionary for eval
allowed_names = {k: v for k, v in np.__dict__.items() if not k.startswith("__")}
allowed_names["pi"] = np.pi
allowed_names["e"] = np.e

if st.button("Calculate"):
    try:
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        st.success(f"Result: {result}")
    except Exception as e:
        st.error(f"Error: {e}")
