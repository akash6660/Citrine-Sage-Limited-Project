import { useState } from "react";

function Chat() {
  const [q, setQ] = useState("");
  const [a, setA] = useState("");

  const ask = async () => {
    const res = await fetch("http://localhost:8000/ask", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({question: q})
    });
    const data = await res.json();
    setA(data.answer);
  };

  return (
    <>
      <h2>Student Question</h2>
      <input value={q} onChange={e=>setQ(e.target.value)} />
      <button onClick={ask}>Ask</button>
      <p><b>Teacher:</b> {a}</p>
    </>
  );
}

export default Chat;
