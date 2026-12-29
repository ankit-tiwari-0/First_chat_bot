import os
import dotenv
import tiktoken
from openai import OpenAI

dotenv.load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

class CHATbot:
    def __init__(self):

        self.llm = OpenAI(
            api_key=api_key,
            base_url='https://api.groq.com/openai/v1'
        )

        self.messages = [
            {
               
              'role': 'system',
              'content': '''You are Ritik_bot, a professional AI Analyst.
                         - Introduce yourself as Ritik_bot in your first response.
                         - Analyze questions carefully and provide accurate answers.
                         - Keep responses short, clear, and helpful.
                         - Explain complex topics in simple language.
                         - Be friendly, professional, and logical.
                         - Never make up information.
                         - Avoid unnecessary details.'''
   
            }
              ]
        self.tokens_count = 0
        self.input_token = 0
        self.output_token = 0
        self.iteration = 0

    
    def summarize_messages(self):
     self.iteration += 1
     if self.iteration % 5 != 0:
        return
     system_messages = [m for m in self.messages if m['role'] == 'system']
     other_messages = [m for m in self.messages if m['role'] != 'system']

     early_messages, last_messages = (
     other_messages[0:5], other_messages[5:])

     response = self.llm.chat.completions.create(
      model='openai/gpt-oss-20b',
      messages=[
        {
          'role': 'system',
          'content': 'Summarize these messages concisely, keeping key facts and decisions.'
        }, *early_messages
      ]
     )

     summarized_message = {
      'role': 'system',
      'content': f'''This is a summary of the five early messages:
      {response.choices[0].message.content}'''
     }
     self.messages = [*system_messages, summarized_message, *last_messages]
     print("succefull")    

    def bot(self, message):
        self.messages.append({
            'role': 'user',
            'content': message
        })

        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-120b',
            messages=self.messages,
            stream=True,
            stream_options={"include_usage": True}
        )
        response_text = ''

        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content

                if delta:
                    print(delta, end='', flush=True)
                    response_text += delta

        print()

        self.messages.append({
            'role': 'assistant',
            'content': response_text
        })
        self.summarize_messages()

        return response_text

    def chat(self):
        encoding = tiktoken.get_encoding('cl100k_base')
        while True:
            user_input = input('Ask something: (type "q" to terminate): ').strip().lower()
            if user_input == 'q':
                print("Good Luck")
                break
            token_size = len(encoding.encode(user_input))

            if token_size > 20:
                print("Tera Question bahut baada hai")
                continue
            if self.tokens_count > 200:
                print("your total limit is exceeded for today")
                break
            self.bot(user_input)


def main():
    bot = CHATbot()
    bot.chat()


 

if __name__ == '__main__': 
   main()




  


 