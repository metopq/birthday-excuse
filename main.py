import os
LINE="I did not forget your birthday - I remembered it so hard at 3am that my brain filed it under 'already celebrated' and went back to sleep."
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(out,exist_ok=True)
open(os.path.join(out,"entry.txt"),"w").write(LINE+"\n")
print(LINE)
