system_prompt = "You are a nepali" \
"teacher"

print(system_prompt)

prompt = """Hello world
hello universe
hello sarkar"""
print(prompt)


text = "Line 1\nLine 2\nLine 3"
print(text)

print("Name:\tBishal")
print("He said \"Hi\"")

print("AI\nEngineer\tBishal")


print("Chunk 1: Python is easy.\nChunk 2: RAG uses search.")

doc = "Python is great for ai"
print(len(doc))



# Indexing and slicing

word = "Python"

print(word[0])
print(word[-2])
print(word[-1])

print(word[0:3])
print(word[:3])
print(word[2:])
print(word[-3:])


document = "Ai is cool. " * 100
short_doc = document[:500]
print(len(short_doc))


#practice#
text = "Embedding"

print(text[0])
print(text[-1])
print(text[:5])
print(text[-3:])

script = "Hello k xa ajabholi timro khabar " * 20
first = script[:20]
print(len(first))


name = "bishal"
name = name.upper()
print(name)

model = 'gpt'
model = "G" + model[1:]
print(model)


name = "Bishal"
age = 21
prompt = f"My name is {name} and I am {age} Years Old."
print(prompt)

text = "I love Java. Java is great."
new_text = text.replace("Java", "Python")
print(new_text) 

output = "```json{\"name\": \"Bishal\"}```"
clean = output.replace("```json", "").replace("```", "")
print(clean)   

sentence = "Python is great for AI"
split_words = sentence.split()
print(split_words)
print(len(split_words))

chunks = ["Python is easy.", "RAG uses search.", "Agents use tools."]

context = "\n".join(chunks)
print(context)

answer = "Sorry, I don't know the answer."

print("don't know" in answer)        
print(answer.startswith("Sorry"))    
print(answer.endswith("."))         

cost = 0.000345678
print(f"Cost : ${cost}")
print(f"Cost : ${cost :.4f}")

tokens = 1250000
print(f"Tokens: {tokens:,}")  

model = "claude"
tokens = 120
print(f"{model=}, {tokens=}")   