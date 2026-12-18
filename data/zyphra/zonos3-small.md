# Zyphra/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo omni multimodal nativo de audio y texto desarrollado por Zyphra, con 61 000 millones de parámetros totales y aproximadamente 3800 millones activos (arquitectura MoE latente). Procesa y genera audio y texto en un único modelo unificado, cubriendo síntesis de voz, clonación de voz, diseño de voz, reconocimiento automático del habla, traducción de voz, respuesta a preguntas sobre audio, generación de música y efectos de sonido, y continuación de audio y texto.

El modelo se apoya en un backbone híbrido Gated DeltaNet más atención con MoE latente, acoplado al códec neuronal de audio ZAC 1 (15 Hz, 44,1 kHz). Está entrenado conjuntamente en un formato de chat nativo audio-texto y en preentrenamiento de texto puro, con soporte declarado para más de 100 idiomas de habla y 195 idiomas de traducción. Se distribuye bajo licencia Apache 2.0 y se ejecuta mediante el motor de inferencia `zonos3` con servidor compatible con la API de OpenAI, orientado a GPU NVIDIA Hopper.

Su relevancia actual radica en que unifica en un solo checkpoint tareas que habitualmente requieren varios modelos especializados (TTS, ASR, traducción de voz, generación musical), con clonación de voz zero-shot y control de estilo mediante instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención con MoE latente; códec de audio neuronal ZAC 1 (15 Hz, 44,1 kHz) |
| Parametros totales | 61B (según model card) |
| Parametros activos | ~3,8B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye safetensors y GGUF) |
| Idiomas soportados | 100+ idiomas de habla; 195 idiomas de traducción (lista amplia en la model card, incluye es, en, fr, de, zh, ar, hi, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Pipeline | any-to-any |
| Libreria | zonos3 |
| Tamano del repositorio | 418,9 GB |

## Arquitectura y entrenamiento

ZONOS3-Small combina un backbone híbrido de Gated DeltaNet con capas de atención y un diseño de mezcla de expertos latente, lo que permite 61B parámetros totales con solo ~3,8B activos por token. El audio se representa mediante el códec neuronal ZAC 1, que opera a 15 Hz de tasa de tokens y 44,1 kHz de frecuencia de muestreo, permitiendo generar y consumir audio de alta fidelidad de forma nativa sin un pipeline separado de codificador/decodificador externo.

El entrenamiento es conjunto sobre un formato de chat nativo audio-texto (`chat_format: v1`) y preentrenamiento de texto puro, lo que habilita tareas de habla, audio, música y texto dentro del mismo modelo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles. Tampoco se ha publicado todavía el informe técnico (arXiv y blog aparecen como "coming soon").

## Capacidades

- Síntesis de voz (TTS) a 44,1 kHz con streaming, incluyendo canto con letra.
- Clonación de voz zero-shot desde un clip de referencia de 1 s a 240 s, con transcripción opcional y soporte fiable para utterances cortas de 1-3 palabras.
- Diseño de voz y control de estilo mediante instrucciones en lenguaje natural (tono, ritmo, carácter), combinable con voz clonada.
- TTS incremental en streaming sobre fragmentos de texto que llegan de forma progresiva, preservando la prosodia.
- Reconocimiento automático del habla (ASR) para audio de cualquier duración (ventaneado a partir de 300 s), con diarización opcional `[speaker:k]`, marcas de pausa `[pause:x]` y etiquetas de sonido.
- Traducción de voz a texto en 195 idiomas.
- Respuesta a preguntas sobre audio, subtitulado/captioning de audio y escenas, y chat hablado multiturno con clips de voz, música, efectos de sonido y escenas.
- Generación de música, efectos de sonido, ambientes y escenas mixtas a partir de un prompt de texto con duración opcional.
- Continuación de audio y continuación de texto.
- Soporte multilingüe amplio (más de 100 idiomas de habla, 195 de traducción).
- Interfaz de servidor compatible con OpenAI mediante rutas HTTP/WS (`/v1/audio/speech`, `/v1/audio/speech/stream`, `/v1/audio/transcriptions`, `/v1/audio/translations`, `/v1/chat/completions`, `/v1/audio/generations`, `/v1/audio/continuations`, `/v1/completions`).

## Casos de uso

- Atención al cliente con voz sintética: el modelo puede gestionar conversaciones multiturno y generar respuestas habladas a 44,1 kHz mediante `engine.speak`, con control de estilo por instrucciones para adaptar el tono al contexto del cliente y clonación de voz para mantener una identidad de marca consistente.
- Audiolibros y narración automatizada: TTS con diseño de voz permite definir personajes y estilos narrativos por instrucciones; el streaming incremental (`WS /v1/audio/speech/stream`) reduce la latencia percibida al generar audio a medida que llega el texto.
- Accesibilidad y subtitulado: ASR con diarización y marcas de pausa convierte grabaciones largas (ventaneado por encima de 300 s) en transcripciones estructuradas, útil para actas de reuniones, entrevistas o contenido audiovisual.
- Traducción de contenidos audiovisuales: la ruta de traducción de voz a texto en 195 idiomas permite localizar podcasts, vídeos o llamadas sin un pipeline separado de ASR más traducción.
- Generación de música y efectos para producción audiovisual: `engine.generate_audio` produce música, ambientes y SFX a 44,1 kHz a partir de un prompt de texto con duración opcional, integrable en herramientas de edición o videojuegos.
- Asistentes de voz con comprensión de escena: el chat multimodal con clips de audio permite responder preguntas sobre sonidos, música o escenas, útil en sistemas de accesibilidad, análisis de contenido o agentes de voz.
- Clonación de voz para doblaje y personalización: la clonación zero-shot desde clips de 1 a 240 s, con caché de prefijos de referencia en el servidor, facilita doblaje multilingüe y voces personalizadas en aplicaciones de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de ASR, TTS o traducción; el informe técnico figura como "coming soon".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 418,9 GB, pero el tamaño de los pesos por cuantización no se detalla.
- GPU recomendadas: NVIDIA Hopper (H100/H200) según la model card, que indica ejecución en GPUs Hopper con el motor `zonos3`.
- Cabe en GPU de consumo: no disponible; no se especifica soporte para RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: motor `zonos3` con servidor compatible con OpenAI (HTTP y WebSocket); el repositorio incluye pesos en safetensors y GGUF, lo que sugiere compatibilidad con runtimes GGUF, aunque no se detalla en la model card.
- Latencia y throughput estimados: no disponible. Se menciona streaming de baja latencia para TTS incremental, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (modelos omni audio-texto o TTS/ASR unificados). Los datos de parámetros, contexto y rendimiento de posibles competidores no figuran en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZONOS3-Small | 61B totales / ~3,8B activos | no disponible | Apache 2.0 | Hugging Face, Zyphra Cloud (próximamente) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado el informe técnico ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de datos ni el equilibrio entre idiomas.
- Riesgo de alucinación en tareas de ASR, traducción y QA sobre audio: no hay métricas publicadas que cuantifiquen la tasa de error por idioma.
- El soporte multilingüe es amplio en número de idiomas, pero no se detalla la calidad relativa por idioma; los idiomas de bajos recursos pueden rendir peor.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del códec ZAC 1 y de los pesos GGUF si se redistribuyen.
- Requiere GPU NVIDIA Hopper según la model card; el despliegue en hardware consumer no está documentado.
- La clonación de voz plantea riesgos de suplantación y uso indebido; no se describen mecanismos de marca de agua o mitigación en la información disponible.
- El modelo está en fase temprana: el repositorio muestra 0 descargas y 0 likes, y varios enlaces (arXiv, blog, Zyphra Cloud) aparecen como "coming soon".
- La longitud de contexto no está especificada, lo que dificulta planificar aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Zyphra/ZONOS3-Small
- GitHub (motor de inferencia y Studio UI): https://github.com/Zyphra/ZONOS3-Small
- Blog de Zyphra (próximamente): https://www.zyphra.com/our-work/zonos3-small
- Zyphra Cloud (próximamente): https://cloud.zyphra.com/models/zyphra/ZONOS3-Small
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
- arXiv (próximamente): https://arxiv.org/abs/TODO
