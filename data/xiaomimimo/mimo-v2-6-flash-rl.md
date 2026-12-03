# XiaomiMiMo/MiMo-V2.6-Flash-RL

## Resumen

MiMo-V2.6-Flash-RL es un modelo de lenguaje multimodal de tipo sparse MoE (mezcla de expertos dispersa) desarrollado por XiaomiMiMo, el laboratorio de IA de Xiaomi. Con 309B parametros totales y solo 15B activos por token, se posiciona como el checkpoint "efficiency-balanced" de la familia MiMo-V2.6, disenado para escalar el aprendizaje por refuerzo (RL) hacia la auto-mejora del modelo. El problema que aborda es la mejora de capacidades agenticas, de codigo y multimodales mediante un unico proceso de RL mixto (coding, agentes generales, vision y ciberseguridad) en lugar de entrenamientos separados por dominio.

La propuesta tecnica central es "You Only RL Once": un solo run de RL asincrono con GRPO sobre lotes muy grandes (1.568 prompts x 16 rollouts por paso) combinado con un sistema de grading agentico por grupos (GRS y GAR) que permite rankear soluciones correctas entre si y no solo validar exito/fracaso binario. Esto cierra un bucle de auto-mejora que empuja al modelo hacia rutas mas cortas y menos tokens por tarea. Ademas, incorpora un decodificador especulativo MTP de 5 capas y una destilacion on-policy multi-profesor (MOPD2) posterior al RL.

El modelo es nativo omnimodal (texto, imagen, video y audio) con una ventana de contexto de 1M de tokens, lo que lo hace adecuado para repositorios largos, trazas de herramientas y ejecuciones de agentes multi-sesion. Se distribuye bajo licencia MIT, lo que facilita su adopcion comercial, y esta disponible en Hugging Face y ModelScope con pesos en safetensors y cuantizacion FP8 de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE (Mixture of Experts) con backbone hibrido SWA; encoder de vision MiMo ViT de 681M (28 capas: 24 SWA + 4 Full); encoder de audio con AudioTokenizer de 308M + patch encoder de 127M; decodificador especulativo MTP de 5 capas |
| Parametros totales | 310.756.322.688 (309B) |
| Parametros activos | 15B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8-bit, FP8 (segun tags del repo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer sparse MoE con backbone hibrido que combina atencion de ventana deslizante (SWA) y atencion completa, optimizado para contexto largo de hasta 1M tokens. La parte multimodal se resuelve con encoders dedicados: un MiMo ViT de 681M parametros para vision (28 capas, 24 con SWA y 4 full) y un sistema de audio compuesto por un AudioTokenizer de 308M y un patch encoder de 127M. Para acelerar la decodificacion incorpora Multi-Token Prediction (MTP) con un decodificador especulativo de 5 capas. Solo 15B de los 309B parametros se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso equivalente.

El entrenamiento se centra en escalar el RL: un unico run mixto de GRPO totalmente asincrono con lotes de 1.568 prompts x 16 rollouts por paso y miles de millones de tokens por actualizacion. La innovacion clave es el Groupwise Agentic Grading: GRS (Groupwise Reward Synthesis) construye rubricas especificas por tarea offline a partir de rollouts contrastados y fusiona la calidad de la rubrica con los resultados de tests; GAR (Groupwise Advantage Redistribution) rankea trayectorias correctas online y redistribuye la ventaja hacia soluciones de mayor calidad. El RL se alinea con un cold start de auto-correccion (el modelo reescribe sus propios turnos desalineados) y con endurecimiento de entorno, cribado adversarial y verificacion cruzada para evitar reward hacking. Tras el RL mixto se aplica MOPD2 (Multi-Prefix Multi-Teacher On-Policy Distillation), que combina rollouts autonomos del estudiante con rollouts condicionados por prefijo de profesores y de SFT para extender capacidades a tareas dificiles de verificar. No se detalla en la informacion disponible el numero exacto de tokens de preentrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Codigo y agentes de codigo: resultados destacados en DeepSWE v1.1 (67.9), ProgramBench (26.0) y MiMo Code Bench (61.2).
- Vision: comprension de imagenes mediante el encoder MiMo ViT de 681M parametros.
- Video: capacidad de video-understanding segun los tags del modelo.
- Audio: procesamiento de audio mediante AudioTokenizer y patch encoder dedicados.
- Agentes generales y multi-step reasoning: Toolathlon-Verified (73.6), AutomationBench v1.0.6 (52.3), Terminal Bench 2.1 (87.6), OSWorld-Verified (80.8), JobBench (61.2).
- Ciberseguridad: evaluado en la seccion de cybersecurity de la model card (resultados no incluidos en la informacion proporcionada).
- Contexto largo: 1M tokens para repositorios, trazas de herramientas y sesiones multi-agente.
- Decodificacion especulativa MTP para reducir latencia.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede resolver tareas de ingenieria de software de extremo a extremo (DeepSWE v1.1: 67.9) e integrarse en pipelines de CI/CD para generar parches, ejecutar tests y corregir errores de forma autonoma, gracias a su soporte de tool calling y contexto de 1M tokens para repositorios completos.
- Automatizacion de escritorio y sistemas operativos: con OSWorld-Verified de 80.8 puede operar interfaces graficas y flujos de trabajo de escritorio, util para RPA avanzado y testing automatizado de aplicaciones.
- Agentes de terminal y DevOps: Terminal Bench 2.1 de 87.6 lo hace adecuado para tareas de administracion de sistemas, diagnostico de logs y ejecucion de comandos en entornos controlados.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo e incorporar imagenes o audio del usuario, lo que permite soporte tecnico con capturas de pantalla o notas de voz.
- Analisis de video y audio a gran escala: la combinacion de video-understanding y audio permite transcribir, resumir y extraer acciones de reuniones o grabaciones, con contexto suficiente para procesar sesiones largas.
- Investigacion en ciberseguridad: el entrenamiento RL mixto incluye tareas de ciberseguridad, lo que lo hace util para analisis de vulnerabilidades y respuesta a incidentes en entornos de laboratorio.
- Procesamiento de documentacion tecnica extensa: con 1M tokens puede ingerir manuales, especificaciones y bases de codigo completas para responder preguntas o generar documentacion derivada.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6 Pro | MiMo-V2.6 Flash | MiMo-V2.5 Pro | Claude Opus 5 | GPT-5.6 Sol | Claude Fable 5 |
|---|---|---|---|---|---|---|
| DeepSWE v1.1 | 71.9 | 67.9 | 19.0 | 74.0 | 73.0 | 70.0 |
| ProgramBench | 26.5 | 26.0 | 12.5 | 37.0 | 25.0 | 33.0 |
| MiMo Code Bench | 63.2 | 61.2 | 40.4 | 68.6 | 59.3 | - |
| AutomationBench v1.0.6 | 53.1 | 52.3 | 16.0 | 50.3 | 45.8 | 46.2 |
| Toolathlon-Verified | 76.9 | 73.6 | 49.1 | 80.6 | 74.9 | 77.9 |
| GDPval-AA 2.1 | 1673 | - | 1107 | 1708 | 1588 | 1595 |
| Agents' Last Exam | 31.6 | 27.6 | 13.2 | 31.6 | 30.8 | 25.7 |
| Terminal Bench 4.0 | 34.9 | 28.8 | 1.5 | 49.0 | 39.9 | 42.4 |
| Terminal Bench 2.1 | 89.9 | 87.6 | 65.2 | 89.1 | 88.8 | 84.3 |
| OSWorld-Verified | 82.0 | 80.8 | - | 83.4 | 83.0 | 86.0 |
| JobBench | 62.0 | 61.2 | 25.0 | 65.7 | 45.4 | 57.4 |

Los resultados de la seccion de ciberseguridad no estan completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 309B parametros totales y 15B activos, en FP8 se requiere aproximadamente 310 GB de VRAM solo para pesos, mas overhead de KV cache para contexto largo; en 8-bit similar. No cabe en GPUs de consumo.
- GPU recomendadas: para FP8 se necesitan multiples aceleradores de datacenter, como 4x H100 80GB o 8x A100 80GB; el contexto de 1M tokens incrementa sustancialmente la memoria de KV cache.
- Cabe en consumer GPU: no. El tamano del modelo (177.8 GB de repo) y los 309B parametros impiden su ejecucion en GPUs de consumo como RTX 4090.
- Opciones de despliegue: transformers con custom_code; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El decodificador especulativo MTP de 5 capas esta disenado para reducir latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | DeepSWE v1.1 | Terminal Bench 2.1 | OSWorld-Verified |
|---|---|---|---|---|---|---|
| MiMo-V2.6-Flash-RL | 309B totales / 15B activos | 1M | MIT | 67.9 | 87.6 | 80.8 |
| MiMo-V2.6-Pro-RL | no disponible | 1M | MIT | 71.9 | 89.9 | 82.0 |
| Claude Opus 5 | no disponible | no disponible | propietaria | 74.0 | 89.1 | 83.4 |
| GPT-5.6 Sol | no disponible | no disponible | propietaria | 73.0 | 88.8 | 83.0 |

La ventaja diferencial frente a los modelos propietarios es la licencia MIT y la disponibilidad de pesos, a costa de una ligera perdida de rendimiento en los benchmarks agenticos.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: como modelo generativo, puede producir contenido incorrecto, especialmente en tareas de verificacion abierta; el sistema de grading mitiga el reward hacking durante el entrenamiento, pero no elimina el riesgo en inferencia.
- Contexto: aunque soporta 1M tokens, el coste de memoria de KV cache es muy elevado y puede degradar el rendimiento practico en contextos extremos.
- Licencia: MIT permite uso comercial, pero se recomienda revisar los terminos de los encoders y componentes de terceros incluidos.
- Produccion: requiere infraestructura de datacenter; no es desplegable en hardware de consumo. No se confirman integraciones con servidores de inferencia populares.
- Ciberseguridad: el entrenamiento incluye tareas ofensivas; debe usarse con salvaguardas y en entornos controlados.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- ModelScope: https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Blog: https://mimo.xiaomi.com/mimo-v2-6
- Plataforma API: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Informe tecnico: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Repositorio GitHub: https://github.com/XiaomiMiMo/MiMo
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
