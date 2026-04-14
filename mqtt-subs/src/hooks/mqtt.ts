import { useState, useEffect, useRef } from 'react';
import mqtt from 'mqtt';

export const useMqtt = (brokerUrl: string, topic: string) => {
  const [client, setClient] = useState<unknown>(null);
  const [connectStatus, setConnectStatus] = useState('Connecting...');
  const [payload, setPayload] = useState({});
  
  // Menggunakan useRef agar kita tidak membuat koneksi baru setiap kali render
  const isConnected = useRef(false);

  useEffect(() => {
    if (isConnected.current) return;

    // Inisialisasi koneksi
    const mqttClient = mqtt.connect(brokerUrl);
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setClient(mqttClient);

    mqttClient.on('connect', () => {
      setConnectStatus('Connected');
      isConnected.current = true;
      
      // Subscribe ke topik setelah sukses connect
      mqttClient.subscribe(topic, (err) => {
        if (err) {
          console.error('Subscription error:', err);
        } else {
          console.log(`Berhasil subscribe ke topik: ${topic}`);
        }
      });
    });

    mqttClient.on('error', (err) => {
      setConnectStatus('Error');
      console.error('Connection error:', err);
      mqttClient.end();
    });

    mqttClient.on('reconnect', () => {
      setConnectStatus('Reconnecting...');
    });

    // Listener untuk menerima pesan
    mqttClient.on('message', (receivedTopic, message) => {
      if (receivedTopic === topic) {
        try {
          // Asumsi payload berupa JSON. Sesuaikan jika kirim plain string.
          const parsedMessage = JSON.parse(message.toString());
          setPayload(parsedMessage);
        // eslint-disable-next-line @typescript-eslint/no-unused-vars
        } catch (error) {
          setPayload({ rawText: message.toString() });
        }
      }
    });

    // Cleanup function: Putus koneksi saat komponen unmount
    return () => {
      if (mqttClient) {
        mqttClient.end();
        isConnected.current = false;
      }
    };
  }, [brokerUrl, topic]);

  return { client, connectStatus, payload };
};