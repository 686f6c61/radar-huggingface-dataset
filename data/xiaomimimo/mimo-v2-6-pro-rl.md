# XiaomiMiMo/MiMo-V2.6-Pro-RL

## Resumen

MiMo-V2.6-Pro-RL es el checkpoint insignia de la serie MiMo-V2.6, desarrollada por XiaomiMiMo (Xiaomi). Se trata de un modelo multimodal nativo de tipo Mixture of Experts (MoE) disperso con 1,02 billones de parametros totales y 42.000 millones de parametros activos por token, disenado para escalar el aprendizaje por refuerzo (RL) hacia la auto-mejora. El modelo integra texto, imagen, video y audio en una unica arquitectura y soporta una ventana de contexto de 1 millon de tokens, pensada para repositorios largos, trazas de herramientas y ejecuciones de agentes multi-sesion.

La propuesta central del modelo es lo que el autor denomina "You Only RL Once": una unica ejecucion de RL mixta que cubre codigo, agentes generales, tareas visuales y ciberseguridad, en lugar de ejecuciones separadas por dominio. Sobre esa base se anaden mecanismos de calificacion agentica por grupos (GRS y GAR) que permiten ordenar soluciones que ya han pasado el filtro binario de exito/fracaso, y una destilacion on-policy multi-profesor (MOPD2) posterior al RL.

El modelo es relevante ahora porque combina tres tendencias de la frontera: modelos omni-modales con contexto extremo, RL a gran escala con senal de recompensa enriquecida y licencia MIT sobre pesos abiertos. Con 33.873 descargas y 814 likes en Hugging Face, y un repositorio de 573,5 GB, esta orientado a despliegues de investigacion y produccion que requieren agentes de horizonte largo con percepcion multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE (Mixture of Experts) con backbone hibrido SWA; codificadores omni (vision y audio) y bloques MTP |
| Parametros totales | 1.024.216.603.392 (1,02 T) |
| Parametros activos | 42.000 millones (42 B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit y FP8 (segun tags del repositorio); no se detallan otras variantes |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado) |
| Encoder de vision | MiMo ViT de 681 M de parametros (28 capas: 24 SWA + 4 Full) |
| Encoder de audio | AudioTokenizer de 308 M + patch encoder de audio de 127 M |
| Decodificador especulativo | Multi-Token Prediction (MTP) de 5 capas |
| Tamano del repositorio | 573,5 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa con un backbone hibrido que combina atencion de ventana deslizante (SWA) y atencion completa: el encoder de vision MiMo ViT tiene 28 capas, de las cuales 24 son SWA y 4 son Full. A esto se suman un tokenizador de audio de 308 M de parametros y un patch encoder de audio de 127 M, lo que permite procesar las cuatro modalidades de forma nativa. La generacion se acelera mediante un decodificador especulativo MTP de 5 capas.

El entrenamiento se articula en torno al escalado del RL. La fase principal es una ejecucion unica de RL mixta sobre codigo, agentes generales, tareas visuales y ciberseguridad, con tareas y multiples harness mezclados en el mismo lote para que las capacidades se refuercen entre si y las estrategias se transfieran a harness no vistos durante el entrenamiento. El algoritmo es GRPO (Group Relative Policy Optimization) totalmente asincrono, con lotes de 1.568 prompts x 16 rollouts por paso y miles de millones de tokens por actualizacion. La senal de recompensa se enriquece con Groupwise Reward Synthesis (GRS), que construye rubricas especificas de tarea offline a partir de rollouts contrastados y las fusiona con los resultados de tests, y Groupwise Advantage Redistribution (GAR), que ordena online las trayectorias exitosas y desplaza la ventaja hacia las soluciones de mayor calidad, favoreciendo caminos mas cortos y menos tokens por tarea. El alineamiento parte de un arranque en frio de auto-correccion, con endurecimiento del entorno, cribado adversarial y verificaciones cruzadas de verificadores para evitar el reward hacking. Finalmente, MOPD2 combina rollouts autonomos del estudiante con rollouts de un solo turno condicionados por prefijo (Teacher-Prefix y SFT-Prefix) para extender capacidades a tareas dificiles de verificar.

## Capacidades

- Generacion de texto y razonamiento de horizonte largo con hasta 1 millon de tokens de contexto.
- Comprension de imagen y video mediante el encoder MiMo ViT.
- Comprension de audio mediante el tokenizador y el patch encoder dedicados.
- Generacion de codigo y resolucion de tareas de ingenieria de software en entornos reales (DeepSWE, ProgramBench, MiMo Code Bench).
- Uso de herramientas y function calling en entornos de agentes (Toolathlon, AutomationBench, Terminal Bench).
- Razonamiento agentico multi-paso y ejecucion autonoma en entornos de escritorio (OSWorld-Verified).
- Capacidades de ciberseguridad evaluadas en CyberGym.
- Capacidades multilingues limitadas a ingles y chino.
- Auto-correccion y reflexion sobre turnos propios mal alineados para reescribirlos como siguientes pasos fundamentados.
- Decodificacion especulativa MTP para reducir latencia de generacion.

## Casos de uso

- Agentes de ingenieria de software: el modelo puede resolver tareas de modificacion de repositorios reales con contexto de 1 M de tokens, suficiente para cargar arboles de codigo extensos y trazas de herramientas sin truncar; sus resultados en DeepSWE v1.1 (71,9) lo situan cerca de los modelos propietarios de referencia.
- Automatizacion de operaciones en terminal: con Terminal Bench 2.1 en 89,9, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en pipelines de CI/CD o tareas de administracion de sistemas.
- Agentes de escritorio y RPA inteligente: OSWorld-Verified en 82,0 permite construir asistentes que operan interfaces graficas, gestionan aplicaciones y completan flujos administrativos multi-paso.
- Analisis de video y audio en una sola pasada: al procesar video y audio de forma nativa, sirve para moderacion de contenido audiovisual, resumen de reuniones grabadas o indexacion semantica de archivos multimedia.
- Asistencia documental multimodal: la combinacion de vision y contexto largo permite extraer y razonar sobre documentos escaneados, tablas e imagenes dentro de flujos de auditoria o cumplimiento normativo.
- Investigacion en seguridad ofensiva y defensiva: las evaluaciones en CyberGym y el entrenamiento mixto en ciberseguridad lo hacen util para analisis de vulnerabilidades y simulacion de ataques en entornos controlados.
- Agentes de atencion al cliente de horizonte largo: con 1 M de tokens puede mantener historiales de sesion extensos y multiples interacciones de herramientas sin perder el hilo de la conversacion.
- Entrenamiento e investigacion en RL: al publicarse bajo MIT con el informe tecnico y el detalle del pipeline GRPO, GRS y GAR, sirve como base para estudiar tecnicas de auto-mejora y calificacion agentica.

## Benchmarks y rendimiento

Resultados publicados en la model card (MiMo-V2.6 Pro frente a alternativas):

| Benchmark | MiMo-V2.6 Pro | MiMo-V2.6 Flash | MiMo-V2.5 Pro | Claude Opus 5 | GPT-5.6 Sol | Claude Fable 5 |
|---|---|---|---|---|---|---|
| DeepSWE v1.1 | 71,9 | 67,9 | 19,0 | 74,0 | 73,0 | 70,0 |
| ProgramBench | 26,5 | 26,0 | 12,5 | 37,0 | 25,0 | 33,0 |
| MiMo Code Bench | 63,2 | 61,2 | 40,4 | 68,6 | 59,3 | no disponible |
| AutomationBench v1.0.6 | 53,1 | 52,3 | 16,0 | 50,3 | 45,8 | 46,2 |
| Toolathlon-Verified | 76,9 | 73,6 | 49,1 | 80,6 | 74,9 | 77,9 |
| GDPval-AA 2.1 | 1673 | no disponible | 1107 | 1708 | 1588 | 1595 |
| Agents' Last Exam | 31,6 | 27,6 | 13,2 | 31,6 | 30,8 | 25,7 |
| Terminal Bench 4.0 | 34,9 | 28,8 | 1,5 | 49,0 | 39,9 | 42,4 |
| Terminal Bench 2.1 | 89,9 | 87,6 | 65,2 | 89,1 | 88,8 | 84,3 |
| OSWorld-Verified | 82,0 | 80,8 | no disponible | 83,4 | 83,0 | 86,0 |
| JobBench | 62,0 | 61,2 | 25,0 | 65,7 | 45,4 | 57,4 |
| CyberGym | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los resultados de CyberGym aparecen truncados en la informacion proporcionada. No se han publicado en la informacion disponible resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: con 1,02 T de parametros totales y 42 B activos, la inferencia completa en FP8 requiere del orden de 1 TB de memoria agregada; no se dispone de cifras oficiales de VRAM minima en la informacion proporcionada.
- GPU recomendadas: nodos multi-GPU de clase A100, H100 o H200 con interconexion de alta velocidad (NVLink/InfiniBand); no se detallan configuraciones oficiales.
- GPU de consumo: no cabe en GPUs de consumo como la RTX 4090; el repositorio de 573,5 GB y el tamano del modelo lo impiden.
- Opciones de despliegue: transformers con codigo personalizado (requerido por la libreria declarada); no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el modelo incorpora un decodificador especulativo MTP de 5 capas orientado a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | DeepSWE v1.1 | Terminal Bench 2.1 |
|---|---|---|---|---|---|---|
| MiMo-V2.6-Pro-RL | 1,02 T totales / 42 B activos | 1 M | Texto, imagen, video, audio | MIT | 71,9 | 89,9 |
| Claude Opus 5 | no disponible | no disponible | no disponible | propietaria | 74,0 | 89,1 |
| GPT-5.6 Sol | no disponible | no disponible | no disponible | propietaria | 73,0 | 88,8 |
| Claude Fable 5 | no disponible | no disponible | no disponible | propietaria | 70,0 | 84,3 |
| MiMo-V2.6-Flash-RL | no disponible | no disponible | no disponible | MIT (serie MiMo-V2.6) | 67,9 | 87,6 |

La comparativa se limita a los modelos presentes en la tabla de evaluacion del autor; no se dispone de datos de parametros, contexto ni modalidades de los modelos propietarios.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones de veracidad; en tareas de horizonte largo el riesgo de deriva y de acumulacion de errores es relevante.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad mas alla del cribado adversarial durante el RL.
- Coste de despliegue: 1,02 T de parametros y 573,5 GB de pesos hacen inviable el uso en hardware de consumo y exigen infraestructura multi-GPU.
- Licencia MIT: permite uso comercial sin restricciones explicitas, pero el modelo incluye codigo personalizado (custom_code) que debe revisarse antes de integrarlo en produccion.
- Reward hacking: aunque el autor describe verificaciones cruzadas y endurecimiento del entorno, los pipelines de RL con calificadores automaticos siguen siendo susceptibles de optimizacion espuria.
- Datos incompletos: los resultados de CyberGym estan truncados y no hay benchmarks clasicos de conocimiento general, lo que limita la evaluacion comparativa fuera de tareas agenticas.
- Formato: la dependencia de transformers con codigo personalizado puede complicar la exportacion a otros runtimes de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- ModelScope: https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Blog oficial: https://mimo.xiaomi.com/mimo-v2-6
- Informe tecnico (PDF): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Plataforma API: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Repositorio GitHub: https://github.com/XiaomiMiMo/MiMo
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
- Grupo WeChat: https://huggingface.co/XiaomiMiMo/MiMo-V2.5-Pro/blob/main/assets/wechat.jpg
- Modelo hermano (Flash): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
