import paho.mqtt.client as mqtt

# --- Configuration ---
BROKER = "localhost"
PORT = 1883
TOPIC_CONTROL = "smart_farm/control"

# --- Callbacks ---
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"Connected to MQTT Broker at {BROKER}")
        client.subscribe(TOPIC_CONTROL)
        print(f"Subscribed to topic: {TOPIC_CONTROL}")
    else:
        print(f"Failed to connect, return code {rc}")

def on_message(client, userdata, msg):
    payload = msg.payload.decode().strip().upper()
    
    if payload == "ON":
        print(">>> The pump is ON 🟢")
    elif payload == "OFF":
        print(">>> The pump is OFF 🔴")
    else:
        print(f"Received unknown message: {payload}")

# --- Main logic ---
def main():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message

    try:
        client.connect(BROKER, PORT, 60)
    except Exception as e:
        print(f"Connection failed: {e}")
        return

    # Start the loop
    print(f"Listening for messages on {TOPIC_CONTROL}...")
    client.loop_forever()

if __name__ == "__main__":
    main()
