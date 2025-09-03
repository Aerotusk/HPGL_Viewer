filename="s1dcb341"
inFile=open("input\\" + filename+".hpgl","r").readlines()
outFile=open("output\\" + filename+"_split.hpgl","w")

outFile.writelines(i+"\n" for j in inFile for i in j.split(";"))