# Sakhavatcom/baymax-voice-lite

## Resumen

BAYMAX-X Persian voice server (lite) es un servidor de voz en miniatura publicado por el usuario Sakhavatcom bajo licencia MIT, diseñado para dar soporte de asistente conversacional en persa al robot BAYMAX-X, cuyo cliente es un dispositivo ESP32 con micrófono y altavoz. No se trata de un modelo de pesos entrenado por el autor, sino de una pieza de infraestructura que orquesta servicios externos: reconocimiento automático del habla con Groq Whisper en persa, razonamiento con un LLM servido por Groq (Qwen3 y modelos gpt-oss como alternativas) y síntesis de voz neuronal con Edge TTS en la variante fa-IR, entregando audio PCM16 a 16 kHz al cliente.

La relevancia del proyecto está en su extrema ligereza: el servidor completo funciona en aproximadamente 60 MB de RAM, sin dependencias de PyTorch ni FFmpeg, apoyándose en aiohttp, edge-tts y miniaudio. Esto lo hace apto para entornos embebidos, contenedores pequeños o dispositivos de bajo coste que actúan como puente entre hardware doméstico y APIs en la nube.

El repositorio ocupa 0,1 GB y no incluye secretos. La autenticación se realiza mediante HMAC con token bearer sobre el endpoint WebSocket compatible con el protocolo xiaozhi v1, lo que permite integrarlo con clientes ya existentes de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Servidor de orquestación de voz (no es un modelo de pesos); pipeline ASR → LLM → TTS sobre aiohttp |
| Parametros totales | no disponible (no contiene pesos propios) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del LLM remoto de Groq) |
| Tipos de cuantizacion | no aplica (inferencia delegada a APIs externas) |
| Idiomas soportados | Persa (fa) en ASR y TTS; el LLM remoto puede responder en otros idiomas según su propia cobertura |
| Licencia | MIT |
| Formato de pesos | no disponible (no distribuye pesos; el repo contiene código del servidor) |

## Arquitectura y entrenamiento

El proyecto no entrena ningún modelo. Su arquitectura es la de un servidor asíncrono construido sobre aiohttp que expone un endpoint WebSocket compatible con xiaozhi v1 (`wss://<host>/xiaozhi/v1/`) protegido con autenticación HMAC bearer, además de un endpoint `GET /health` para monitorización. El flujo de procesamiento encadena tres etapas: transcripción del audio entrante con Groq Whisper en persa, generación de respuesta con un LLM de Groq (Qwen3 como principal, con modelos gpt-oss como alternativas configurables) que puede invocar herramientas MCP del dispositivo, y síntesis de voz con Edge TTS en la voz fa-IR, devolviendo PCM16 mono a 16 kHz.

La innovación técnica principal es la reducción de dependencias: se eliminan PyTorch y FFmpeg, y el consumo se mantiene en torno a 60 MB de RAM gracias al uso de miniaudio para el manejo de audio y edge-tts para la síntesis. La configuración se realiza íntegramente mediante variables de entorno (`GROQ_API_KEY` y `BAYMAX_SECRET` obligatorias; `PORT`, `LLM_MODELS`, `ASR_MODEL`, `TTS_VOICE`, `AUTH_ENABLED`, `GOOGLE_ASR_API_KEY` y `AUTH_MAX_AGE_SECONDS` opcionales, con caducidad de autenticación por defecto de 900 segundos). No se documenta ningún proceso de entrenamiento, ajuste fino ni datos de entrenamiento propios.

## Capacidades

- Conversación por voz de extremo a extremo en persa: captura de audio del ESP32, transcripción, generación de respuesta y reproducción sintetizada.
- Reconocimiento automático del habla en persa mediante Groq Whisper, con posibilidad de usar Google ASR como alternativa si se configura la clave correspondiente.
- Generación de respuestas con LLM remoto (Qwen3 y alternativas gpt-oss), incluyendo razonamiento multi-turno dentro de los límites del modelo remoto.
- Invocación de herramientas MCP del dispositivo, lo que permite al asistente ejecutar acciones sobre el robot o el entorno conectado.
- Síntesis de voz neuronal en fa-IR con Edge TTS y salida PCM16 a 16 kHz, formato directamente consumible por el cliente ESP32.
- Autenticación HMAC con token bearer y caducidad configurable para el canal WebSocket.
- Ejecución en entornos de recursos muy limitados (aproximadamente 60 MB de RAM), sin necesidad de GPU.

## Casos de uso

- Robot de compañía doméstico: el servidor actúa como cerebro conversacional del BAYMAX-X, recibiendo audio del ESP32 y devolviendo voz sintetizada en persa, con un consumo de memoria que permite alojarlo en una Raspberry Pi o un contenedor pequeño junto al resto de servicios del hogar.
- Asistente de voz para personas mayores o con movilidad reducida: la combinación de ASR en persa y TTS neuronal permite interacción manos libres en el idioma nativo del usuario, con respuestas habladas claras y latencia dependiente de las APIs de Groq.
- Control de dispositivos mediante lenguaje natural: gracias a las herramientas MCP del dispositivo, el asistente puede traducir órdenes habladas en acciones concretas sobre el robot o periféricos conectados, sin que el cliente ESP32 tenga que implementar lógica de intención.
- Prototipado rápido de interfaces de voz: al no requerir GPU ni pesos locales, un desarrollador puede desplegar el servidor en minutos con una clave de Groq y validar un flujo completo de voz antes de invertir en infraestructura propia.
- Kiosco o punto de información interactivo: el endpoint WebSocket compatible con xiaozhi permite conectar clientes de ese ecosistema y ofrecer atención hablada en persa en ferias, comercios o espacios públicos con hardware de bajo coste.
- Educación y accesibilidad lingüística: útil como base para aplicaciones de práctica conversacional en persa o para dar soporte de voz a herramientas que solo ofrecen texto, reutilizando el pipeline ASR-LLM-TTS con cambios mínimos de configuración.
- Integración en domótica autoalojada: al ejecutarse en un contenedor ligero y autenticarse con HMAC, encaja en despliegues domésticos que ya orquestan servicios con Docker y exponen un único punto de entrada WebSocket.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de latencia, throughput, WER del ASR ni evaluaciones de calidad de la síntesis.

## Requisitos de hardware

- VRAM: no requiere GPU; el servidor funciona íntegramente en CPU.
- RAM estimada: aproximadamente 60 MB para el proceso del servidor, según la model card.
- GPU recomendadas: ninguna; la inferencia de ASR y LLM se delega a las APIs de Groq y la síntesis a Edge TTS.
- Cabe en cualquier dispositivo consumer: Raspberry Pi, mini-PC, contenedor Docker en un NAS o incluso un VPS de gama baja, siempre que tenga conectividad saliente a Groq y a los servicios de Edge TTS.
- Opciones de despliegue: ejecución directa como servicio Python con aiohttp; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI porque no hay pesos locales que servir.
- Latencia y throughput: no disponibles; dependen de la red y de los tiempos de respuesta de Groq y Edge TTS, no del hardware local.
- Requisitos de red: conexión saliente HTTPS/WSS a los servicios de Groq y de síntesis de voz; el cliente ESP32 debe poder alcanzar el endpoint WebSocket del servidor.

## Comparativa con modelos similares

| Proyecto | Tipo | Pesos propios | Idiomas | Licencia | Requisitos |
|---|---|---|---|---|---|
| BAYMAX-X Persian voice server (lite) | Servidor de orquestación de voz | No | Persa (ASR/TTS) | MIT | ~60 MB RAM, CPU, APIs externas |
| Whisper (OpenAI) | Modelo ASR | Sí | Multilingüe | MIT | GPU recomendada, pesos locales |
| Piper TTS | Modelo TTS | Sí | Multilingüe | MIT | CPU, pesos locales |
| Servidores xiaozhi genéricos | Servidor de voz | No | Configurable | Variable | Depende de la implementación |

La comparación directa con modelos de pesos no es significativa, ya que este proyecto no compite en la capa de modelo sino en la de integración. Frente a soluciones autoalojadas con Whisper y Piper, la propuesta de Sakhavatcom sacrifica privacidad y control total a cambio de un consumo de memoria dos órdenes de magnitud menor y cero gestión de pesos.

## Limitaciones y advertencias

- Dependencia crítica de servicios externos: sin conectividad a Groq y a Edge TTS el asistente deja de funcionar; no hay inferencia local de respaldo.
- Privacidad: el audio del usuario se envía a Groq para transcripción y el texto a un LLM remoto, lo que puede ser inadecuado para entornos con requisitos de confidencialidad.
- Cobertura lingüística limitada: el pipeline está afinado para persa (ASR fa y voz fa-IR); el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: las respuestas provienen de un LLM remoto sin mecanismos de verificación documentados; las acciones MCP deben validarse en el lado del dispositivo.
- Proyecto con cero descargas y cero likes en el momento de la consulta, sin benchmarks ni evaluaciones publicadas; la madurez y el mantenimiento no están contrastados.
- La caducidad de autenticación por defecto (900 segundos) puede requerir ajustes en sesiones largas; una configuración laxa de `AUTH_MAX_AGE_SECONDS` amplía la ventana de exposición del token.
- Las claves (`GROQ_API_KEY`, `BAYMAX_SECRET`) deben gestionarse como secretos del host; la model card indica que no se almacenan en el repositorio, pero un despliegue descuidado podría filtrarlas.
- Licencia MIT: permite uso comercial y modificación, pero el proyecto se apoya en términos de servicio de terceros (Groq, Edge TTS) que deben revisarse por separado.
- No apto como modelo de propósito general: no genera texto por sí mismo ni puede evaluarse con benchmarks estándar de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Sakhavatcom/baymax-voice-lite
- Groq (proveedor de ASR y LLM): https://groq.com
- Edge TTS (síntesis neuronal): https://github.com/rany2/edge-tts
- aiohttp: https://docs.aiohttp.org
- miniaudio (binding de Python): https://github.com/irmen/pyminiaudio
- Ecosistema xiaozhi (protocolo compatible): https://github.com/78/xiaozhi-esp32
