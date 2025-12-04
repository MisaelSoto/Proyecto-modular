const axios = require('axios');

async function analizarEmocion(req, res) {
  const { mensaje } = req.body;

  try {
    const respuesta = await axios.post('http://127.0.0.1:5000/analizar', { texto: mensaje });
    const emocion = respuesta.data.emocion;
    
    // Aquí guardarías en la base de datos también
    res.json({ emocion });
  } catch (error) {
    console.error('Error al analizar emoción:', error.message);
    res.status(500).json({ error: 'Error interno' });
  }
}

module.exports = { analizarEmocion };

