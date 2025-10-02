import logging
import streamlit as st
from openai import OpenAI
from LLM_call import LLM_Interface
if __name__ == "__main__":
    if 'initialized' not in st.session_state:
        st.session_state['initialized'] = True

        #init st.session_state['logger']
        st.session_state['logger'] = logging.getLogger(__name__)
        file_handler = logging.FileHandler("logs/logs.log")
        file_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
        st.session_state['logger'].addHandler(file_handler)

        #Start Logging
        st.session_state['logger'].info('-'*100)
        st.session_state['logger'].info('-'*100)
        st.session_state['logger'].info('Welcome to the SQL training ground')
        st.session_state['logger'].info('-'*100)
        st.session_state['logger'].info('-'*100)

        #init LLM interface
        st.session_state['LLM'] = LLM_Interface(logger=st.session_state['logger'])


    if st.button('Give me a problem!'):
        #send request
        st.session_state['practice_problem'] = st.session_state['LLM'].get_sql_practice_problem()
        st.write(st.session_state['practice_problem'].output_text)
        st.session_state['problem_button_pressed']=True
    if 'problem_button_pressed' in st.session_state:
        st.text_input('Answer', key='user_answer')

        
    if 'user_answer' in st.session_state:
        st.session_state['logger'].info('user_answer in session_state')
        if len(st.session_state['user_answer'])>0:
            st.session_state['logger'].info(f'user_answer: {st.session_state["user_answer"]}')
            st.write(f'Problem: \n{st.session_state["practice_problem"].output_text}')
            st.write(f'Your Answer: \n{st.session_state["user_answer"]}')
    if st.button('How did I do?'):
        print('-'*100)
        print(list(st.session_state.keys()))
        st.session_state['answer_key'] = st.session_state['LLM'].get_answer_key(st.session_state['practice_problem'].output_text)
        st.session_state['graded_answer'] = st.session_state['LLM'].grade_response(st.session_state['practice_problem'].output_text,
                                                                        st.session_state['user_answer'],
                                                                        st.session_state['practice_problem'].output_text)
        st.write(st.session_state['graded_answer'].output_text)

    #add retry button and remove non-relevant context/buttons 
    
    