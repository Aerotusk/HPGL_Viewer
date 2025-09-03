filename="s1dcb341_split"
inFile=open("input\\" + filename+".hpgl","r")
outFile=open("output\\" + filename+".svg","w")

rot=180
easy=0
offsx=3000
offsy=4500
sx=1
sy=1
y1 = 0
y2 = 0
x1 = 0
x2 = 0
outFile.writelines("<html>\n<body>\n\n")
outFile.writelines("<svg height=\"10000\" width=\"8000\" xmlns=\"http://www.w3.org/2000/svg\">")

#Easy method
if easy==1:
    for line in inFile.readlines():
        if(line[0]=='P'):
            line=line.replace("PU","")
            line=line.replace('\n','')
            line=line.split("PD")
            if(len(line)==2):
                if(rot==0):
                    [x1,y1]=(line[0].split(","))
                    [x2,y2]=(line[1].split(","))
                    x1=sx*int(x1)+5000
                    x2=sx*int(x2)+5000
                    y1=sy*int(y1)+5000
                    y2=sy*int(y2)+5000
                else:
                   if (rot==180):
                    [x1,y1]=(line[0].split(","))
                    [x2,y2]=(line[1].split(","))
                    x1=str(sx*int(x1)+5500)
                    x2=str(sx*int(x2)+5500)
                    y1=str(-sy*int(y1)+4500)
                    y2=str(-sy*int(y2)+4500)
                outFile.writelines("<line x1=\"%s\" y1=\"%s\" x2=\"%s\" y2=\"%s\" style=\"stroke:black;stroke-width:2\" />\n" % (x1,y1,x2,y2))
            
#Hard Method
else:
   lastLine=''
   PD=0
   for line in inFile.readlines():
        line=line.replace(";","") 
        #print(line) 
        if("PA" in line):
            if(lastLine != line):
                lastLine=line
                line=line.replace("PA",'')
                line=line.replace("\n",'')
                if(len(line.split(','))==2):
                    if(PD):
                        y1=y2
                        x1=x2
                        [x2,y2]=line.split(',')
                        x2=str(sx*int(''.join(i for i in x2 if i.isdigit() or i=='-'))+offsx)
                        y2=str(-sy*int(''.join(i for i in y2 if i.isdigit() or i=='-'))+offsy)
                        outFile.writelines("<line x1=\"%s\" y1=\"%s\" x2=\"%s\" y2=\"%s\" style=\"stroke:black;stroke-width:2\" />\n" % (x1,y1,x2,y2))
                    else:
                        PD=1
                        [x1,y1]=line.split(',')
                        x1=str(sx*int(''.join(i for i in x1 if i.isdigit() or i=='-'))+offsx)
                        y1=str(-sy*int(''.join(i for i in y1 if i.isdigit() or i=='-'))+offsy)
                        outFile.writelines("<circle cx=\"%s\" cy=\"%s\" r=\"1\" />\n" % (x1,y1))
        else:
            if("PU" in line):
                line=line.replace("PU",'')
                line=line.replace("\n",'')
                if(len(line.split(','))==2):
                    [x1,y1]=line.split(',')
                    x1=str(sx*int(''.join(i for i in x1 if i.isdigit() or i=='-'))+offsx)
                    y1=str(-sy*int(''.join(i for i in y1 if i.isdigit() or i=='-'))+offsy)
                    PD=0
            else:
                if("PD" in line):
                    line=line.replace("PD",'')
                    line=line.replace("\n",'')
                    if(len(line.split(','))==2):
                        [x2,y2]=line.split(',')
                        x2=str(sx*int(''.join(i for i in x2 if i.isdigit() or i=='-'))+offsx)
                        y2=str(-sy*int(''.join(i for i in y2 if i.isdigit() or i=='-'))+offsy)
                        PD=1
                        outFile.writelines("<line x1=\"%s\" y1=\"%s\" x2=\"%s\" y2=\"%s\" style=\"stroke:black;stroke-width:2\" />\n" % (x1,y1,x2,y2))
                    
outFile.writelines("</svg>\n\n</body>\n</html>")