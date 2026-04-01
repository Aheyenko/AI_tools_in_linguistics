import os
from google import genai


os.environ["GEMINI_API_KEY"] = "AIzaSyBz-AOKFjJM4m5U_fXQ9armApp0ePOejY0" 

def main():

    client = genai.Client()

   
    chat = client.chats.create(model="gemini-2.5-flash")

    print("="*50)
    print("Привіт! Я чат-бот на основі Gemini. Напишіть 'вихід', щоб завершити розмову.")
    print("="*50 + "\n")

   
    while True:
        user_input = input("Ви: ")
        
        # Перевірка на вихід з програми
        if user_input.lower() in ['вихід']:
            print("Чат-бот: Було приємно поспілкуватися. До побачення!")
            break
            
       
        if not user_input.strip():
            continue

        try:
            response = chat.send_message(user_input)
            print(f"Чат-бот: {response.text}\n")
            
        except Exception as e:
            print(f"\n[Помилка]: Щось пішло не так: {e}\n")

if __name__ == "__main__":
    main()