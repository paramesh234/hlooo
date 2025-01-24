import os
import glob
import datetime
import tabula
#from     PyPDF2 import PdfFileReader

#import shutil
from send2trash import send2trash

rootdir = os.getcwd()
import subprocess

#print('Current working directory')
#print(rootdir)

#with os.scandir(rootdir) as root_dir:
#    for path in root_dir:
#        if path.is_file():
#            print(f"Full Path is: {path} and file name is: {path.name}")
sdt= datetime.datetime.now()
sdt_str=sdt.strftime('%d/%m/%Y %I:%M:%S %p')
print("-------Started @"+ sdt_str + " -------------")

for diry in glob.glob('C:\\UWEXTRACTS\\**\\',recursive=True):
    #print("Changing Directory to: " + diry)
    os.chdir(diry)
    for f in os.listdir():
        if os.path.isfile(f):
        #   print(f)
        #tmpfile=filename.strip()
        #os.rename(filename,filename.strip())
            r=f.replace(" ","")
            t=r.replace("(","")
            p=t.replace(")","")
        #print(r)
            #print("Original file name is:" +f) 
            #print("Renamed file name is: "+r)
        #if ( r!=filename ):
            os.rename(f,p)
        #    #print(r)

#print('Completed Correcting file names')


path='C:\\UWEXTRACTS\\'
files =[f for f in glob.glob(path+"**\\*.pdf",recursive=True)]
#for d in glob.glob('/home/pi/UWExtract/**/*.pdf',recursive=True):
#    os.chdir(d)
#    print("Current Director" + d) 
#    for fs in os.listdir():
#        if os.path.isfile(fs):
#            print(fs)
for f in files:
    if os.path.isfile(f):
        print("Generating Extract for "+ f)
#        input1 = PdfFileReader(open(f, 'rb'))
#        ans=input1.getPage(0).mediaBox
#        x1=ans[0]
#        y1=ans[1]
#        x2=ans[2]
#        y2=ans[3]
        #os.system("java -jar /home/pi/tabula-master/tabula-1.0.3-jar-with-dependencies.jar -p all -l -a 2.126,1.701,840.614,678.614 -o " + f+".csv" + "   "+ f)
        tabula.convert_into(f,f+".csv",pages="all",lattice=True)


files =[fns for fns in glob.glob(path+"**\\*.csv",recursive=True)]
#for d in glob.glob('/home/pi/UWExtract/**',recursive=True):
#    os.chdir(d)
#    print("Current Director" + d) 
#    for fs in os.listdir():
#        if os.path.isfile(fs):
#            print(fs)
for fns in files:
    if os.path.isfile(f):
        rns=fns.replace(".pdf","")
        os.rename(fns,rns)
        #os.rename(fname,fname+fext2)

files =[fnns for fnns in glob.glob(path+"**\\*.pdf",recursive=True)]
#for d in glob.glob('/home/pi/UWExtract/**',recursive=True):
#    os.chdir(d)
#    print("Current Director" + d) 
#    for fs in os.listdir():
#        if os.path.isfile(fs):
#            print(fs)
bl=False
for fnns in files:
    if os.path.isfile(fnns):
        send2trash(fnns)
        print("removed file: "+fnns)
        bl=True
if bl:
    print("Moved the PDF file to Trash")    
    


edt= datetime.datetime.now()
edt_str=edt.strftime('%d/%m/%Y %I:%M:%S %p')

print("-------Ended @"+ edt_str + " -------------")


