# -*- coding: utf-8 -*-
"""
Created on Sun Feb 28 14:22:28 2021

@author: gabri
"""


# -*- coding: utf-8 -*-
"""
Created on Tue Sep 22 06:28:48 2020

@author: gabri
"""


import os
import shutil 
import numpy as np


directory = 'D:Mortgage Project/Ginnie/CMO Files'

#d2 = 'D:Ginnie/CMO Files/Not Used Now'

#for filename in os.listdir(directory):
 #   if filename.endswith("O-@FDS.txt"):
  #      shutil.move(directory + "/" + filename, d2 + "/" + filename)
#          print( filename) 
#      continue
 #   else:
  #  continue
CUSIP = ""
OrigFace = ""
Name = ""
Group = ""



ofile = open(directory + "/" + "AlltheCMOse.txt", "w")  
for filename in os.listdir(directory):
    if filename.endswith(".txt") and filename.startswith("GNMA"):
        f = open(directory + "/" + filename, 'r')
        for line in f:
            
#            if len(line) > 80:
 #               if  line[16] == "M" or line[16] == "X" :
  
                CUSIP = ""
                OrigFace = ""
                Name = ""
                Group = ""

                Correctline = " ".join(line.split())
                lst = Correctline.split(" ")
                
                filename = filename.upper()
                filename = filename.replace('-@FDS.TXT','')
                filename = filename.replace('GNMA-','GNR ')
         #       print(filename)
        #        print( filename[:-3] + str( int(filename[-3:]))   )
          #      filename = filename[:-3] + str( int(filename[-3:])) 
                if len(lst) > 6  :
                    CUSIP = lst[0]                 
                    OrigFace = lst[6]                 
                    Name = lst[1]         
                    if len(lst) > 11  :
                       Group = lst[11]                 

 #                   CUSIP = line[0:9]
  #                  OrigFace = line[60:78]
                    #Group = line[109:112]
                    ofile.write(CUSIP +  ", " + Name +  ", " + OrigFace  + ", "  + Group + ", " + filename + "\n")
#                print(line)

        f.close()

print("done")
ofile.close()


#some of the CMO files just have difference spacing.  Using split will get messed up for CMOs
#About 35 post 2010 files, everything before 2000, and a few inbetween