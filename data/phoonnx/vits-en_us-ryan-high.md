# Phoonnx/vits-en_us-ryan-high

## Resumen

vits-en_us-ryan-high es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su librería ONNX homónima. El modelo original procede del proyecto Rhasspy, concretamente de la voz `en_US/ryan/high` dentro del repositorio `rhasspy/piper-voices`, y se distribuye aquí en formato ONNX listo para inferencia con la librería phoonnx y con el plugin `ovos-tts-plugin-phoonnx` del ecosistema OVOS (Open Voice OS).

El modelo resuelve la conversión de texto en inglés estadounidense a audio inteligible con calidad "high" dentro de la escala de Piper, aceptando fonemas espeak en alfabeto IPA como entrada. No es un modelo de lenguaje generativo: es un sintetizador acústico condicionado por fonemas, por lo que su ámbito de aplicación es la locución artificial en asistentes de voz, lectores de pantalla y sistemas de respuesta por voz.

Su relevancia actual es de nicho pero práctica: ofrece una voz inglesa de calidad razonable en un paquete ONNX ligero (0,1 GB de repositorio) con licencia MIT, integrable en Python y en navegador mediante phoonnx.js. La ficha se basa únicamente en la model card y los metadatos de Hugging Face; no se han publicado detalles de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no documenta variantes) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor original | Rhasspy (upstream `rhasspy/piper-voices`) |
| Empaquetado | Phoonnx |
| Libreria | phoonnx |
| Tamano del repo | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador acústico y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales, junto con un modelado de duración por alineamiento monotónico. El resultado es un modelo que genera formas de onda directamente a partir de fonemas sin necesidad de un vocoder externo, lo que explica su idoneidad para despliegue en ONNX y su tamaño contenido.

En este caso, el modelo no ha sido entrenado por Phoonnx: se trata de un reempaquetado de la voz `en_US/ryan/high` de Piper (Rhasspy). Por tanto, la composición del dataset de entrenamiento, el número de tokens o muestras de audio, el uso de RLHF/DPO (no aplicable en TTS) y cualquier innovación técnica de entrenamiento no están documentados en la información disponible. La model card solo especifica la arquitectura, el upstream y el front-end de texto: la normalización y la fonemización se delegan en la librería `scriptconv`, que usa `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul` para producir fonemas espeak-ng en IPA.

## Capacidades

- Síntesis de voz en inglés estadounidense a partir de texto, con calidad "high" según la nomenclatura de Piper.
- Entrada por fonemas espeak en alfabeto IPA, lo que permite control fino de la pronunciación si se generan los fonemas manualmente.
- Generación de audio en formato WAV mediante `voice.synthesize_wav(text, wav_file)` en Python.
- Integración como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable desde `mycroft.conf`.
- Ejecución en navegador mediante phoonnx.js, con entrada por espeak o por unicode.
- Normalización de texto y conversión de script delegadas en `scriptconv`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión: no es un modelo de lenguaje.
- No dispone de modo thinking ni de capacidades multimodales más allá del audio de salida.
- Multilingüismo: únicamente en-US; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz domésticos en OVOS: la voz se selecciona en `mycroft.conf` con el módulo `ovos-tts-plugin-phoonnx` y la clave `piper/en_US-ryan-high`, de modo que el asistente responde con locución inglesa sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o servidores: el modelo sintetiza frases cortas a WAV mediante la API de phoonnx, adecuado para avisos de sistema y monitorización.
- Síntesis en el navegador con phoonnx.js: demos y aplicaciones web que necesitan locución inglesa sin backend, gracias a la ejecución ONNX en cliente.
- Generación de audiolibros o contenido narrado por lotes: la entrada por fonemas IPA permite corregir pronunciaciones problemáticas de nombres propios antes de sintetizar.
- Pruebas de accesibilidad y prototipado de interfaces por voz: al ser un paquete ligero (0,1 GB) con licencia MIT, se puede integrar en pipelines de CI para generar audio de prueba de forma reproducible.
- Sistemas de respuesta interactiva por voz (IVR) en inglés: la latencia de un VITS es baja por diseño y el modelo cabe en CPU, lo que permite desplegarlo en servidores modestos.
- Investigación en TTS y evaluación de front-ends fonéticos: sirve como voz de referencia Piper para comparar fonemizadores espeak-ng frente a espyak.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad (MOS, WER de ASR sobre la síntesis, latencia o throughput) ni comparaciones cuantitativas con otras voces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la arquitectura VITS, el modelo es apto para ejecución en CPU.
- GPU recomendadas: no disponibles; no se documentan requisitos de GPU. Un VITS de este tamaño puede ejecutarse en CPU y, si se desea aceleración, en GPU consumer de gama baja, aunque el autor no lo especifica.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del paquete, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), phoonnx.js (navegador). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-en_us-ryan-high (este) | VITS | en-US | no aplica | MIT | ONNX | Hugging Face, phoonnx |
| Otras voces Piper `en_US` (p. ej. lessac, amy) | VITS | en-US | no aplica | MIT (upstream Piper) | ONNX | Hugging Face, rhasspy/piper-voices |
| Coqui TTS (voces VITS) | VITS | multiidioma | no aplica | MPL-2.0 / según voz | varios | Coqui, Hugging Face |

La comparación cuantitativa de calidad, latencia y throughput entre estas voces no está disponible en la información proporcionada. La diferencia principal de este paquete frente a otras voces Piper es el empaquetado específico para phoonnx y la integración con OVOS, no una mejora acústica documentada.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés estadounidense (en-US); no sintetiza otras lenguas.
- Requiere espeak-ng instalado en el sistema; sin él, la alternativa espyak puede pronunciar mal algunas palabras, según advierte la propia model card.
- No es un modelo de lenguaje: no razona, no responde preguntas ni ejecuta herramientas; solo convierte texto en audio.
- Riesgo de pronunciación incorrecta en nombres propios, siglas y términos fuera del dominio de entrenamiento; la entrada por fonemas IPA permite mitigarlo, pero exige trabajo manual.
- No se documentan sesgos acústicos, demográficos o de acento; al ser una voz única ("ryan"), no hay variedad de hablantes.
- No se han publicado métricas de calidad, latencia ni throughput; cualquier afirmación de rendimiento en producción carece de respaldo documental.
- Licencia MIT según la model card del upstream; conviene verificar la licencia de `rhasspy/piper-voices` para usos comerciales, aunque el paquete declara MIT.
- El modelo se actualizó por última vez en noviembre de 2026 según los metadatos; no hay garantía de mantenimiento continuo.
- El repositorio es pequeño (0,1 GB) y las descargas registradas son 103, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-ryan-high
- Upstream Piper (voz ryan/high): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/ryan/high
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
