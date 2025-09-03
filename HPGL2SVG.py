import tkinter as tk #please make a GUI at some point

filename="s1dcb341_split"
inFile=open("input\\" + filename+".hpgl","r").readlines()
outFile=open("output\\" + filename+".svg","w")
scale=0.1
pens = [(255,255,255),
        (0,0,0),
        (255,0,0),
        (0,255,0),
        (255,255,0),
        (0,0,255),
        (255,0,255),
        (0,255,255),
        (254,254,254),
        (0,0,0),
        (255,0,0),
        (255,255,0),
        (0,255,0),
        (0,255,255),
        (0,0,255),
        (191,127,204),
        (255,0,255),
        (186,204,186),
        (51,216,127),
        (51,170,119),
        (0,127,255),
        (255,178,0),
        (255,0,127),
        (204,229,127),
        (221,135,68)]

outFile.writelines("<html>\n\t<body>\n") # SVG file header
xSize=11000
ySize=17000 #Default to 11x17

for line in inFile:
    if ("IW" in line) or ("IP" in line): #Get drawing size from HPGL file
        line = ''.join(i for i in line if i in "-,0123456789")
        [x1,y1,x2,y2] = list(map(int, line.split(",")))
        xmin=min([x1,x2])
        xmax=max([x1,x2])
        ymin=min([y1,y2])
        ymax=max([y1,y2])
        xSize=str((xmax-xmin)*scale)
        ySize=str((ymax-ymin)*scale)
        break
outFile.writelines(f"\t\t<svg height=\"{ySize}\" width=\"{xSize}\" xmlns=\"http://www.w3.org/2000/svg\">\n")  #Write size to SVG file

PenDn=0             # Whether or not the pen is currently down
lastLine=""         # For checking repeat lines (most egregious on PA commands)
polyMode=0          # Check for Polygon Mode
polyBuff=[]         # Polygon Coordinate Buffer
lineColor="black"   # Default line color black
[x1,y1,x2,y2] = [0,0,0,0]
for line in inFile:  
    if "PU" in line and "PD" in line:   # Move and draw command (PU and PD in the same line)
        PenDn=1
        line=line.replace("PD",",")
        line = ''.join(i for i in line if i in "-,0123456789")
        [x1,y1,x2,y2] = list(map(int, line.split(",")))
        outFile.writelines(f"\t\t\t<line x1=\"{(x1-xmin)*scale}\" y1=\"{(-y1-ymin)*scale}\" x2=\"{(x2-xmin)*scale}\" y2=\"{(-y2-ymin)*scale}\" style=\"stroke:{lineColor};stroke-width:2\"/>\n")
    elif "PA" in line:      # Pen Absolute command. Moves pen to coordinate without changing pen up/down.
        if(lastLine!=line): # Check for repeat lines
            lastLine=line
            Label = 1 if "LB" in line else 0  # Label command; Pen must be lifted after label
            line = ''.join(i for i in line if i in "-,0123456789")
            if(polyMode or len(line.split(","))>2): # Put coordinates into buffer during Polygon Mode
                absolutes = list(map(int, line.split(",")))
                for i in range(int(len(absolutes)/2)):  # Could have multiple coordinates in one line
                    # polyBuff.append((absolutes[2*i-2],absolutes[2*i-1]))
                    [x1,y1] = [x2,y2]
                    [x2,y2] = [absolutes[2*i],absolutes[2*i+1]]
                    if(PenDn):
                        outFile.writelines(f"\t\t\t<line x1=\"{(x1-xmin)*scale}\" y1=\"{(-y1-ymin)*scale}\" x2=\"{(x2-xmin)*scale}\" y2=\"{(-y2-ymin)*scale}\" style=\"stroke:{lineColor};stroke-width:2\"/>\n")
            else:   # "Move" pen, drawing if Pen Down and just loading coordinates otherwise
                [x1,y1] = [x2,y2]
                [x2,y2] = list(map(int, line.split(",")))
                if(PenDn):
                    outFile.writelines(f"\t\t\t<line x1=\"{(x1-xmin)*scale}\" y1=\"{(-y1-ymin)*scale}\" x2=\"{(x2-xmin)*scale}\" y2=\"{(-y2-ymin)*scale}\" style=\"stroke:{lineColor};stroke-width:2\"/>\n")
                if Label:
                    PenDn=0
                # else:
                #     PenDn=1
    elif "PU" in line: # Pen up and move
        PenDn=0
        line = ''.join(i for i in line if i in "-,0123456789")
        if len(line.split(","))==2:
            [x2,y2] = list(map(int, line.split(",")))
    elif "PD" in line: # Pen down and draw
        PenDn=1
        line = ''.join(i for i in line if i in "-,0123456789")
        if(len(line.split(","))==2):
            [x1,y1] = [x2,y2]
            [x2,y2] = list(map(int, line.split(",")))
            outFile.writelines(f"\t\t\t<line x1=\"{(x1-xmin)*scale}\" y1=\"{(-y1-ymin)*scale}\" x2=\"{(x2-xmin)*scale}\" y2=\"{(-y2-ymin)*scale}\" style=\"stroke:{lineColor};stroke-width:2\"/>\n")
    elif "PM" in line: # Polygon Mode. PM, PM0 start polygon mode and clear buffer. PM1,PM2 signify the closing of a polygon
        line = ''.join(i for i in line if i in "12")
        match line:
            case '':
                polyMode=1
                polyBuff=[]
            case '1':
                polyMode=1
                polyStr = ''.join("%s,%s " % (i[0]-xmin,-i[1]-ymin) for i in polyBuff)
                outFile.writelines("\t\t\t<polygon points=\"%s\" style=\"fill:white;stroke:%s;stroke-width:2\" />\n" % (polyStr,lineColor))
            case '2':
                polyMode=0
                polyStr = ''.join("%s,%s " % (i[0]-xmin,-i[1]-ymin) for i in polyBuff)
                outFile.writelines("\t\t\t<polygon points=\"%s\" style=\"fill:black;stroke:%s;stroke-width:2\" />\n" % (polyStr,lineColor))
    elif "FP" in line: # Fill Polygon. Shading, etc. not currently implemented
        polyStr = ''.join("%s,%s " % (i[0]-xmin,-i[1]-ymin) for i in polyBuff)
        outFile.writelines("\t\t\t<polygon points=\"%s\" style=\"fill:%s;stroke:%s;stroke-width:1\" />\n" % (polyStr,lineColor,lineColor))  
    elif "SP" in line: # Change line color
        line = ''.join(i for i in line if i in "0123456789")
        if(line==''):
            line=1
        line=int(line)
        lineColor = "rgb(%s,%s,%s)" % (pens[line][0],pens[line][1],pens[line][2])
    else: # Print all lines which have not been implemented. Maybe tackle some of them?
        if line!='\n':
            print(line) 
 
outFile.writelines("\t\t</svg>\n\t</body>\n</html>")  # SVG file footer