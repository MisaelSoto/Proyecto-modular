const express = require('express');
const router = express.Router();
const { analizarEmocion } = require('../controllers/emocionesController');

router.post('/emocion', analizarEmocion);

module.exports = router;
