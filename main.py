import os
SENTENCE = "I didn't knock it over; I was just checking whether gravity had renewed its subscription."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w").write(SENTENCE)
print(SENTENCE)
