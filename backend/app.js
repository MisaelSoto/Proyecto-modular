const express = require('express');

const bodyParser = require('body-parser');
const cors = require('cors');

// Rutas
const emocionesRoutes = require('./routes/emocionesRoutes');

const app = express();
app.use(express.json());
app.use(cors());
app.use(express.json());

const PORT = 3000;

app.use(bodyParser.json());

// Usar las rutas
app.use('/api', emocionesRoutes);

// Iniciar servidor
app.listen(PORT, () => {
  console.log(`Servidor backend corriendo en http://localhost:${PORT}`);
});
