from pymavlink import mavutil

Port = "/dev/ttyAMA0"
Baud = 921600

print(f"Serial port: {Port}")
print(f"Baud rate: {Baud}")

connection = mavutil.mavlink_connection(Port, baud = Baud)

try:

    heartbeat = connection.wait_heartbeat(timeout = 30)

    if heartbeat is None:
        print("No heartbeat recieved.")
    else:
        print("Heartbeat recieved!")

    while True:
        message = connection.recv_match(type = "HEARTBEAT", blocking = True, timeout = 5)

        if message is None:
            print("No heartbeat recieved in 5 seconds.")
            continue

        print("System ID:", connection.target_system)

        print("Component ID:", connection.target_component)

        print("Flight mode:", mavutil.mode_string_v10(message))


except KeyboardInterrupt:
    print("\nProgram stopped.")

finally:
    connection.close()
    print("Connection closed.")
