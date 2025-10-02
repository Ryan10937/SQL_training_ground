from openai import OpenAI
class LLM_Interface:
    def __init__(self,logger,api_key=None):
        #get client with API Key
        if api_key==None:
            with open('api_key.scret', 'r') as f:
                api_key = f.read()
        self.client = OpenAI(api_key=api_key)
        logger.info('OpenAI client created')
        self.instructions='''
            You are a SQL expert, you are able to create, solve, and grade responses to complex SQL problems. 
            Your answers must be limited, but contain all necessary information.
            When solving problems, your answers need to be consise and only contain SQL code. 
            When grading problems, be very critical and informative. Your goal is to teach the user how to be the best SQL developer.
        '''
    def send_request(self,model,instructions,input):
        assert type(model)==str
        assert type(instructions)==str
        assert type(input)==str
        response = self.client.responses.create(
            model=model,
            instructions=instructions,
            input=input
        )
        return response
    def get_sql_practice_problem(self):
        model="gpt-4o"
        instructions=self.instructions
        input='''Create a SQL word problem that is transaction-data themed. 
            It should be relatively simple. The expected solution should be a SQL query, but do not give the solution. 
            Give the column names and descriptions for each column in each table
            '''
        response = self.send_request(model,instructions,input)
        return response
    def get_answer_key(self,word_problem):
        model='gpt-4o'
        instructions=self.instructions
        input = f'Answer this SQL problem. Only respond with code, no other text or explanation. Here is the word problem: {word_problem}'
        response = self.send_request(model,instructions,input)
        return response
    def grade_response(self,problem,user_response,answer_key):
        model='gpt-4o'
        instructions = self.instructions
        input = f'''Compare the following user response to the correct answer (both labeled below). 
                Give constructive feedback and grade the user response with an A, B, C, D or F. 
                Give 3 reasons who you chose this letter grade and what the user could have done to get a higher letter grade.
                Practice Problem: {problem}
                
                User Response:{user_response}
                
                Correct Answer:{answer_key}'''
        response = self.send_request(model,instructions,input)
        return response