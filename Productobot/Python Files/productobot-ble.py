import asyncio
import socket
from bleak import BleakClient

address = "FAD0B9A0-2DD0-8435-B5DE-BD993841F7DA"

CHAR_UUID = "6e400003-b5a3-f393-e0a9-e50e24dcca9e"

# Where TouchDesigner is listening (this same computer, port 7000)
TD_IP = "127.0.0.1"
TD_PORT = 7000
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def handle_data(sender, data):
    text = data.decode("utf-8", errors="replace")
    print(f"Received: {text}")
    sock.sendto(text.encode("utf-8"), (TD_IP, TD_PORT))

async def main():
    async with BleakClient(address) as client:
        print("Connected:", client.is_connected)

        notifiable = []
        for service in client.services:
            print(f"\nService: {service.uuid}")
            for char in service.characteristics:
                print(f"  Characteristic: {char.uuid}")
                print(f"    Properties: {char.properties}")
                if "notify" in char.properties or "indicate" in char.properties:
                    notifiable.append(char.uuid)

        if not notifiable:
            print("\nNo characteristic supports notify or indicate. Stopping.")
            return

        target = CHAR_UUID or notifiable[0]
        print(f"\nListening to characteristic: {target}")

        await client.start_notify(target, handle_data)
        print("Listening... press Ctrl + C to stop.")
        try:
            while True:
                await asyncio.sleep(1)
        finally:
            await client.stop_notify(target)

asyncio.run(main())