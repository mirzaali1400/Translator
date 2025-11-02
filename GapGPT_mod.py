from g4f.client import Client

import time


class GapGPT:

    def __init__(self,is_continus=False):
        self.is_continus = is_continus
        self.client = Client()

    def ask(self,prompt):
        retry = 3

        for attempt in range(retry): 
            print(f"[GapGPT] : Attemp # {attempt}")
            try:
                response = self.client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "user", "content": f"{prompt}"}],
                    
                )
                response = response.choices[0].message.content
                if "error" in response :
                    print("[GapGPT] : There is an error in response, Retrying...")                    
                else:
                    return response
                
            except Exception as e:
                print(f"[GapGPT] : An unexpected error occurred: {e}")
            finally:
                time.sleep(5)

        return None




t= GapGPT()
res= t.ask("hi")
print(res)
res = t.ask("how are you today?")
print(res)
res = t.ask("is there any news that you want ot share with me?")
print(res)
