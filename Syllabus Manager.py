





#Made by Subham Chakraborty, Ankit kumar, Aditya Adarsh, Raunak kumar
#file  -> the key
#file2 -> each day plan
#file3 -> main file of storage
#file4 -> key 2 to store a number which give the line in which percentage is stored in file3
#file5 -> temporary file to open the syllabus file
#some functions:-
def check(f):   #checks if file is filled or not
    f.seek(0)
    x = f.read(1)
    if not x:
        return False
    return True
def linecounter(f):   #counts number of total lines
    f.seek(0)
    x=f.readlines()
    y = len(x)
    return y
def recommendation():
    n = int(input("Enter number of days left before you need to complete the syllabus"))
    file4 = open("key2.txt","a+")
    file3 = open("DayLog.txt", "a+")
    f = check(file4)
    file.seek(0)
    z = int(file.readlines()[0])
    file.seek(0)
    if f:
        file4.seek(0)
        xxx = file4.readlines()[-1]
        xx = xxx.strip()
        x =int(xx)
        line = (2*(z+1))+((2*z + 3)*(x-1))
        file3.seek(0)
        lll = file3.readlines()[line]
        ll = lll.strip()
        l = float(ll)
        f=0
        for i in range(y):
            line = 2*(i+1)
            file.seek(0)
            xx = file.readlines()[line]
            xxx = xx.strip()
            file5 = open(xxx, "r")
            yy = file5.read()
            ff=1
            for i in yy:
                if i == ",":
                    ff = ff+1
            f = f+ff
        z=100-l
        if (z*f) % 100 !=0:
            notdone = (z*f)/100 +1
        else:
            notdone = (z*f)/100
    else:
        f=0
        for i in range(y):
            line = 2*(i+1)
            file.seek(0)
            xx = file.readlines()[line]
            xxx = xx.strip()
            file5 = open(xxx, "r")
            yy = file5.read()
            ff=1
            for i in yy:
                if i == ",":
                    ff = ff+1
            f = f+ff
        notdone = f
    perday = notdone/n
    perday = round(perday, 2)
    return perday
#some variables:-
boardphy12=boardphy12="electric charges and fields, electrostatic potential and capacitance,current electricity, magnetic effect s of current,magnetism and matter, electromagnetic induction,alternating current,electromagnetic waves,ray optics,wave optics,atoms,nuclei,dual nature of matter and radiation, semiconductor"
boardchem12="solutions, chemical kinetics, electrochemistry,d and f block elements, coordination compounds,haloalkanes and haloarenes,alcohol phenol ether,aldehydes ketones and carboxylic acid,amines, biomolecules"
boardmaths12="relations and function s,inverse trigonometric function,matrices, determinants, continuity and differentiability, application of derivatives,integrals, application of integrals,differential equations,vector algebra,3d geometry,linear programming,probability"
boardeng12="letter writing,notice writing,job application,article writing,invitation,unseen passage,the lost spring,the last lesson,deep water,the rattrap,indigo,poets and pancakes,the interview,going places,my mother at sixty six,keeping quiet,a thing of beauty,a roadside stand,aunt Jennifer tiger,third level,tiger king,journey to the end of earth,the enemy,on the face of it,memories of childhood"
boardcomp12="revision of python,working with functions,file handling,stacks,SQL,networking "
boardhindi12="""गजानन माधव मुक्तिबोध – सहर्ष स्वीकारा है (पूरा पाठ),फ़िराक गोरखपुरी – गज़ल,विष्णु खरे – चार्ली चैप्लिन यानी हम सब (पूरा पाठ),रज़िया सज्जाद ज़हीर – नमक (पूरा पाठ),एन फ्रैंक – डायरी के पन्ने,वर्णित या पठित सामग्री को सुनकर अर्थग्रहण करना, वार्तालाप करना, वाद-विवाद, भाषण, कवितापाठ आदि को सुनकर समझना, मूल्यांकन करना और अभिव्यक्ति के ढंग को समझना,भाषण, सस्वर कविता-पाठ, वार्तालाप और उसकी औपचारिकता, कार्यक्रम-प्रस्तुति, कथा-कहानी अथवा घटना सुनाना, परिचय देना, भावानुकूल संवाद-वाचन,वार्तालाप की दक्षताओं का मूल्यांकन निरंतरता के आधार पर परीक्षा के समय ही होगा। निर्धारित 10 अंकों में से 5 श्रवण (सुनना) कौशल के मूल्यांकन के लिए और 5 वाचन (बोलना) कौशल के मूल्यांकन के
लिए होंगे"""
boardeco12="National Income and Related Aggregates,Money and Banking,Determination of Income and Employment,Government Budget and the Economy,Balance of Payments ,Indian Economic Development,development Experience (1947-90) and Economic Reforms since 1991,Current Challenges facing Indian Economy,Development Experience of India – A Comparison with Neighbours "
boardbst12="Nature and Significance of Management,Principles of Management,Business Environment,Planning,Organising,Staffing,Directing,Controlling,Business Finance and Marketing,Financial Management,Financial Markets,Marketing Management,Consumer Protection "
boardacct12="Accounting for Partnership Firms,Financial Statement Analysis,Analysis of Financial Statements,Cash Flow Statement"
boardbio12="reproduction in organisms, sexual reproduction in plants, human reproduction, reproductive health, principles of inheritance and variation, molecular basis of inheritance, evolution,human health and disease, enhancement in food reproduction, microbes in human welfare, biotechnology and it's applications, organisms and populations, ecosystem, biodiversity and conservation, environmental issues"
#program starts:-
file = open("key.txt", "a+")
while True:
    a = check(file)
    if a:
        print("""
             ,-.      . .     .             .   ,                         
            (   `     | |     |             |\ /|                         
             `-.  . . | | ,-: |-. . . ,-.   | V | ,-: ;-. ,-: ,-: ,-. ;-. 
            .   ) | | | | | | | | | | `-.   |   | | | | | | | | | |-' |   
             `-'  `-| ' ' `-` `-' `-` `-'   '   ' `-` ' ' `-` `-| `-' '   
                  `-'                                         `-'         
                 
        """)
        print("""Enter command/number: RESET(1)\\DAYPLAN(2)\\SAVEBACKUP(3)\\LOADBACKUP(4)\\SHOWLOG(5)\\ EXIT(6)""") 
        c = input()
        if c=="DAYPLAN" or c == "2":      #DAYPLAN 
            file.seek(0)
            for i in file:
                pass
            if i.strip() == "no":
                x = input("""Today's date? (DD\\MM\\20YY) [Example:-18\\08\\2022],
[please be carefull of the slashes used]""")
                file.seek(0)
                yyy =file.readlines()[0]
                yy = yyy.strip()
                y = int(yy)
                file2 = open("dayplan.txt", "w")
                file2.write(x+ "\n")
                aa= recommendation()
                print("Recommended chapters you should do per day:", aa)
                for i in range(y):
                    line = 2*(i) + 1
                    file.seek(0)
                    zz = file.readlines()[line]
                    z = zz.strip()
                    print("Whats your today's aim in", z, "? (seperate with commas)")
                    a = input()
                    file2.write(z+ "\n")
                    file2.write(a+ "\n")
                file2.close()
                file.write("yes \n")
                file.close()
                break
            elif i.strip() == "yes":        #DAYLOG
                x = input("""Today's Date? (DD\\MM\\20YY),[Example:-18\\08\\2022],
[please be carefull of the slashes used]""")
                file2 = open("dayplan.txt", "r")
                yy = file2.readlines()[0]
                y = yy.strip()
                if x == y:
                    print("Commands available: DONE or 1, EDIT or 2, EXIT or 3")
                    z = input("Enter your command: ")
                    if z == "EDIT" or z=="2":      #EDIT
                        file.write("no \n")
                        file2.close()
                    elif z== "EXIT" or z== "3":
                        file2.close()
                        break
                    elif z == "DONE" or z == "1":     #DONE
                        file3 = open("DayLog.txt", "a+")
                        file2.seek(0)
                        file.seek(0)
                        zzz = file.readlines()[0]
                        zz= zzz.strip()
                        z = int(zz)
                        aa = file2.readlines()[0]
                        a= aa.strip()
                        file3.write(a+ "\n")
                        c=0
                        for i in range(z):
                            line = 2*(i) + 1
                            file.seek(0)
                            yy = file.readlines()[line]
                            y=yy.strip()
                            print("what chapter did u complete in", y, "? (seperate in commas)")
                            x = input()
                            file3.write(y+ "\n")
                            file3.write(x+ "\n")
                            cc=1
                            if x != "":
                                for j in x:
                                    if j == ",":
                                        cc = cc+ 1
                            else:
                                cc = 0
                            c = c+ cc
                        d=0
                        for i in range(z):
                            line = 2*(i+1)
                            file2.seek(0)
                            bb = file2.readlines()[line]
                            b = bb.strip()
                            dd=1
                            if b!= "":
                                for j in b:
                                    if j == ",":
                                        dd = dd+1
                            else:
                                dd=0
                            d = d+ dd
                        e = (c/d)*100
                        percentage1 = round(e,2)
                        file4 = open("key2.txt","a+")
                        f = check(file4)
                        file3.write("percentage of todays work done: "+ str(percentage1)+ "\n")
                        if f:
                            file4.seek(0)
                            xxx = file4.readlines()[-1]
                            xx = xxx.strip()
                            x =int(xx)
                            line = (2*(z+1))+((2*z + 3)*(x-1))
                            file3.seek(0)
                            lll = file3.readlines()[line]
                            ll = lll.strip()
                            l = float(ll)
                            f=0
                            for i in range(z):
                                line = 2*(i+1)
                                file.seek(0)
                                xx = file.readlines()[line]
                                xxx = xx.strip()
                                file5 = open(xxx, "r")
                                y = file5.read()
                                ff=1
                                for i in y:
                                    if i == ",":
                                        ff = ff+1
                                f = f+ff
                            g = (c/f)*100
                            percentage2 = l+ round(g,2)
                            h = x + 1
                            file4.write(str(h)+ "\n")
                            file3.write(str(percentage2)+ "\n")
                        else:
                            f=0
                            for i in range(z):
                                line = 2*(i+1)
                                file.seek(0)
                                xx = file.readlines()[line]
                                x = xx.strip()
                                file5 = open(x, "r")
                                y = file5.read()
                                ff=1
                                for i in y:
                                    if i == ",":
                                        ff = ff+1
                                f = f+ff
                                file5.close()
                            g = (c/f)*100
                            percentage2 = round(g,2)
                            file4.write("1" + "\n")
                            file3.write(str(percentage2)+ "\n")
                        file3.close()
                        file4.close()
                        file2.close()
                        file.write("no \n")
                        break
                    else:
                        file2.close()
                        print("error")
                else:
                    file.write("no \n")
                    print("New date detected, old date's dayplan was not done, returning back")
                    file2.close()
            else:
                print("error")
        elif c =="RESET" or c == "1":   #RESET
            print("ARE YOU SURE YOU WANNA DELTE ALL DATA? yes or no")
            d = input()
            if d == "yes":
                print("Deleting all data!")
                file.close()
                file = open("key.txt","w")
                file2=open("dayplan.txt","w")
                file2.close()
                file3 = open("DayLog.txt","w")
                file3.close()
                file4 = open("key2.txt","w")
                file4.close()
                print("All data has been deleted.")
                break
        elif c=="SAVEBACKUP" or c == "3":   #SAVEBACKUP
            print("backing up all file data...")
            backupfile = open("Backup.txt","w")
            x= str(linecounter(file))
            file2=open("dayplan.txt","r")
            x= x+" "+ str(linecounter(file2))
            file3 = open("DayLog.txt","r")
            x=x+" "+str(linecounter(file3))
            file4 = open("key2.txt","r")
            x=x+" "+str(linecounter(file4)) + "\n"
            backupfile.write(x)
            file.seek(0)
            file2.seek(0)
            file3.seek(0)
            file4.seek(0)
            y = file.read() 
            backupfile.write(y)
            y = file2.read() 
            backupfile.write(y)
            y = file3.read() 
            backupfile.write(y)
            y = file4.read() 
            backupfile.write(y)
            file2.close()
            file3.close()
            file4.close()
            backupfile.close()
            print("DONE")
        elif c=="LOADBACKUP" or c == "4":
            print("""Are you sure you want to restore the backup, it will make you
lose your current data""")
            d=input("yes/no")
            if d=="yes":
                print("Restoring Backup...")
                backupfile = open("Backup.txt","r")
                line1 = backupfile.readlines()[0]
                theline = line1.split()
                filel = int(theline[0])
                file2l = int(theline[1])
                file3l = int(theline[2])
                file4l = int(theline[3])
                file.close()
                file= open("key.txt", "w")
                file2= open("dayplan.txt","w")
                file3 = open("DayLog.txt","w")
                file4 = open("key2.txt","w")
                for i in range(1,filel+1):
                    backupfile.seek(0)
                    data = backupfile.readlines()[i]
                    file.write(data.strip() + "\n")
                for i in range(filel+1,filel+file2l+1):
                    backupfile.seek(0)
                    data = backupfile.readlines()[i]
                    file2.write(data.strip() + "\n")
                for i in range(filel+file2l+1,filel+file2l+file3l+1):
                    backupfile.seek(0)
                    data = backupfile.readlines()[i]
                    file3.write(data.strip() + "\n")
                filelines=filel+file2l+file3l+file4l+1
                for i in range(filel+file2l+file3l+1,filelines):
                    backupfile.seek(0)
                    data = backupfile.readlines()[i]
                    file4.write(data.strip() + "\n")
                print("Restore Completed Successfully")
                file2.close()
                file3.close()
                file4.close()
                break
        elif c== "EXIT" or c == "6":
            break
        elif c== "SHOWLOG" or c == "5":
            file3 = open("DayLog.txt","r")
            file4 = open("key2.txt","r")
            y = file3.readlines()
            file.seek(0)
            z= file.readlines()[0]
            file4.seek(0)
            xxx = file4.readlines()[-1]
            xx = xxx.strip()
            x =int(xx)
            ae=[]
            for i in range(x+1):
                ae.append((2*(int(z)+1))+((2*int(z) + 3)*(i-1)))
            for i in range(len(y)):
                if i in ae:
                    print("Percentage of whole syllabus done", y[i].strip())
                else:
                    print(y[i].strip())
    else:  #program setup
        print("""




                    ,   .     .                     ,---.     
                    | . |     |                       |       
                    | ) ) ,-. | ,-. ,-. ;-.-. ,-.     |   ,-. 
                    |/|/  |-' | |   | | | | | |-'     |   | | 
                    ' '   `-' ' `-' `-' ' ' ' `-'     '   `-'                                               
        """)
        print("""
             ,-.      . .     .             .   ,                         
            (   `     | |     |             |\ /|                         
             `-.  . . | | ,-: |-. . . ,-.   | V | ,-: ;-. ,-: ,-: ,-. ;-. 
            .   ) | | | | | | | | | | `-.   |   | | | | | | | | | |-' |   
             `-'  `-| ' ' `-` `-' `-` `-'   '   ' `-` ' ' `-` `-| `-' '   
                  `-'                                         `-'         
                 
        """)
        print("How do you want to start?")
        print("1. By selecting a available syllabus in this program")
        print("2. By entering the location of the text file of the syllabus")
        print("3. By entering the syllabus")
        fil = open("Backup.txt","a+")
        checking = check(fil)
        if checking == True:
            print("4. By Loading Backup")
            print("5. Exit")
            checker = 0
            n = int(input("Enter your option (1/2/3/4/5) - "))
        else:
            print("4. Exit")
            checker = 1
            n = int(input("Enter your option (1/2/3/4) - "))
        fil.close()
        if n == 2:
            x = int(input("Total Number of subjects?: "))
            file.write(str(x) +"\n")
            for i in range(1,x+1,1):
                print("Enter subject", i ,"name?")
                z = input()
                print("File Location of", z ,"syllabus?(example -> C:\\folder\\syllabus)")
                y = input()
                file.write(z +"\n")
                file.write(y +"\n")
            if x == "0":
                print("Error")
            else:
                file.write("no \n")
        elif n == 3:
            x = int(input("Total Number of subjects?: "))
            drive = input("""Enter the folder location to save the file in (Ex:- E:\\folder)
                          (Make sure the folder exists)""")
            file.write(str(x) +"\n")
            for i in range(1,x+1,1):
                print("Enter subject", i ,"name?")
                z = input()
                c=0
                d=1
                e = ""
                while c==0:
                    print("Enter chapter", d, "of ", z, ":-")
                    y = input()
                    d = d + 1
                    c = int(input("If more chapters enter 0, else enter 1"))
                    e = e + y + ","
                f = drive + "\\"+ z + ".txt"
                file5=open(f, "w")
                file5.write(e)
                file5.close()
                file.write(z + "\n")
                file.write(f + "\n")
            if x == "0":
                print("Error")
            else:
                file.write("no \n")
        elif n == 1:
            print("Here are the available options:- ")
            print("1. CBSE Boards Syllabus")
            print("2. EXIT")
            k = int(input("Enter your option (1\\2): "))
            if k == 1:
                print("1 option is available:-")
                print("1. Class 12th Boards")
                print("2. EXIT")
                kk=int(input("Enter your option (1\\2): "))
                if kk == 1:
                    print("Options available:-")
                    print("1. PCM(stream)")
                    print("2. PCB(stream)")
                    print("3. Commerce(stream)")
                    print("4. EXIT")
                    kkk = int(input("Enter your option (1\\2\\3\\4)"))
                    if kkk == 1:
                        print("Options available:-")
                        print("1. Computer Science(additional subject)")
                        print("2. Economics(additional subject)")
                        print("3. Hindi(additional subject)")
                        print("4. EXIT")
                        kkkk = int(input("Enter your option (1\\2\\3\\4)"))
                        if kkkk == 1 or kkkk == 2 or kkkk == 3:
                            file.write("5"+"\n")
                            file5 = open("boardphy12.txt","w")
                            file5.write(boardphy12)
                            file5.close()
                            file5 = open("boardmaths12.txt","w")
                            file5.write(boardmaths12)
                            file5.close()
                            file5 = open("boardchem12.txt","w")
                            file5.write(boardchem12)
                            file5.close()
                            file5 = open("boardeng12.txt","w")
                            file5.write(boardeng12)
                            file5.close()
                            file.write("Physics" + "\n")
                            file.write("boardphy12.txt" + "\n")
                            file.write("Maths" + "\n")
                            file.write("boardmaths12.txt" + "\n")
                            file.write("Chemistry" + "\n")
                            file.write("boardchem12.txt" + "\n")
                            file.write("English" + "\n")
                            file.write("boardeng12.txt" + "\n")
                            if kkkk == 1:
                                file5 = open("boardcomp12.txt","w")
                                file5.write(boardcomp12)
                                file5.close()
                                file.write("Computer Science" + "\n")
                                file.write("boardcomp12.txt" + "\n")
                            elif kkkk == 2:
                                file5 = open("boardeco12.txt","w")
                                file5.write(boardeco12)
                                file5.close()
                                file.write("Economics" + "\n")
                                file.write("boardeco12.txt" + "\n")
                            else:
                                file5 = open("boardhindi12.txt","w")
                                file5.write(boardhindi12)
                                file5.close()
                                file.write("Hindi" + "\n")
                                file.write("boardhindi12.txt" + "\n")
                            file.write("no \n")
                        elif kkkk==4:
                            break
                        else:
                            print("Error")
                    elif kkk==2:
                        print("options available:-")
                        print("1. Computer Science(Additional subject)")
                        print("2. Economics(Additional subject)")
                        print("3. Hindi(Additional subject)")
                        print("4. Maths(Additional subject)")
                        print("5. EXIT(Additional subject)")
                        kkkk = int(input("Enter your option (1\\2\\3\\4\\5)"))
                        if kkkk == 1 or kkkk == 2 or kkkk == 3 or kkkk == 4:
                            file.write("5"+"\n")
                            file5 = open("boardphy12.txt","w")
                            file5.write(boardphy12)
                            file5.close()
                            file5 = open("boardbio12.txt","w")
                            file5.write(boardbio12)
                            file5.close()
                            file5 = open("boardchem12.txt","w")
                            file5.write(boardchem12)
                            file5.close()
                            file5 = open("boardeng12.txt","w")
                            file5.write(boardeng12)
                            file5.close()
                            file.write("Physics" + "\n")
                            file.write("boardphy12.txt" + "\n")
                            file.write("Biology" + "\n")
                            file.write("boardbio12.txt" + "\n")
                            file.write("Chemistry" + "\n")
                            file.write("boardchem12.txt" + "\n")
                            file.write("English" + "\n")
                            file.write("boardeng12.txt" + "\n")
                            if kkkk == 1:
                                file5 = open("boardcomp12.txt","w")
                                file5.write(boardcomp12)
                                file5.close()
                                file.write("Computer Science" + "\n")
                                file.write("boardcomp12.txt" + "\n")
                            elif kkkk == 2:
                                file5 = open("boardeco12.txt","w")
                                file5.write(boardeco12)
                                file5.close()
                                file.write("Economics" + "\n")
                                file.write("boardeco12.txt" + "\n")
                            elif kkkk == 3:
                                file5 = open("boardhindi12.txt","w")
                                file5.write(boardhindi12)
                                file5.close()
                                file.write("Hindi" + "\n")
                                file.write("boardhindi12.txt" + "\n")
                            else:
                                file5 = open("boardmaths12.txt","w")
                                file5.write(boardmaths12)
                                file5.close()
                                file.write("Maths" + "\n")
                                file.write("boardmaths12.txt" + "\n")
                            file.write("no \n")
                        elif kkkk==5:
                            break
                        else:
                            print("Error")
                    elif kkk == 3:
                        print(" Options available:-")
                        print("1. Computer Science(Additional subject)")
                        print("2. Maths(Additional subject)")
                        print("3. Hindi(Additional subject)")
                        print("4. EXIT")
                        kkkk = int(input("Enter your option (1\\2\\3\\4)"))
                        if kkkk == 1 or kkkk == 2 or kkkk == 3:
                            file.write("5"+"\n")
                            file5 = open("boardbst12.txt","w")
                            file5.write(boardbst12)
                            file5.close()
                            file5 = open("boardeco12.txt","w")
                            file5.write(boardeco12)
                            file5.close()
                            file5 = open("boardacct12.txt","w")
                            file5.write(boardacct12)
                            file5.close()
                            file5 = open("boardeng12.txt","w")
                            file5.write(boardeng12)
                            file5.close()
                            file.write("Business studies" + "\n")
                            file.write("boardbst12.txt" + "\n")
                            file.write("Economics" + "\n")
                            file.write("boardeco12.txt" + "\n")
                            file.write("Accountancy" + "\n")
                            file.write("boardacct12.txt" + "\n")
                            file.write("English" + "\n")
                            file.write("boardeng12.txt" + "\n")
                            if kkkk == 1:
                                file5 = open("boardcomp12.txt","w")
                                file5.write(boardcomp12)
                                file5.close()
                                file.write("Computer Science" + "\n")
                                file.write("boardcomp12.txt" + "\n")
                            elif kkkk == 2:
                                file5 = open("boardmaths12.txt","w")
                                file5.write(boardmaths12)
                                file5.close()
                                file.write("Maths" + "\n")
                                file.write("boardmaths12.txt" + "\n")
                            else:
                                file5 = open("boardhindi12.txt","w")
                                file5.write(boardhindi12)
                                file5.close()
                                file.write("Hindi" + "\n")
                                file.write("boardhindi12.txt" + "\n")
                            file.write("no \n")
                        elif kkkk==4:
                            break
                        else:
                            print("Error")
                    elif kkk==4:
                        break
                    else:
                        print("Error")
                elif kk==2:
                    break
                else:
                    print("Error")
            elif k==2:
                break
            else:
                print("Error")
        elif (n == 4 and checker == 0):
            print("""Are you sure you want to restore the backup, it will make you
lose your current data""")
            d=input("yes/no")
            if d=="yes":
                print("Restoring Backup...")
                backupfile = open("Backup.txt","r")
                line1 = backupfile.readlines()[0]
                theline = line1.split()
                filel = int(theline[0])
                file2l = int(theline[1])
                file3l = int(theline[2])
                file4l = int(theline[3])
                file.close()
                file= open("key.txt", "w")
                file2= open("dayplan.txt","w")
                file3 = open("DayLog.txt","w")
                file4 = open("key2.txt","w")
                for i in range(1,filel+1):
                    backupfile.seek(0)
                    data = backupfile.readlines()[i]
                    file.write(data.strip() + "\n")
                for i in range(filel+1,filel+file2l+1):
                    backupfile.seek(0)
                    data = backupfile.readlines()[i]
                    file2.write(data.strip() + "\n")
                for i in range(filel+file2l+1,filel+file2l+file3l+1):
                    backupfile.seek(0)
                    data = backupfile.readlines()[i]
                    file3.write(data.strip() + "\n")
                filelines=filel+file2l+file3l+file4l+1
                for i in range(filel+file2l+file3l+1,filelines):
                    backupfile.seek(0)
                    data = backupfile.readlines()[i]
                    file4.write(data.strip() + "\n")
                print("Restore Completed Successfully, Please Restart")
                file2.close()
                file3.close()
                file4.close()
                break
        elif (n==4 and checker == 1) or (n==5 and checker == 0):
            break
        else:
            print("Error") 
file.close()
