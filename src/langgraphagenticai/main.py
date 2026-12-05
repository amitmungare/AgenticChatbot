import streamlit as st
from src.langgraphagenticai.ui.streamlitui.loadui import LoadStreamlitUI


def load_langgraph_agenticai_app():
    ui= LoadStreamlitUI()
    user_inputs = ui.load_streamlit_ui()

    if not user_inputs:
        st.error("Please select a valid LLM and Use Case to proceed.")
        return
    
    user_message = st.chat_input("Enter your message here...")

    # if user_message:
    #     try:
    #         obj_llm_config = GroqLLM(user_controls_input=user_inputs)
    #         model = obj_llm_config.get_llm_model()

    #         if not model:
    #             st.error("Failed to load the LLM model. Please check your configuration.")
    #             return

    #         usecase = user_inputs.get('selected_usecase')
    #         if not usecase:
    #             st.error("Please select a valid Use Case to proceed.")
    #             return
            