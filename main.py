from openai import OpenAI

client = OpenAI(
	base_url="http://localhost:11434/v1",
	api_key="ollama"
)


messages = [
	{"role": "user", "content": "Привет, объясни что такое api"},
	
]


while True:
	user_input = input(f"Твой ввод: ") + "\n"
	
	if user_input ==  "exit":
		break
	
	messages.append({"role": "user", "content": user_input})

	resp = client.chat.completions.create(
	model="qwen2.5:3b",
	messages=messages
	)
	
	answer = resp.choices[0].message.content

	messages.append({"role": "assistant", "content": answer})
	
	print(f"Qwen: {answer}\n")