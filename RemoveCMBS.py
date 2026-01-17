# -*- coding: utf-8 -*-
"""
Created on Fri Nov 20 12:42:17 2020

@author: gabri
"""



#This removes the CMBS files from the monthy CMO file down load.  Should be run before we put together the Speeds for CMOs



import os
import numpy as np
import shutil


directory = 'D:Mortgage Project/Ginnie/CMO Files'


CMBS = ["PL","PN","LM","LS","RX","CL","CS","PLC","CLC"]
bCMBS = False


for filename in os.listdir(directory):
    if filename.endswith(".txt") and filename.startswith("GNMA-2025"):
        f = open(directory + "/" + filename, 'r')

        bCMBS = False
        for line in f:
                Correctline = " ".join(line.split())
                lst = Correctline.split(" ")
                if(len(lst) > 3 ):
                    if lst[2] in CMBS: 
                        bCMBS = True
        f.close()
        if bCMBS :
            shutil.move(directory + "/" + filename, directory + "/CMBS/" + filename)

print("done")

