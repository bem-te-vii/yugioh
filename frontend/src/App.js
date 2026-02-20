import React, { useState } from 'react';
import { motion } from 'framer-motion';
import axios from 'axios';

function App() {
  const [status, setStatus] = useState("Prepare-se para o Duelo!");
  const [vencida, setVencida] = useState(null);
  const [duelando, setDuelando] = useState(false);
  const [lpJogador, setLpJogador] = useState(8000);
  const [lpInimigo, setLpInimigo] = useState(8000);

  const cartas = {
    atacante: { nome: "Pequena Maga Negra", atk: 2000, def: 1700, img: "pequenamaganegra.jpg" },
    defensor: { nome: "Buztestador", atk: 1800, def: 2000, img: "buztestador.jpg", posicao: "ataque" }
  };

  const iniciarDuelo = async () => {
    setDuelando(true);
    setVencida(null);
    
    try {
      const res = await axios.post('http://localhost:5000/duelar', cartas);
      
      // Espera a animação de impacto acontecer
      setTimeout(() => {
        setStatus(res.data.mensagem);
        setVencida(res.data.perdedor);
        setDuelando(false);

        // Atualiza os Life Points
        if (res.data.perdedor === "defensor") {
          setLpInimigo(prev => prev - res.data.dano_lp);
        } else if (res.data.perdedor === "atacante") {
          setLpJogador(prev => prev - res.data.dano_lp);
        }
      }, 1000);
    } catch (error) {
      setStatus("Erro ao conectar com a Arena!");
      setDuelando(false);
    }
  };

  return (
    <div style={{ textAlign: 'center', background: '#1a1a1a', color: 'white', height: '100vh', fontFamily: 'Arial' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', padding: '20px', fontSize: '24px', fontWeight: 'bold' }}>
        <div style={{ color: '#ff4d4d' }}>VOCÊ: {lpJogador} LP</div>
        <div style={{ color: '#4da6ff' }}>INIMIGO: {lpInimigo} LP</div>
      </div>

      <h1>Yu-Gi-Oh! Arena</h1>
      <button 
        onClick={iniciarDuelo} 
        disabled={duelando}
        style={{ padding: '15px 30px', fontSize: '18px', cursor: 'pointer', background: '#e67e22', border: 'none', color: 'white', borderRadius: '5px' }}
      >
        {duelando ? "LUTANDO..." : "ATACAR!"}
      </button>
      
      <h3 style={{ margin: '20px' }}>{status}</h3>

      <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '50px', marginTop: '30px' }}>
        {/* Carta Sua (Atacante) */}
        <motion.div 
          animate={
            duelando ? { x: 100 } : 
            vencida === 'atacante' || vencida === 'ambos' ? { opacity: 0, scale: 0, y: 100 } : { x: 0 }
          }
          transition={{ duration: 0.5 }}
        >
          <img src={`http://localhost:5000/cards/${cartas.atacante.img}`} width="220" style={{ borderRadius: '10px', boxShadow: '0 0 15px rgba(0,0,0,0.5)' }} alt="Atacante" />
          <p>ATK: {cartas.atacante.atk} | DEF: {cartas.atacante.def}</p>
        </motion.div>

        <h2 style={{ opacity: duelando ? 1 : 0.2 }}>VS</h2>

        {/* Carta Inimiga (Defensora) */}
        <motion.div 
          animate={
            duelando ? { x: -100 } : 
            vencida === 'defensor' || vencida === 'ambos' ? { opacity: 0, rotate: 90, scale: 0.5 } : { x: 0 }
          }
          transition={{ duration: 0.5 }}
        >
          <img src={`http://localhost:5000/cards/${cartas.defensor.img}`} width="220" style={{ borderRadius: '10px', boxShadow: '0 0 15px rgba(0,0,0,0.5)' }} alt="Defensor" />
          <p>ATK: {cartas.defensor.atk} | DEF: {cartas.defensor.def}</p>
        </motion.div>
      </div>
    </div>
  );
}

export default App;