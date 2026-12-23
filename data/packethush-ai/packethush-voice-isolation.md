# packethush-ai/packethush-voice-isolation

## Resumen

packethush-voice-isolation es un modelo comercial de aislamiento de voz y cancelación de ruido desarrollado por packethush-ai, diseñado específicamente para llamadas telefónicas y agentes de voz. Su función es conservar la voz del interlocutor principal y eliminar otras voces y ruido de fondo antes de pasar la señal a un sistema de reconocimiento automático del habla (ASR). Se distribuye como pipeline de audio a audio con soporte para audio mono de 8 o 16 kHz en formatos PCM, μ-law y A-law.

El modelo funciona en modo streaming causal con tramas de 20 ms y añade un retardo de solo 12 ms a 8 kHz y 16 ms a 16 kHz, lo que lo hace apto para conversaciones en tiempo real. Se ejecuta íntegramente en CPU, sin necesidad de GPU, y según el autor puede gestionar 320 llamadas simultáneas a 8 kHz en un servidor de 8 vCPU (AWS c7i.2xlarge). Los pesos no están publicados en el repositorio de Hugging Face: se obtienen a través del SDK comercial, con una prueba gratuita de 10.000 minutos durante 30 días.

La relevancia del modelo radica en su enfoque en un problema concreto y medible: en entornos telefónicos con ruido y voces de fondo, el error de palabra (WER) de los sistemas ASR se dispara. El autor publica un benchmark abierto en hindi que muestra reducciones sustanciales del WER tras aplicar el filtro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio a audio en streaming causal) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (procesamiento por tramas de 20 ms en streaming) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi), inglés (en) |
| Licencia | packethush-commercial (licencia comercial propietaria, etiquetada como "other") |
| Formato de pesos | No disponible (los pesos no están en el repositorio; se distribuyen mediante SDK) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo, el número de parámetros, el volumen o composición de los datos de entrenamiento, ni si se emplearon técnicas como RLHF o DPO. La model card únicamente describe el comportamiento externo: un filtro causal de audio a audio que procesa tramas de 20 ms y produce una señal limpia con un retardo de 12 ms a 8 kHz y 16 ms a 16 kHz.

La innovación técnica destacable es su eficiencia: funciona en CPU sin GPU y soporta cientos de llamadas concurrentes en un solo servidor, lo que reduce costes de infraestructura frente a soluciones basadas en GPU. El SDK está disponible en Python, Go, Rust, C y FreeSWITCH, con integraciones para los frameworks de agentes de voz Pipecat y LiveKit Agents.

## Capacidades

- Aislamiento de voz: conserva la voz del interlocutor principal y elimina voces de fondo.
- Cancelación de ruido: reduce ruido ambiental antes del ASR.
- Procesamiento en streaming causal con tramas de 20 ms.
- Soporte de audio mono a 8 kHz y 16 kHz en PCM, μ-law y A-law.
- Ejecución en CPU sin GPU, con soporte para Linux x86-64, Linux ARM64 y macOS en Apple silicon.
- Integración con frameworks de agentes de voz (Pipecat, LiveKit Agents).
- SDKs en Python, Go, Rust, C y FreeSWITCH.
- Capacidad de 320 llamadas concurrentes a 8 kHz en un servidor de 8 vCPU.
- Idiomas soportados: hindi e inglés.

## Casos de uso

- Atención al cliente telefónica: el modelo se sitúa antes del ASR para limpiar la señal del cliente en llamadas con ruido de fondo o voces cercanas, reduciendo el WER y las transcripciones erróneas en centros de contacto.
- Agentes de voz en producción: integrado mediante Pipecat o LiveKit Agents, filtra el audio entrante en tiempo real (12-16 ms de retardo) antes de que el agente procese la intención del usuario.
- Transcripción de llamadas en hindi e inglés: mejora la calidad de las transcripciones en entornos ruidosos, como se demuestra en el benchmark abierto en hindi con reducción del WER de 0,709 a 0,488.
- Telefonía sobre VoIP y FreeSWITCH: el SDK para FreeSWITCH permite insertar el filtro directamente en la pasarela telefónica sin cambiar la infraestructura existente.
- Despliegue de bajo coste en CPU: al no requerir GPU y soportar 320 llamadas por servidor de 8 vCPU, es adecuado para operaciones con alto volumen de llamadas y presupuesto de infraestructura limitado.
- Grabación y análisis posterior de llamadas: limpiar el audio antes de almacenarlo o transcribirlo reduce el ruido y las voces cruzadas en los datasets de análisis.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados en la model card:

Benchmark de 1.152 llamadas en hindi a 8 kHz con una segunda voz entre 0 y 15 dB por debajo del interlocutor, transcritas con Deepgram nova-3:

| Metrica | Antes | Despues |
|---|---|---|
| Word error rate (WER) | 0,709 | 0,488 |
| Palabras que el interlocutor nunca dijo, por llamada | 17,9 | 6,5 |

Open Call Benchmark (hindi), 104 interlocutores, cada uno escuchado de cuatro formas, SDK 0.6.3:

| Condicion | WER antes | WER despues |
|---|---|---|
| Solo el interlocutor | 0,202 | 0,209 |
| Con ruido | 0,379 | 0,369 |
| Con una segunda voz | 0,474 | 0,283 |
| Con ambas | 0,482 | 0,425 |

No se han publicado resultados de benchmarks en inglés ni comparativas con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU sin GPU.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en consumer GPU: no aplica (ejecución en CPU).
- Capacidad: 320 llamadas concurrentes a 8 kHz en un servidor de 8 vCPU (AWS c7i.2xlarge).
- Plataformas soportadas: Linux x86-64, Linux ARM64 y macOS en Apple silicon.
- Opciones de despliegue: SDK propio (Python, Go, Rust, C, FreeSWITCH) e integraciones con Pipecat y LiveKit Agents.
- Latencia: 12 ms de retardo añadido a 8 kHz y 16 ms a 16 kHz, con tramas de 20 ms.
- Throughput: 320 llamadas simultáneas a 8 kHz por servidor de 8 vCPU según el autor.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo pertenece a la categoría de filtros de mejora de voz y cancelación de ruido para telefonía y agentes de voz, pero no se dispone de especificaciones ni resultados de alternativas para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio de Hugging Face; el acceso requiere el SDK comercial y una clave de licencia (PACKETHUSH_LICENSE_KEY).
- La licencia es comercial propietaria (packethush-commercial), con restricciones de uso que deben consultarse antes de un despliegue en producción.
- Los idiomas soportados declarados son hindi e inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Los benchmarks publicados son únicamente en hindi; no hay resultados en inglés en la información disponible.
- No se dispone de información sobre arquitectura, parámetros ni datos de entrenamiento, lo que limita la evaluación técnica independiente.
- En el benchmark open call, el WER empeora ligeramente cuando el interlocutor está solo (de 0,202 a 0,209), lo que sugiere una posible degradación leve de la señal limpia.
- El modelo está orientado a audio telefónico de 8-16 kHz; no se indica soporte para audio de banda ancha ni para otras tareas de audio.
- Riesgo de alucinación del ASR posterior: aunque el filtro reduce las palabras inventadas (de 17,9 a 6,5 por llamada), no las elimina por completo.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, coherente con la ausencia de pesos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/packethush-ai/packethush-voice-isolation
- Sitio web: https://packethush.ai
- Demo de audio: https://packethush.ai/hear
- Prueba gratuita: https://packethush.ai/access
- Benchmarks: https://packethush.ai/benchmarks
- Precios: https://packethush.ai/pricing
- Guía de integración Pipecat y LiveKit: https://packethush.ai/integrations/freeswitch-livekit-pipecat
- Repositorio Pipecat: https://github.com/packethush-ai/pipecat-packethush
- Repositorio LiveKit Agents: https://github.com/packethush-ai/livekit-plugins-packethush
- Dataset Open Call Benchmark (hindi): https://huggingface.co/datasets/packethush-ai/open-call-hindi-v1
