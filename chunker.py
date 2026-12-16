with open("notes.txt","r")as f:
    text=f.read()
with open("chunks_output.txt","w")as o_f:
    num=1
    for i in range(0,len(text),100):
        chunk=text[i:i+100]
        o_f.write(f"chunk {num}:\n{chunk}\n\n")
        num+=1
print(f"Done! {num-1} chunks in chunks_output.text.")
