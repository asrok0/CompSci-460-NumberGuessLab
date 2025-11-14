# Client program for the number guess game
# Version 1: Basic guess game that supports handshake
# Author: Jiazhen Zhou
# Created: 9/25/2025

# Version 2: Support the number guess game that allows one continue till succeed
# Author: Aaron Srok
# Date: 9/28/2025

from socket import *

def ClientMain():
	serverIP = 'localhost'
	serverPort = 12345

	while True:
		clientSocket = socket(AF_INET, SOCK_STREAM)
		clientSocket.connect((serverIP, serverPort))

		userName = input('What is the user name? ')
		if userName.lower() == "quit":
			print("Exiting game client.")
			clientSocket.close()
			break

		playGameMessage = "PlayGame " + userName + "\n"
		clientSocket.send(playGameMessage.encode())

		playGameResponse = clientSocket.recv(1024).decode()
		print(playGameResponse + '\n')

		if "Welcome" in playGameResponse:
			gameOn = True
			while gameOn:
				guess = input ("Enter your guess (or type 'quit' to exit): ")

				if guess.lower() == "quit":
					gameOn = False
					break

				guessMessage = "Guess " + guess + "\n"
				clientSocket.send(guessMessage.encode())

				response = clientSocket.recv(1024).decode()
				print(response)

				if "Correct" in response:
					print("Game over! You won!\n")
					gameOn = False
			
		clientSocket.close()

ClientMain()
