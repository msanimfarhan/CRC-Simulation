


def sender(message, generator):
    # Convert strings to lists of integers (0 or 1)
    msg=[]

    for i in message:
        msg.append(int(i))

    gen=[]

    for i in generator:
        gen.append(int(i))

    msg_extended = msg.copy()
# Copy message and add zeros at the end (degree of generator - 1)
    for i in range(len(gen) -1):
        msg_extended.append(0)
# Do the division (XOR)
    for i in range(len(message)):
        if msg_extended[i] ==1:
            for j in range(len(gen)):
                msg_extended[i+j] =  msg_extended[i+j] ^ gen[j]  
    

    # Get the remainder (last len(gen)-1 bits)
    remainder =[]

    for i in range(len(gen)-1):
        remainder.append(msg_extended[len(message) + i])               

    transmitted = message
    for i in remainder:
        transmitted+=str(i)

    print("Message (M):", message)
    print("Generator (G):", generator)
    print("CRC Remainder:", end=" ")
    for bit in remainder:
        print(bit, end="")
    print()
    print("Transmitted Frame:", transmitted)

    return transmitted


def receiver(received, generator):
    # Convert strings to lists of integers (0 or 1)
    rec = []
    for b in received:
        rec.append(int(b))

    gen = []
    for b in generator:
        gen.append(int(b))

    # Do the division (XOR)
    for i in range(len(received) - len(gen) + 1):
        if rec[i] == 1:
            for j in range(len(gen)):
                rec[i + j] = rec[i + j] ^ gen[j]

    # Check remainder (if all zeros, no error)
    error = False
    for bit in rec[-(len(gen) - 1):]:
        if bit != 0:
            error = True
            break

    print("Received Frame:", received)
    if error:
        print("Result: Error detected in transmission!")
    else:
        print("Result: No error detected, data is valid.")



message = input("Enter the message (binary): ")
generator = input("Enter the generator (binary): ")

transmitted = sender(message, generator)

print()
received = input("Enter the received frame (or press Enter to use same): ")
if received == "":
    received = transmitted

receiver(received, generator)



