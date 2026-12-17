# vietnqai/deploy-voice-omni

## Resumen

OmniVoice es un servidor de síntesis de voz (TTS) con clonación de voz, empaquetado como aplicación Gradio y desplegable mediante Docker Compose. El repositorio analizado, `vietnqai/deploy-voice-omni`, no contiene pesos de modelo propios: es una capa de despliegue que orquesta dos modelos de terceros descargados desde Hugging Face, `k2-fsa/OmniVoice` (modelo TTS con clonación de voz) y `openai/whisper-large-v3-turbo` (reconocimiento automático de voz, empleado presumiblemente para transcribir el audio de referencia).

La relevancia del proyecto radica en que expone una API compatible con el endpoint `POST /v1/audio/speech` de OpenAI, lo que permite sustituir directamente el servicio de TTS de OpenAI en aplicaciones existentes sin modificar el código cliente. La model card declara soporte para más de 600 idiomas y una GPU NVIDIA con al menos 20 GB de VRAM como requisito de hardware.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento del modelo subyacente en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una capa de despliegue sobre `k2-fsa/OmniVoice` y `openai/whisper-large-v3-turbo`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | la model card declara "600+ languages"; no se detalla la lista |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los pesos se descargan del Hub en tiempo de ejecución a `~/.cache/huggingface`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura del modelo TTS subyacente (`k2-fsa/OmniVoice`): no se indica si emplea un modelo autorregresivo de tokens de audio, un modelo de difusión, un flujo normalizador o una arquitectura híbrida. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

Lo que sí describe la documentación es la arquitectura del sistema de servicio: un contenedor Docker que carga ambos modelos en una GPU NVIDIA con CUDA 12.8 o superior, expone un endpoint HTTP compatible con OpenAI y aplica batching dinámico de peticiones. Los parámetros configurables del servidor son `MAX_BATCH_SIZE` (valor por defecto 8), `BATCH_WAIT_MS` (100 ms de ventana de agrupación) y `REF_CACHE_SIZE` (32 voces de referencia en caché), lo que indica que el sistema agrupa peticiones concurrentes antes de invocar la generación y cachea los embeddings de las voces de referencia para evitar recalcularlos en cada petición.

## Capacidades

- Síntesis de voz (TTS) con clonación de voz a partir de un audio de referencia (`ref_audio`) y, opcionalmente, su transcripción (`ref_text`).
- Soporte declarado de más de 600 idiomas, sin listado detallado.
- API compatible con OpenAI en el endpoint `POST /v1/audio/speech`, con salida en formato WAV.
- Endpoint de salud (`GET /health`) para comprobaciones de disponibilidad.
- Batching dinámico de peticiones concurrentes con ventana de espera configurable.
- Caché de voces de referencia con tamaño configurable.
- Referencias de audio locales (montadas en `./ref_audio/` dentro del contenedor) o remotas por URL.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni modo de razonamiento explícito.

## Casos de uso

- Sustitución directa del TTS de OpenAI: al exponer `POST /v1/audio/speech` con el mismo contrato, una aplicación que ya consuma la API de OpenAI puede apuntar a este servidor cambiando únicamente la URL base, sin reescribir el cliente.
- Audiolibros y narración de contenido largo: el modelo admite clonación de voz a partir de una muestra de referencia, lo que permite mantener una voz consistente en la narración de documentos extensos; la caché de voces de referencia (`REF_CACHE_SIZE`) evita recalcular el embedding del locutor en cada fragmento.
- Atención al cliente con voz sintética: el batching dinámico (`MAX_BATCH_SIZE` 8, ventana de 100 ms) permite atender varias peticiones concurrentes en una sola pasada de generación, adecuado para picos de llamadas en un centro de contacto automatizado.
- Localización de contenido a más de 600 idiomas: la cobertura declarada permite generar la misma locución en múltiples idiomas con una voz de referencia común, útil en pipelines de doblaje o subtitulado automatizado.
- Generación de avisos y notificaciones personalizadas: integración en sistemas de mensajería o IVR donde se sintetiza texto dinámico con una voz de marca registrada previamente clonada.
- Prototipado de asistentes de voz: el despliegue con Docker Compose y la API estándar reducen el tiempo de puesta en marcha de un entorno de pruebas con GPU, sin necesidad de entrenar ni ajustar el modelo.
- Investigación en síntesis de voz multilingüe: el servidor expone de forma reproducible el pipeline completo (audio de referencia, transcripción con Whisper, generación TTS) para experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS, WER, RTF ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM: la documentación exige una GPU NVIDIA con al menos 20 GB de VRAM. No se desglosa cuánto corresponde a `k2-fsa/OmniVoice` y cuánto a `openai/whisper-large-v3-turbo`.
- GPU recomendadas: no se especifican modelos concretos; el requisito es NVIDIA con soporte de CUDA 12.8 o superior y al menos 20 GB de VRAM (lo que excluye GPUs consumer de 8, 12 y 16 GB, y deja fuera también la RTX 4090 de 24 GB solo si el consumo real se acerca al límite; la documentación no confirma compatibilidad con ella).
- Cabe en GPU consumer: no disponible; el umbral de 20 GB deja fuera la mayoría de tarjetas consumer, y no se confirma el funcionamiento en RTX 4090.
- Opciones de despliegue: Docker + Docker Compose v2 + nvidia-container-toolkit. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los parámetros de batching (`MAX_BATCH_SIZE` 8, `BATCH_WAIT_MS` 100) sugieren un diseño orientado a throughput bajo carga concurrente, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo subyacente que permitan una comparación cuantitativa. A nivel de sistema de servicio, la alternativa más directa es la API TTS de OpenAI, con la que este proyecto es compatible a nivel de contrato HTTP; sin embargo, no se han publicado métricas comparativas de calidad de audio, latencia ni cobertura de idiomas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice (via `vietnqai/deploy-voice-omni`) | no disponible | no disponible | no disponible | apache-2.0 | repositorio de despliegue en Hugging Face |
| `k2-fsa/OmniVoice` | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| `openai/whisper-large-v3-turbo` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| API TTS de OpenAI | no disponible | no disponible | no disponible | propietaria | servicio comercial |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de entrenamiento: es únicamente una capa de despliegue. Cualquier evaluación de calidad debe hacerse sobre `k2-fsa/OmniVoice`, cuyos detalles no se documentan aquí.
- La licencia apache-2.0 declarada corresponde al repositorio de despliegue; no se confirma que los modelos descargados (`k2-fsa/OmniVoice`, `openai/whisper-large-v3-turbo`) compartan esa licencia. Es necesario verificar las licencias de ambos antes de un uso comercial.
- El requisito de 20 GB de VRAM limita el despliegue a GPUs de gama alta o de datacenter; no hay cuantizaciones documentadas que reduzcan ese umbral.
- No se documentan sesgos, tasas de alucinación ni comportamiento del modelo en idiomas de bajos recursos, pese a la afirmación de cobertura de más de 600 idiomas.
- La clonación de voz plantea riesgos de uso indebido (suplantación de identidad, deepfakes de audio); la documentación no menciona mecanismos de consentimiento, marcas de agua ni filtros.
- La model card está redactada parcialmente en vietnamita, lo que puede dificultar el mantenimiento a equipos que no manejen ese idioma.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni de mantenimiento continuado.
- No se especifica el formato exacto de salida más allá de WAV ni los parámetros de muestreo disponibles (frecuencia, codec, duración máxima).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vietnqai/deploy-voice-omni
- Modelo TTS subyacente: https://huggingface.co/k2-fsa/OmniVoice
- Modelo ASR empleado para transcripción: https://huggingface.co/openai/whisper-large-v3-turbo
- Guía de instalación de nvidia-container-toolkit: https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html
