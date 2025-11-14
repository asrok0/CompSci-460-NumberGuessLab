# Number Guess Server V1
# Version 1: Basic guess game that supports handshake
# Author: Jiazhen Zhou
# Created: 9/25/2025

# Version 2: Support the number guess game that allows one continue till succeed
# Author: Aaron Srok
# Created: 9/28/2025

from socket import *
from _thread import *
from random import randint

def numberGuessThread(connectSocket):
	print('Starting the thread for the number guess game')
	
	clientRequest = connectSocket.recv(1024).decode().strip()
	print("Initial request: ", clientRequest)

	requestCommand = clientRequest.split(' ')[0].strip()
	
	if requestCommand == 'PlayGame':
		userName = clientRequest.split(' ')[1].strip()
		welcomeMessage = f'Welcome {userName}! Please input a guess that is between 1 and 100: '
		connectSocket.send(welcomeMessage.encode())

		secretNumber = randint(1, 100)
		print(f"[DEBUG] Secret number for {userName}: {secretNumber}")

		while True:
			clientRequest = connectSocket.recv(1024).decode().strip()
			if not clientRequest:
				break
			requestCommand = clientRequest.split(' ')[0].strip()

			if requestCommand == 'Guess':
				try:
					guessNumber = int(clientRequest.split(' ')[1].strip())
				except:
					connectSocket.send("Invalid guess. Please enter a number.".encode())
					continue

				if guessNumber < secretNumber:
					response = "Hint: Your guess is too low."
				elif guessNumber > secretNumber:
					response = "Hint: Your guess is too high."
				else:
					response = f"Correct! {guessNumber} is the right number."
					connectSocket.send(response.encode())
					break

				connectSocket.send(response.encode())

	connectSocket.close()
	print("Closed connection with a client")

def serverMain():
	serverPort = 12345
	serverSocket = socket(AF_INET, SOCK_STREAM)
	serverSocket.bind(("", serverPort))
	serverSocket.listen(5)
	print("The number guess game server is ready!")
	
	while True:
		connectSocket, addr = serverSocket.accept()
		print(f"Connection from {addr}")
		start_new_thread(numberGuessThread, (connectSocket,))

serverMain()
