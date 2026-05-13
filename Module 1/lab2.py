import os.path
import sys
fname=input("Enter the filename to sort:")
if not os.path.isfile(fname):
    print("File", fname, "doesn't exists")
    sys.exit(0)
infile=open(fname, "r")  
lines=infile.readlines() 
infile.close() 
linelist=[]
for line in lines:
    linelist.append(line.strip())
    linelist.sort()
    outfile=open("sorted.text", "w+")
    if not os.path.isfile(fname):
        print("Not able to creates sorted.text")
        sys.exit(0)
        for line in linelist:
            outfile.write(line+"\n")
        outfile.seek(0,0)    
        fstr=outfile.read()
        print("sorted.txt contains", len(linelist),"lines")
        outputfile.close()