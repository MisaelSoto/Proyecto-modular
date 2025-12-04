from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from datetime import datetime
import json
import os

class ActionRegistrarFeedback(Action):
    def name(self) -> Text:
        return "action_registrar_feedback"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # Obtener el último mensaje del usuario
        ultimo_mensaje = tracker.latest_message.get('text')
        intent = tracker.latest_message.get('intent', {}).get('name')
        
        # Analizar sentimiento (simple)
        sentimiento = self.analizar_sentimiento(ultimo_mensaje, intent)
        
        # Crear registro
        registro = {
            "timestamp": datetime.now().isoformat(),
            "feedback": ultimo_mensaje,
            "intent": intent,
            "sentimiento": sentimiento,
            "sesion_id": tracker.sender_id
        }
        
        # Guardar en archivo temporal (luego será BD)
        self.guardar_en_archivo(registro)
        
        return []

    def analizar_sentimiento(self, texto: str, intent: str) -> str:
        """Análisis simple de sentimiento"""
        palabras_positivas = ['bien', 'contento', 'agradable', 'bueno', 'excelente']
        palabras_negativas = ['estresado', 'conflicto', 'tenso', 'mal', 'problema']
        
        texto = texto.lower()
        
        if intent == 'clima_laboral_positivo':
            return 'positivo'
        elif intent == 'clima_laboral_negativo':
            return 'negativo'
        elif any(palabra in texto for palabra in palabras_positivas):
            return 'positivo'
        elif any(palabra in texto for palabra in palabras_negativas):
            return 'negativo'
        else:
            return 'neutral'

    def guardar_en_archivo(self, registro: dict):
        """Guarda el registro en un archivo JSON"""
        archivo = "data/feedback.json"
        
        # Leer datos existentes
        if os.path.exists(archivo):
            with open(archivo, 'r') as f:
                try:
                    datos = json.load(f)
                except:
                    datos = []
        else:
            datos = []
        
        # Agregar nuevo registro
        datos.append(registro)
        
        # Guardar
        with open(archivo, 'w') as f:
            json.dump(datos, f, indent=2)

class ActionRegistrarSugerencia(ActionRegistrarFeedback):
    def name(self) -> Text:
        return "action_registrar_sugerencia"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        ultimo_mensaje = tracker.latest_message.get('text')
        
        registro = {
            "timestamp": datetime.now().isoformat(),
            "tipo": "sugerencia",
            "contenido": ultimo_mensaje,
            "sesion_id": tracker.sender_id
        }
        
        self.guardar_en_archivo(registro)
        return []

class ActionGuardarSesion(Action):
    def name(self) -> Text:
        return "action_guardar_sesion"
    
    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # Aquí podrías resumir la sesión
        registro = {
            "timestamp": datetime.now().isoformat(),
            "sesion_id": tracker.sender_id,
            "estado": "completada"
        }
        
        archivo = "data/sesiones.json"
        if os.path.exists(archivo):
            with open(archivo, 'r') as f:
                try:
                    datos = json.load(f)
                except:
                    datos = []
        else:
            datos = []
        
        datos.append(registro)
        
        with open(archivo, 'w') as f:
            json.dump(datos, f, indent=2)
        
        return []