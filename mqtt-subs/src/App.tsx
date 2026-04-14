import { useEffect, useState } from 'react';
import { useMqtt } from './hooks/mqtt';

export default function App() {
  const BROKER_URL = 'ws://10.34.100.103:9001';
  const TOPIC = 'chat/ruangan';

  const { connectStatus, payload } = useMqtt(BROKER_URL, TOPIC);
  const [messages, setMessages] = useState<string[]>([]);

  useEffect(() => {
    if (payload && (Object.keys(payload).length > 0)) {
      // eslint-disable-next-line react-hooks/set-state-in-effect
      setMessages(prev => [
        ...prev,
        (payload) ? JSON.stringify(payload) : ""
      ])
    }
  }, [payload]);

  return (
    <div style={{ padding: '2rem', fontFamily: 'sans-serif' }}>
      <h2>MQTT WebSocket Dashboard</h2>

      <div style={{ marginBottom: '1rem' }}>
        <strong>Status: </strong>
        <span style={{
          color: connectStatus === 'Connected' ? 'green' : 'orange',
          fontWeight: 'bold'
        }}>
          {connectStatus}
        </span>
      </div>

      <div style={{ background: '#f4f4f4', padding: '1rem', borderRadius: '8px', marginBottom: '1rem' }}>
        <h3>Messages (Topic: {TOPIC})</h3>
        <div>
          {messages.map((msg, i) => (
            <div style={{ borderBottomWidth: 2, borderColor: "black", paddingBottom: 6 }}>
              <pre>{msg}</pre>
              <p>Parsed</p>
              <div>
                <p style={{ fontSize: 14 }}>Pengirim: {JSON.parse(messages?.[i])["pengirim"]}</p>
                <p style={{ fontSize: 14 }}>Pesan: {JSON.parse(messages?.[i])["pesan"]}</p>
                <p style={{ fontSize: 14 }}>Waktu: {JSON.parse(messages?.[i])["waktu"]}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}