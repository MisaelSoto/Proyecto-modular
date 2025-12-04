document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("form");
  const input = document.getElementById("mensaje");
  const chat = document.getElementById("chat");
  const finalizarBtn = document.getElementById("finalizar");

  let historialUsuario = [];

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const mensaje = input.value.trim();
    if (!mensaje) return;

    agregarMensaje("Tú", mensaje, "usuario");
    historialUsuario.push(mensaje);

    try {
      // Enviar mensaje al servidor de Rasa
      const response = await fetch("http://localhost:5005/webhooks/rest/webhook", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sender: "usuario_123",  // ID del usuario (puede ser dinámico)
          message: mensaje,
        }),
      });

      const data = await response.json();

      // Mostrar todas las respuestas que mande el bot
      if (data.length === 0) {
        agregarMensaje("Bot", "No entendí eso.", "bot");
      } else {
        data.forEach((msg) => {
          agregarMensaje("Bot", msg.text, "bot");
        });
      }
    } catch (error) {
      console.error("Error:", error);
      agregarMensaje("Bot", "Ocurrió un error al contactar con el bot.", "bot");
    }

    input.value = "";
  });

  finalizarBtn.addEventListener("click", async () => {
    if (historialUsuario.length === 0) {
      agregarMensaje("Bot", "No hay conversación para analizar.", "bot");
      return;
    }

    const textoCompleto = historialUsuario.join(". ");

    try {
      const response = await fetch("http://localhost:5000/analizar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ texto: textoCompleto }),
      });

      const data = await response.json();
      agregarMensaje("Bot", `🔍 Emoción general detectada: ${data.emocion}`, "bot");
    } catch (error) {
      console.error("Error al finalizar:", error);
      agregarMensaje("Bot", "Ocurrió un error al analizar la conversación completa.", "bot");
    }
  });

  function agregarMensaje(remitente, texto, clase) {
    const div = document.createElement("div");
    div.classList.add("mensaje", clase);
    div.innerHTML = `<strong>${remitente}:</strong> ${texto}`;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
  }
});
