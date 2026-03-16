#!/usr/bin/env python3
"""Minimal SMTP client from scratch."""
import socket,argparse,ssl
def smtp_send(server,port,from_addr,to_addr,subject,body,use_tls=False):
    sock=socket.socket();sock.connect((server,port))
    def recv(): return sock.recv(4096).decode()
    def send(cmd): sock.send(f"{cmd}\r\n".encode());return recv()
    print(recv());print(send(f"EHLO client"))
    if use_tls:
        print(send("STARTTLS"));ctx=ssl.create_default_context();sock=ctx.wrap_socket(sock,server_hostname=server)
        def recv(): return sock.recv(4096).decode()
        def send(cmd): sock.send(f"{cmd}\r\n".encode());return recv()
        print(send("EHLO client"))
    print(send(f"MAIL FROM:<{from_addr}>"));print(send(f"RCPT TO:<{to_addr}>"));print(send("DATA"))
    msg=f"From: {from_addr}\r\nTo: {to_addr}\r\nSubject: {subject}\r\n\r\n{body}\r\n."
    print(send(msg));print(send("QUIT"));sock.close()
def main():
    p=argparse.ArgumentParser();p.add_argument("--server",default="localhost");p.add_argument("--port",type=int,default=25)
    p.add_argument("--from",dest="from_addr",required=True);p.add_argument("--to",required=True)
    p.add_argument("--subject",default="Test");p.add_argument("--body",default="Hello");p.add_argument("--tls",action="store_true")
    a=p.parse_args();smtp_send(a.server,a.port,a.from_addr,a.to,a.subject,a.body,a.tls)
if __name__=="__main__": main()
