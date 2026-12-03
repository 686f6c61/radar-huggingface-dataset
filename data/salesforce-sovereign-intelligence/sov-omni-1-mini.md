# salesforce-sovereign-intelligence/SOV-Omni-1-Mini

## Resumen

SOV-Omni-1-Mini es un modelo de lenguaje audio-nativo de pesos abiertos desarrollado por Salesforce Sovereign Intelligence, disenado especificamente para construir agentes de voz. A diferencia de los asistentes de voz tradicionales basados en una cascada (reconocimiento de voz, transcripcion, modelo de lenguaje y sintesis de voz), este modelo procesa el habla directamente como embeddings de audio continuos, sin transcripcion intermedia, y responde con texto o llamadas a herramientas estructuradas.

El modelo combina un codificador de audio Whisper large-v3-turbo (con adaptadores LoRA) con un modelo de lenguaje Gemma 4 31B, unidos mediante un proyector audio SwiGLU y un apilamiento de 8 frames. Cuenta con 31.400 millones de parametros totales y una ventana de contexto de 32.000 tokens, lo que permite procesar turnos de audio de hasta aproximadamente 87 minutos. Su licencia Apache 2.0 facilita el despliegue en infraestructura propia, algo relevante para empresas que necesitan control sobre sus datos de audio.

La propuesta diferencial es la preservacion de las capacidades de texto del modelo base (el LLM se mantiene congelado durante el entrenamiento de audio) junto con un entrenamiento orientado a la completacion de tareas en entornos simulados de atencion al cliente. Incorpora un router de razonamiento opcional que decide por turno si el modelo debe razonar antes de responder, manteniendo la latencia baja en turnos rutinarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Whisper large-v3-turbo (+ LoRA) con apilamiento de 8 frames, proyector audio SwiGLU y LLM Gemma 4 31B |
| Parametros totales | 31.387.279.676 (31,4B, incluyendo codificador de audio y proyector) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | no disponible (entrenado y publicado en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal audio-texto que acopla un codificador de audio Whisper large-v3-turbo a un LLM Gemma 4 31B. El audio se ingresa a 16 kHz, se procesa en el codificador a 50 frames por segundo y, tras el apilamiento de 8 frames, se reduce a aproximadamente 6,25 embeddings de audio por segundo (375 tokens de audio por minuto). Un proyector SwiGLU traduce estos embeddings al espacio del LLM. La interfaz de audio es ligera: aproximadamente 54 millones de parametros entrenables (53M del proyector mas un LoRA de rango 8 en Whisper).

El LLM base se mantiene congelado durante las etapas de entrenamiento de audio, lo que preserva el comportamiento de texto original de Gemma 4 31B. El modelo fue entrenado en entornos simulados de atencion al cliente con sus propias politicas, herramientas y bases de datos, orientado a la completacion de tareas multi-paso a lo largo de una conversacion. La interfaz de audio se ajusto con ingles acentuado para mejorar la robustez ante acentos poco representados en los datos publicos de habla. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Dialogo hablado y respuesta a preguntas orales directamente desde audio, sin transcripcion intermedia.
- Llamadas a herramientas y funciones estructuradas a partir del habla (tool calling / function calling).
- Ejecucion de agentes de voz multi-turno orientados a la completacion de tareas.
- Razonamiento opcional mediante un router de razonamiento que decide por turno si conviene razonar antes de responder.
- Manejo preciso de identificadores hablados (direcciones de correo, IDs de cuenta, nombres), incluyendo correcciones del usuario.
- Robustez ante acentos en ingles.
- Conservacion de las capacidades de texto del modelo base Gemma 4 31B.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Atencion al cliente automatizada por voz: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.000 tokens, procesando el audio del usuario directamente y emitiendo llamadas a herramientas para consultar pedidos, cuentas o bases de datos.
- Agentes de voz para soporte tecnico: con entrenamiento en entornos simulados de atencion al cliente, puede seguir politicas y ejecutar flujos multi-paso (diagnostico, escalado, resolucion) a lo largo de una conversacion.
- Captura de datos sensibles por voz: su capacidad para manejar identificadores hablados (emails, IDs, nombres con correcciones) lo hace adecuado para procesos de verificacion o alta de clientes por telefono.
- Automatizacion de reservas y pedidos: mediante tool calling desde el habla, puede invocar funciones de reserva, consulta de disponibilidad o creacion de pedidos en sistemas backend.
- Asistentes de voz para entornos con acentos diversos: el ajuste en ingles acentuado permite desplegarlo en mercados con alta variabilidad de acentos sin depender de un ASR externo.
- Despliegue en infraestructura propia con requisitos de privacidad: al ser Apache 2.0 y ejecutable en una sola GPU H100/H200, permite mantener los datos de audio dentro de la organizacion.
- Integracion en pipelines con vLLM: el servidor compatible con OpenAI permite conectar el modelo a orquestadores de agentes existentes y a sistemas de gestion de conversaciones.

## Benchmarks y rendimiento

| Benchmark | Que mide | SOV-Omni-1-Mini | Fuente |
|---|---|---|---|
| Audio MultiChallenge | Capacidad conversacional multi-turno desde audio | 59,69 ± 4,13 | Scale AudioMC leaderboard |
| Big Bench Audio | Razonamiento sobre preguntas habladas | 97,0% (#1 open-weight de EE. UU.) | Artificial Analysis |
| τ-Voice | Completacion de tareas en conversaciones de agente de voz (Pass^1) | 72,9% (#1 open-weight) | τ-Voice leaderboard (Sierra) |
| VoiceBench | Seguimiento de instrucciones habladas y seguridad | 90,60 (#1) | VoiceBench leaderboard |

## Requisitos de hardware

- VRAM estimada para inferencia: 62,8 GB en BF16 para los pesos, mas espacio para la cache KV a 32k de contexto.
- GPU recomendadas: una NVIDIA H100 u H200 de 80 GB es suficiente para ejecutar el modelo en BF16 con contexto completo.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.) en BF16; no se dispone de informacion sobre cuantizaciones que permitan reducir el requisito.
- Opciones de despliegue: vLLM (recomendado, con soporte nativo de UltravoxModel desde vLLM >= 0.32.0) y Hugging Face Transformers (>= 5.14).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos alternativos de la misma categoria en la informacion proporcionada. El modelo se posiciona como el numero 1 open-weight en τ-Voice, VoiceBench y Big Bench Audio (entre modelos open-weight de EE. UU.), segun las fuentes citadas en la model card.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de razonamiento complejo o con audio degradado.
- El rendimiento depende de la calidad del audio de entrada (16 kHz); ruido o solapamiento pueden degradar el reconocimiento.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso del modelo base Gemma 4 31B y de Whisper large-v3-turbo, que pueden imponer restricciones adicionales.
- Requiere hardware de gama alta (H100/H200 de 80 GB) para inferencia en BF16; no se documentan opciones de cuantizacion para hardware mas modesto.
- El modelo esta optimizado para dominios de atencion al cliente simulados; su comportamiento fuera de esos escenarios puede ser menos fiable.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento detallados ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini
- Blog de lanzamiento: https://huggingface.co/blog/salesforce-sovereign-intelligence/sov-omni-1-mini
- Coleccion de modelos de voz: https://huggingface.co/collections/salesforce-sovereign-intelligence/speech-models
- Leaderboard Scale AudioMC: https://labs.scale.com/leaderboard/audiomc
- Artificial Analysis (speech-to-speech): https://artificialanalysis.ai/speech-to-speech
- Leaderboard τ-Voice (Sierra): https://taubench.com/leaderboard/?benchmark=voice
- Leaderboard VoiceBench: https://matthewcym.github.io/VoiceBench/
