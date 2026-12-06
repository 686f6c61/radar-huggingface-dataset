# Phoonnx/vits-hf_community_agentvibes_piper-custom-voices_kristin

## Resumen

vits-en_us-kristin-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo original procede del repositorio agentvibes/piper-custom-voices, desarrollado por agentvibe, y esta versión lo adapta al ecosistema phoonnx, que permite ejecutar voces VITS en Python y en el asistente OVOS. Se trata, por tanto, de un modelo pequeno y ligero (repo de 0,1 GB) orientado a síntesis de voz en ingles estadounidense.

El modelo resuelve el problema de la generación de voz sintética de forma local y sin dependencia de servicios en la nube: recibe fonemas en alfabeto IPA generados por espeak-ng y produce audio WAV. Su relevancia radica en que se integra en un stack de código abierto (Apache 2.0) pensado para asistentes de voz, lo que facilita su despliegue en entornos con recursos limitados y en aplicaciones de domótica o asistentes personales.

No se dispone de información sobre el número de parámetros, la longitud de contexto (concepto no aplicable a TTS) ni el volumen de datos de entrenamiento. La model card se limita a describir la arquitectura VITS, el idioma (en-US), el front-end de texto basado en espeak y las instrucciones de uso con phoonnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con aprendizaje adversarial (GAN), junto con alineamiento monotónico para obtener prosodia natural sin necesidad de un modelo de duración separado. El modelo recibe como entrada fonemas en alfabeto IPA generados por espeak-ng, no texto crudo, por lo que el front-end de texto (normalización y fonemización) corre a cargo de la librería scriptconv.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (habitualmente no aplicables a TTS). El modelo es una voz personalizada ("kristin") derivada del repositorio piper-custom-voices, lo que sugiere un ajuste fino sobre una base Piper/VITS, pero este extremo no se detalla en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en ingles estadounidense (en-US).
- Entrada basada en fonemas IPA generados por espeak-ng (no acepta texto crudo directamente; requiere el front-end de scriptconv).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el asistente OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso ni visión; es un modelo exclusivamente de voz.
- Capacidad multilingüe: no disponible (solo en-US).

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en ingles sin conexión a servicios externos.
- Domótica y altavoces inteligentes: al ser un modelo ligero (repo de 0,1 GB) y ejecutable en ONNX, puede desplegarse en dispositivos de bajos recursos para anuncios y confirmaciones de voz.
- Lectura de notificaciones y alertas: integración en pipelines que convierten texto en audio para avisos del sistema, con latencia baja gracias a la inferencia ONNX.
- Aplicaciones web con síntesis en el navegador: mediante phoonnx.js se puede generar voz en el cliente sin enviar texto a un servidor, útil para accesibilidad y lectores de pantalla.
- Prototipado de interfaces conversacionales: permite probar flujos de diálogo con una voz personalizada concreta antes de invertir en un modelo TTS de mayor calidad.
- Generación de audio para contenido educativo o demos: al ser Apache 2.0, se puede usar para producir narraciones de ejemplo en ingles en proyectos de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamano del repo (0,1 GB) se trata de un modelo muy ligero que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna (incluidas integradas), dado el reducido tamano.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-en_us-kristin-espeak (este) | VITS | en-US | Apache 2.0 | ONNX | Empaquetado para phoonnx/OVOS |
| Otras voces de agentvibes/piper-custom-voices | VITS | en-US (y otras) | Apache 2.0 (según upstream) | ONNX | Mismo origen, distintas voces |
| Modelos Piper estándar | VITS | Multiples | MIT/Apache según voz | ONNX | Ecosistema Piper original |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingüe.
- Requiere espeak-ng instalado para la fonemización; sin él, la alternativa espyak puede pronunciar mal algunas palabras, según advierte la model card.
- No acepta texto crudo: necesita el front-end de scriptconv para normalizar y convertir a fonemas.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o con grafías atípicas, propio de los sistemas basados en fonemas.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre la calidad de la voz en dominios específicos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (agentvibes/piper-custom-voices) antes de producción.
- No apto para tareas de razonamiento, código o visión; su único propósito es la síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_agentvibes_piper-custom-voices_kristin
- Repositorio upstream: https://huggingface.co/agentvibes/piper-custom-voices
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
