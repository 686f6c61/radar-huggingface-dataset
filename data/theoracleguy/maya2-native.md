# theoracleguy/maya2-native

## Resumen

Maya 2 Native es un modelo de síntesis de voz (text-to-speech) multilingüe de pesos abiertos, publicado por el usuario theoracleguy (con referencias a Maya Research y OpenVox AI) sobre la base de Qwen/Qwen3-1.7B-Base. Genera audio a 24 kHz orientado a 11 idiomas indios (assamés, bengalí, gujarati, hindi, kannada, malayalam, maratí, odia, punyabí, tamil y telugu) más inglés, y soporta clonación de voz zero-shot, clonación entre idiomas y streaming de audio.

El modelo se distribuye en formato safetensors con pesos bf16, ocupa unos 5,1 GB en el repositorio y cuenta con 2.502.398.656 parámetros totales según los metadatos del Hub. Se publica bajo licencia Apache-2.0, lo que permite uso comercial y autoalojamiento, y está pensado para construir agentes de voz, sistemas IVR, herramientas de accesibilidad y narración en idiomas indios sin depender de servicios en la nube.

Su relevancia actual radica en la escasez de modelos TTS abiertos de calidad para lenguas indias: Maya 2 Native cubre 12 idiomas con 20 voces integradas, normalización de texto (números, fechas, divisas), API compatible con OpenAI, streaming por WebSocket y batching continuo en su motor de inferencia de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en Qwen/Qwen3-1.7B-Base; se menciona "maya3" en los tags, sin detalle arquitectónico) |
| Parámetros totales | 2.502.398.656 (según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (según tags y título de la model card); no se detallan otras |
| Idiomas soportados | 12: assamés (as), bengalí (bn), inglés (en), gujarati (gu), hindi (hi), kannada (kn), malayalam (ml), maratí (mr), odia (or), punyabí (pa), tamil (ta), telugu (te) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |
| Frecuencia de muestreo de salida | 24 kHz |
| Voces integradas | 20 |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna ni el proceso de entrenamiento. El modelo se presenta como un fine-tune de Qwen/Qwen3-1.7B-Base (según el campo `base_model` del Hub), lo que sugiere que el backbone de lenguaje procede de Qwen3-1.7B y que la cabeza de síntesis de audio se ha añadido o entrenado sobre él. Los tags incluyen "mimi" (posible referencia al códec de audio Mimi de Kyutai) y "maya3", pero no se aporta documentación que confirme el diseño exacto del decodificador de audio ni si se trata de un modelo híbrido transformer-códec.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá de las capacidades declaradas: streaming de audio, clonación zero-shot, clonación cross-lingual y normalización de texto. El motor de inferencia de referencia (repositorio GitHub MayaResearch/maya2-native) ofrece API en Python, endpoint de voz compatible con OpenAI, streaming WebSocket y batching continuo, pero estos son componentes del runtime, no del entrenamiento.

## Capacidades

- Síntesis de voz (TTS) en 12 idiomas: assamés, bengalí, inglés, gujarati, hindi, kannada, malayalam, maratí, odia, punyabí, tamil y telugu.
- Generación de audio a 24 kHz.
- 20 voces integradas (personas de voz predefinidas).
- Clonación de voz zero-shot: replicar una voz a partir de una muestra de referencia.
- Clonación de voz cross-lingual: generar habla en un idioma distinto al de la muestra de voz, dentro de los idiomas soportados.
- Streaming TTS: emisión de audio a medida que se genera, apto para agentes de voz e IVR interactivos.
- Normalización de texto: conversión de números, fechas, divisas y otras formas escritas a su lectura hablada.
- API compatible con OpenAI para el endpoint de voz y streaming por WebSocket en el motor de referencia.
- Integración con agentes mediante MCP (Model Context Protocol) y API local, según los tags y la documentación de OpenVox.
- Ejecución offline/local (tags "offline-tts", "local-tts", "on-device-ai").

## Casos de uso

- Atención al cliente automatizada en hindi, tamil o telugu: el modelo puede integrarse en un agente de voz que responde en streaming (audio emitido mientras se genera), reduciendo la latencia percibida en conversaciones multi-turno; el soporte de 12 idiomas permite atender usuarios regionales sin cambiar de modelo.
- Sistemas IVR para banca o telecomunicaciones: con normalización de texto para números de cuenta, fechas e importes, y 20 voces integradas, se pueden generar mensajes dinámicos por idioma y por perfil de voz sin grabaciones previas.
- Narración y audiolibros en lenguas indias: la clonación zero-shot permite mantener una voz consistente a lo largo de un libro, y la clonación cross-lingual facilita versiones del mismo contenido en varios idiomas con timbre similar.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido web o documentos en hindi, bengalí, maratí, etc., ejecutándose en local sin enviar texto a servicios en la nube.
- Doblaje y voiceover regional: generación de pistas de voz para vídeo educativo o marketing en tamil, telugu, kannada o malayalam, con la opción de clonar la voz del narrador original en otro idioma soportado.
- Agentes de voz locales con MCP: el modelo puede exponerse como servidor MCP o API local compatible con OpenAI para que agentes de IA generen respuestas habladas en entornos sin conexión o con requisitos de privacidad.
- Herramientas de aprendizaje de idiomas: síntesis de pronunciación en 11 lenguas indias con voces variadas para ejercicios de escucha y repetición.

## Benchmarks y rendimiento

La model card menciona una sección "VoiceArena Benchmark" en su índice, pero en la información proporcionada no se incluyen tablas ni cifras de resultados. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2.502.398.656 parámetros en bf16 (aproximadamente 5 GB de pesos), se necesitarían del orden de 5-6 GB de VRAM solo para los pesos, más memoria para el códec de audio y buffers de streaming; la cifra exacta no está documentada.
- GPU recomendadas: el motor de referencia "requiere Linux y NVIDIA CUDA" según la model card; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- ¿Cabe en GPU de consumo? No confirmado. La model card indica explícitamente que no establece soporte de CPU ni un port a Apple MLX para este modelo; la disponibilidad en GPU de consumo depende del runtime y no está documentada.
- Opciones de despliegue: motor de inferencia de referencia en GitHub (MayaResearch/maya2-native) con API Python, endpoint compatible con OpenAI, WebSocket streaming y batching continuo; OpenVox AI como aplicación de escritorio (Mac/Windows) con API local y servidor MCP, sujeta a disponibilidad por plataforma y versión. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, se puede comparar con otros TTS abiertos multilingües, pero sin cifras verificadas:

| Modelo | Parámetros | Idiomas | Clonación de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maya 2 Native | 2.502.398.656 | 12 (11 indios + inglés) | Zero-shot y cross-lingual | Apache-2.0 | Hugging Face (safetensors) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables; cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluaciones de calidad subjetiva (MOS) en la información disponible.
- El modelo está orientado a 12 idiomas concretos; no se garantiza un comportamiento adecuado fuera de ese conjunto.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); la propia model card habla de "generate permitted speech", lo que implica que el usuario debe contar con consentimiento para clonar voces.
- El motor de referencia requiere Linux y NVIDIA CUDA; no hay soporte confirmado de CPU, Apple MLX ni otras plataformas. La disponibilidad en OpenVox depende de la plataforma y la versión de la aplicación.
- La licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y aviso deben respetarse.
- El repositorio tiene pocas descargas (47) y 0 likes en el momento de la consulta, lo que sugiere un modelo reciente y poco validado por la comunidad; conviene evaluar su calidad en producción antes de adoptarlo.
- No se dispone de información sobre latencia, throughput ni requisitos exactos de memoria, lo que dificulta planificar despliegues en producción.
- La model card incluye contenido promocional de OpenVox AI; las afirmaciones sobre integración con esa aplicación deben verificarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/theoracleguy/maya2-native
- Repositorio de inferencia: https://github.com/MayaResearch/maya2-native
- OpenVox AI: https://openvoxai.com/
- OpenVox AI – TTS para Mac: https://openvoxai.com/text-to-speech-for-mac
- OpenVox AI – TTS offline para Windows: https://openvoxai.com/offline-tts-for-windows
- OpenVox AI – Modelos soportados: https://openvoxai.com/models
- OpenVox AI – API local y MCP: https://openvoxai.com/local-tts-api
- OpenVox AI – Precios: https://openvoxai.com/pricing
- OpenVox AI – Soporte y documentación: https://openvoxai.com/support
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
