# VISAI-AI/visai-openspeech-streaming-flash-preview

## Resumen

VISAI OpenSpeech Streaming Flash es un modelo de reconocimiento automático del habla (ASR) en tiempo real desarrollado por VISAI AI, orientado a la transcripción incremental de audio en thai, inglés y chino. Se presenta como la variante streaming del modelo offline VISAI OpenSpeech (337M parámetros) y está pensado para aplicaciones donde el texto debe aparecer mientras el usuario habla, no al terminar la locución.

Técnicamente es un encoder FastConformer por trozos (chunked) con contexto izquierdo cacheado que alimenta una cabeza CTC y un decodificador de atención en modo streaming, exportado a ONNX en fp32. El modelo ofrece dos modos de decodificación: uno "Flash" con CTC greedy (latencia de look-ahead configurable a 0, 320 o 1.040 ms) y uno "Normal" con decodificador streaming (320 ms), que prioriza precisión.

Su relevancia radica en que cubre una laguna habitual en ASR open source: el soporte de streaming de calidad para thai, un idioma con poca cobertura en modelos abiertos, junto con inglés y chino, y con un servidor de inferencia propio listo para desplegar por WebSocket. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer chunked con contexto izquierdo cacheado, cabeza CTC y decodificador de atención streaming |
| Parametros totales | 337M (encoder 247M, cabeza CTC 16M, decodificador 74M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 70 frames de contexto izquierdo (5,6 s) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX fp32) |
| Idiomas soportados | thai, inglés, chino |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX fp32 (ONNX Runtime 1.20 o superior) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer adaptada a streaming: el encoder procesa la señal por trozos con una caché de contexto izquierdo de 70 frames (5,6 s), lo que permite emitir transcripciones parciales sin recalcular todo el audio previo. Sobre las representaciones del encoder se sitúan dos cabezas: una CTC (16M parámetros) para el modo Flash y un decodificador de atención (74M parámetros) para el modo Normal. La entrada es PCM mono de 16 kHz y 16 bits, servida por WebSocket o como fichero subido.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste con DPO; esa información no está disponible. Sí se indica que el modelo se distribuye como exportación ONNX fp32 y que la inferencia se realiza con el servidor propio de VISAI (Docker con variantes CPU y GPU), con soporte de word boost (hasta 100 frases), beam CTC y opciones de idioma, ITN y PNC en el modo decodificador.

## Capacidades

- Reconocimiento de voz en streaming con transcripciones parciales y finales.
- Idiomas: thai, inglés y chino.
- Dos modos de decodificación: Flash (CTC greedy, look-ahead de 0, 320 o 1.040 ms) y Normal (decodificador streaming, look-ahead de 320 ms).
- Word boosting para sesiones CTC con hasta 100 frases (útil para nombres propios, jerga o dominios específicos).
- Beam search CTC configurable y ajustes de idioma, ITN (normalización inversa de texto) y PNC (puntuación y mayúsculas) en el modo decodificador.
- Entrada por WebSocket con frames PCM binarios o por fichero subido.
- Página de demostración integrada en el servidor para probar con micrófono.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en directo de clases y conferencias en thai: el modo Normal con 320 ms de look-ahead permite mostrar texto casi simultáneo al habla, con la opción de word boost para terminología académica.
- Transcripción de reuniones multilingües (thai, inglés, chino): el contexto izquierdo de 5,6 s y los modos de segmentación por pausa de 640 ms o 30 s facilitan actas parciales durante la reunión.
- Atención al cliente por voz en centros de contacto: el streaming permite mostrar al agente la transcripción en tiempo real y activar respuestas asistidas sin esperar al final de la llamada.
- Accesibilidad para personas sordas o con hipoacusia en entornos presenciales o videollamadas, con latencia de 320-1.040 ms según el modo elegido.
- Integración en asistentes de voz y agentes conversacionales: el servidor expone WebSocket con mensajes `partial` y `final`, lo que permite encadenar la transcripción con un LLM o un sistema de comandos.
- Análisis de contenido audiovisual en producción: procesar archivos subidos para generar transcripciones con marcas temporales parciales y alimentar pipelines de búsqueda o moderación.
- Investigación en ASR de bajos recursos: el modelo sirve como referencia abierta para thai en streaming y como base para comparativas con APIs comerciales.

## Benchmarks y rendimiento

Resultados publicados en la model card (CER % para thai, WER medio para inglés, CER medio para chino; decodificación greedy sin modelo de lenguaje). Se comparan configuraciones propias y sistemas externos ejecutados con el mismo pipeline.

| Sistema | Look-ahead | Índice thai | FLEURS | Isan | TV | GigaSpeech2 | Meeting close | Meeting far | Lecture |
|---|---|---|---|---|---|---|---|---|---|
| Streaming Normal (decoder) | 320 ms | 18,65 | 7,63 | 6,53 | 6,11 | 11,10 | 20,07 | 45,90 | 29,56 |
| Streaming Flash (CTC) | 1.040 ms | 17,84 | 7,91 | 7,43 | 6,51 | 11,88 | 20,00 | 46,87 | 24,90 |
| Streaming Flash (CTC) | 320 ms | 18,80 | 8,77 | 8,56 | 7,09 | 13,04 | 21,08 | 48,68 | 25,61 |
| Streaming Flash (CTC) | 0 ms | 22,63 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona comparaciones con Pathumma, OpenThai, Typhoon Nemotron, Typhoon ASR Edge Streaming, NVIDIA Nemotron 3.5 Streaming 0.6B, Qwen3-ASR 0.6B streaming, Qwen-Audio 3.1 ASR Flash y PoopeyASR-50M, pero los valores numéricos de esos sistemas no se recogen en la información disponible. Tampoco se publican cifras de latencia o throughput medidos en hardware concreto.

## Requisitos de hardware

- El modelo se distribuye en ONNX fp32 con un tamaño de repositorio de 3,9 GB; el servidor oficial ofrece imágenes Docker para CPU y GPU.
- En GPU, los pesos fp32 ocupan en torno a 1,3-1,5 GB de VRAM, por lo que cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 o superiores; también en A100, H100 y L4.
- En CPU es viable gracias a ONNX Runtime, aunque la latencia y el throughput dependerán del número de núcleos; no se publican cifras concretas.
- Despliegue recomendado: servidor oficial `visai-openspeech-inference-server` (Dockerfile.gpu o Dockerfile.cpu) con ONNX Runtime 1.20 o superior, expuesto por WebSocket.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, ya que no son aplicables a un modelo ASR ONNX.
- No se publican estimaciones de latencia ni de throughput (RTF) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISAI OpenSpeech Streaming Flash | 337M | th, en, zh | Sí (0/320/1.040 ms) | CC BY-SA 4.0 | Hugging Face + servidor propio |
| NVIDIA Nemotron 3.5 Streaming 0.6B | 0,6B | multilingüe (no ajustado a thai) | Sí | no disponible | no disponible |
| Qwen3-ASR 0.6B (streaming) | 0,6B | multilingüe | Sí (modo 2 s) | no disponible | no disponible |
| Typhoon ASR Edge Streaming | no disponible | thai | Sí | no disponible | no disponible |

Los datos de rendimiento comparativo aparecen solo de forma gráfica en la model card; los valores numéricos de los competidores no están disponibles en el texto proporcionado, por lo que no se incluyen cifras inventadas.

## Limitaciones y advertencias

- Es una "research preview": la model card advierte de que puede cambiar y no garantiza estabilidad para producción crítica.
- El rendimiento en reuniones con micrófono lejano es notablemente peor (CER en torno al 46-49 % en thai) que en audio cercano o de estudio.
- El modo Flash con look-ahead 0 ms degrada la precisión (índice thai 22,63 frente a 17,84 con 1.040 ms).
- Solo cubre thai, inglés y chino; no se documenta soporte de otros idiomas ni code-switching.
- Riesgo de alucinación y de repeticiones en audio ruidoso o dominios no vistos, especialmente en modos con decodificador.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- No se documentan sesgos específicos ni evaluación de robustez frente a acentos, edad o género.
- El despliegue depende del servidor oficial de VISAI; no hay integración documentada con frameworks ASR estándar como NeMo o Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VISAI-AI/visai-openspeech-streaming-flash-preview
- Modelo offline relacionado: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
- Servidor de inferencia: https://github.com/visai-ai/visai-openspeech-inference-server
- Informe técnico: https://arxiv.org/abs/2611.41102
- Leaderboard de ASR en thai: https://thai-asr-leaderboard.visai.ai
- Sitio de VISAI AI: https://visai.ai/
