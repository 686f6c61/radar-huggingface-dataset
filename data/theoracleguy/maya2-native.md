# theoracleguy/maya2-native

## Resumen

Maya 2 Native es un modelo de síntesis de voz (text-to-speech) multilingüe de pesos abiertos, desarrollado por Maya Research (publicado en Hugging Face bajo el usuario theoracleguy). Está especializado en 11 lenguas de la India más el inglés, y genera audio a 24 kHz con capacidad de streaming en tramas de 80 ms, 20 voces integradas y clonación de voz zero-shot con síntesis cruzada entre idiomas. Los pesos y el código de inferencia se publican bajo licencia Apache-2.0.

El modelo se construye como un ajuste fino del modelo de lenguaje Qwen/Qwen3-1.7B-Base, con un total de 2.502.398.656 parámetros únicos y aproximadamente 5,0 GB de pesos en BF16. La arquitectura combina un backbone transformer de Qwen3 con un decodificador de audio basado en Mimi (códec neuronal), lo que permite generar flujos de audio de forma incremental mientras el texto se procesa.

Su relevancia actual radica en cubrir un hueco poco atendido: TTS de calidad para lenguas indias (hindi, tamil, telugu, bengalí, entre otras) con despliegue autoalojado, API compatible con OpenAI, WebSocket para streaming y normalización de texto para números, fechas y moneda. En el benchmark VoiceArena de hindi (vista de modelos en tiempo real) alcanzó la posición 2 con un Elo de 1047.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3-1.7B-Base con decodificador de audio neuronal basado en Mimi (códec) |
| Parametros totales | 2.502.398.656 (2,50B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, ~5,0 GB) |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, or, pa, ta, te (11 lenguas de la India + inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Maya 2 Native parte de Qwen/Qwen3-1.7B-Base como modelo lingüístico y le acopla un decodificador de audio basado en Mimi, un códec neuronal que produce representaciones discretas de audio y permite la síntesis en streaming. El pipeline es de tipo text-to-speech: el texto se normaliza (números, fechas, moneda y otras formas escritas) y se convierte en audio mono a 24 kHz, emitido en tramas de 80 ms para permitir reproducción incremental.

El modelo soporta 20 voces integradas, clonación de voz zero-shot y síntesis cruzada entre idiomas (una referencia de voz en un idioma puede emplearse para generar habla en otro). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. El checkpoint publicado corresponde a la versión 1.0, con fecha de 25 de octubre de 2026.

## Capacidades

- Síntesis de voz multilingüe en 12 idiomas (11 lenguas de la India + inglés) con un único checkpoint.
- Generación de audio a 24 kHz, mono, con streaming en tramas de 80 ms.
- 20 voces integradas seleccionables por API.
- Clonación de voz zero-shot: registro de voces de referencia autorizadas.
- Clonación cruzada entre idiomas: usar una voz de un idioma para sintetizar en otro.
- Normalización de texto para números, fechas, moneda y otras formas escritas.
- API Python, endpoint de speech compatible con OpenAI y streaming por WebSocket.
- Batching continuo para servir múltiples peticiones concurrentes.
- Protocolo WebSocket local con contextos de petición separados y cancelación.

## Casos de uso

- Agentes de voz conversacionales e IVR: el modelo emite audio en tramas de 80 ms y permite iniciar la reproducción mientras la generación continúa, lo que reduce la latencia percibida en atención telefónica automatizada en hindi, tamil o telugu.
- Sistemas de respuesta interactiva de voz (IVR) multilingües: un mismo checkpoint cubre 12 idiomas, lo que simplifica el despliegue de un único servicio para varias regiones lingüísticas de la India.
- Accesibilidad: lectura en voz alta de contenido para usuarios con discapacidad visual en lenguas indias donde las alternativas comerciales son escasas o caras.
- Narración y audiolibros: las 20 voces integradas y la clonación zero-shot permiten asignar voces consistentes a personajes a lo largo de un texto largo.
- Doblaje y localización de contenido: la clonación cruzada entre idiomas permite mantener la identidad de una voz al pasar de inglés a hindi, tamil u otras lenguas.
- Asistentes autoalojados para empresas: el despliegue en GPU NVIDIA propia con API compatible con OpenAI facilita integrar el TTS en pipelines existentes sin depender de servicios en la nube.
- Sistemas de anuncios y notificaciones: la normalización de números, fechas y moneda permite sintetizar correctamente mensajes con datos variables (importes, fechas de entrega, números de pedido).

## Benchmarks y rendimiento

Resultados publicados en la model card (VoiceArena, leaderboard de hindi, vista de modelos en tiempo real, consultado el 3 de noviembre de 2026):

| Puesto | Creador | Modelo | Elo Bradley–Terry | IC 95% | Muestras |
|---|---|---|---:|---:|---:|
| 1 | Cartesia | Sonic-3.6 | 1094 | ±13 | 1.289 |
| 2 (2–4) | Maya Research | Maya-2-Native | 1047 | ±11 | 2.268 |
| 3 (2–5) | Cartesia | Sonic-3.5 | 1035 | ±12 | 1.802 |
| 4 (2–5) | Smallest AI | Lightning 3.1 Pro | 1024 | ±12 | 1.870 |
| 5 (3–5) | Murf AI | Falcon 2 | 1021 | ±14 | 1.352 |
| 6 (6–7) | Cartesia | Sonic-3 | 961 | ±9 | 4.256 |
| 7 (6–7) | Sarvam AI | Bulbul-V3 | 957 | ±9 | 3.882 |
| 8 | xAI | Grok TTS | 890 | ±9 | 3.689 |
| 9 | Microsoft Azure | Dragon HD Omni | 855 | ±9 | 3.611 |

En la vista de todos los modelos de hindi, Maya-2-Native ocupa el puesto 7 con intervalo 5–10; el puesto 2 corresponde específicamente a la vista de solo tiempo real. No se han publicado resultados de benchmarks en la información disponible para otras métricas (MOS, WER, latencia objetiva).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan ~5,0 GB; se recomienda al menos 8 GB de VRAM para el modelo más los buffers del decodificador de audio y el batching.
- GPU recomendadas: NVIDIA A100, H100 o L40S para producción con batching continuo; RTX 4090 o RTX 3090 para desarrollo y despliegue de una sola instancia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: el motor de inferencia propio de Maya (API Python, endpoint compatible con OpenAI, WebSocket) y servidores HTTP genéricos; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: el streaming emite tramas de 80 ms, lo que fija la granularidad mínima de latencia de audio; no se publican cifras de throughput ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Creador | Parámetros | Idiomas | Licencia | Elo hindi (tiempo real) |
|---|---|---|---:|---|---:|
| Maya-2-Native | Maya Research | 2,50B | 12 (11 India + inglés) | Apache-2.0 | 1047 |
| Sonic-3.6 | Cartesia | no disponible | no disponible | propietaria | 1094 |
| Lightning 3.1 Pro | Smallest AI | no disponible | no disponible | propietaria | 1024 |
| Bulbul-V3 | Sarvam AI | no disponible | no disponible | propietaria | 957 |

Maya 2 Native es la única de las alternativas comparadas con pesos abiertos y licencia Apache-2.0; las demás son servicios propietarios sin pesos públicos. No se dispone de datos de parámetros ni de contexto para las alternativas.

## Limitaciones y advertencias

- La calidad de acento e identidad de voz varía según la combinación idioma–voz; la model card recomienda consultar la tabla de cobertura de voces antes de elegir.
- Riesgo de alucinación y artefactos de audio en entradas atípicas o muy largas; no se documentan métricas de robustez.
- La clonación de voz exige consentimiento y voces de referencia autorizadas; el uso indebido puede vulnerar derechos de imagen y voz.
- El resultado de Elo 1047 corresponde solo al leaderboard de hindi en la vista de tiempo real; en la vista global de hindi el modelo baja al puesto 7 (intervalo 5–10).
- Los identificadores de paquete, clase y configuración siguen siendo `maya3`, `Maya3TTS` y `maya3_config.json` pese al nombre comercial Maya 2 Native, lo que puede confundir en integraciones.
- No se detallan los datos de entrenamiento, los sesgos lingüísticos ni el rendimiento fuera de las 12 lenguas soportadas.
- Licencia Apache-2.0 permite uso comercial, pero la model card remite a licencias de componentes de terceros que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/theoracleguy/maya2-native
- Repositorio de inferencia: https://github.com/MayaResearch/maya2-native
- Leaderboard VoiceArena (hindi): https://voicearena.com/tts-leaderboard/hindi
- Metodología VoiceArena: https://voicearena.com/tts-methodology
- Vídeo de demostración: https://huggingface.co/maya-research/maya2-native/resolve/main/Maya%20Final%20with%20Changes.mp4
- Vídeo en Google Drive: https://drive.google.com/file/d/1WRd_e8TztpvX1n-DbOBlDj-zP89WE4oX/view
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
