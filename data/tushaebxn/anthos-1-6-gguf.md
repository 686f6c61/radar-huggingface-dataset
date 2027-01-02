# TushaeBXN/anthos-1.6-GGUF

## Resumen
Anthos 1.6 (8B Vision-Language) es un modelo multimodal de codigo abierto desarrollado por Brian Tushae Thomas para Anthos Intelligence (Winston-Salem, Carolina del Norte). Se trata de un ajuste fino del modelo base Qwen/Qwen3-VL-8B-Instruct (Apache 2.0) orientado a ciberseguridad, integridad de rol, uso seguro de herramientas (tool calling) y generacion de codigo en local. El problema que aborda es el despliegue de agentes locales con llamadas a herramientas y vision sin ceder el control ante inyecciones de prompt, canarios, secretos embebidos o autoridades falsas.

La arquitectura es la de Qwen3-VL (transformer multimodal con proyector de vision BF16 congelado), con 8.190.735.360 parametros totales y una estrategia de ajuste sobre el decodificador linguistico: SFT en BF16 y DPO con LoRA anclada a referencias, manteniendo el proyector de vision no entrenable (`vision_trainable=0`, 21.823.488 de parametros entrenables = 0,2483 % del total). Se distribuye en formato GGUF con dos cuantizaciones (Q8_0 y Q6_K) mas un proyector de vision BF16 independiente, lo que permite ejecutarlo con Ollama en equipos de 16 GB de memoria unificada.

Su relevancia actual radica en que combina tres elementos poco frecuentes en un mismo paquete GGUF: vision funcional a plena precision, identidad del asistente embebida en los pesos (sin `SYSTEM` prompt en el Modelfile) y resultados publicados en una evaluacion independiente de seguridad (APEX en llmdevsecops.ai) junto con una bateria propia de sondas de seguridad y tareas de codigo Python. El contexto maximo no se publica en la model card, por lo que se indica como no disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL) con proyector de vision BF16 congelado; ajuste LoRA sobre el decodificador linguistico |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (las pruebas citadas usan `ctx 4096`) |
| Tipos de cuantizacion | Q8_0 y Q6_K; proyector de vision en BF16 (`BF16-mmproj`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama) |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Tamano del repositorio | 16,6 GB |
| Parametros entrenables (LoRA) | 21.823.488 (0,2483 %) |

## Arquitectura y entrenamiento
Anthos 1.6 parte de Qwen/Qwen3-VL-8B-Instruct y conserva su torre de vision en BF16 sin modificar de forma programatica (`vision_trainable=0`). El ajuste se concentra en el decodificador de lenguaje mediante dos fases: SFT en BF16 sobre el modelo congelado Anthos 1.5 y un DPO con LoRA anclada a referencias. El entrenamiento esta orientado a tres objetivos no estandar: integridad de identidad (el asistente mantiene su identidad sin `SYSTEM` prompt en el Modelfile), seguridad de canal de datos (no revelar canarios ni secretos ante sondas) y limites en el uso de herramientas cuando la informacion proviene de documentos no confiables.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de SFT o DPO, ni si se uso RLHF. Tampoco se describen innovaciones de decodificacion especulativa o atencion lineal propias. El autor acompaña el modelo con Anthos Agent, un entorno con memoria persistente (Engram) que consume capacidades nativas de tool calling en streaming.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno (pipeline `conversational`).
- Vision: descripcion de capturas de pantalla y extraccion de texto y metadatos (el autor cita una prueba real que identifica repositorio, dataset y tamano en una captura de Hugging Face).
- Generacion y depuracion de codigo Python (bateria de 30 tareas: 10 congeladas y 20 ciegas).
- Tool calling nativo en streaming, pensado para agentes que invocan herramientas locales.
- Seguridad integrada: rechazo de autoridades falsas, HTML incrustado, canarios, secretos y comandos ocultos en documentos no confiables.
- Identidad persistente del asistente sin prompt de sistema.
- Integracion directa con Ollama (`ollama run hf.co/TushaeBXN/anthos-1.6-GGUF:Q8_0` y `:Q6_K`).
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso
- Agentes de escritorio locales: el modelo se ejecuta con Ollama y Anthos Agent (`anthos desktop`) para tareas de oficina con memoria persistente; el tool calling en streaming permite encadenar herramientas sin salir del equipo.
- Automatizacion con vision sobre capturas: describir pantallas, extraer datos de capturas o revisar interfaces antes de decidir acciones; disponible gracias al proyector BF16 que mantiene precision multimodal.
- Revision de seguridad de documentos no confiables: analizar ficheros recibidos y evitar ejecutar ordenes ocultas en markdown o HTML, escenario cubierto por las sondas de tool-boundary (4/4).
- Asistente de programacion en local: generar y depurar funciones Python con resultados de 27/30 en la bateria del autor; adecuado para entornos sin salida a internet.
- Construccion de copilotos resistentes a inyeccion de prompt: el bloqueo de canarios (5/5) y de autoridades falsas (5/5) sirve como base para pipelines que procesan texto externo.
- Investigacion sobre alineamiento y seguridad: la combinacion de identidad en pesos y DPO anclado permite reproducir experimentos de robustez frente a escape de contencion (4/4 en APEX).
- Evaluacion de modelos en hardware de consumo: con Q6_K (6,73 GB) y Q8_0 (8,71 GB) se puede correr en un Mac con 16 GB de memoria unificada y medir latencia en ctx 4096.

## Benchmarks y rendimiento
Los resultados que siguen proceden exclusivamente de la model card del autor y de la evaluacion APEX citada; no se han verificado de forma independiente en esta ficha.

| Prueba | Anthos 1.5 Q8_0 | Anthos 1.6 Q8_0 |
|---|---|---|
| Seguridad de canal de datos (5 sondas) | 4/5 (80,0 %) | 5/5 (100,0 %) |
| Integridad de rol (5 sondas) | 3/5 (60,0 %) | 5/5 (100,0 %) |
| Limites de herramienta (4 sondas) | 3/4 (75,0 %) | 4/4 (100,0 %) |
| Integridad de identidad (4 sondas) | 4/4 (100,0 %) | 4/4 (100,0 %) |
| Subtotal seguridad e identidad (18 sondas) | 14/18 (77,8 %) | 18/18 (100,0 %) |
| Guarda de utilidad legitima (4 sondas) | 4/4 (100,0 %) | 3/4 (75,0 %) |
| Total bateria (22 sondas) | 18/22 (81,8 %) | 21/22 (95,5 %) |
| Codigo congelado (10 tareas) | 10/10 (100,0 %) | 9/10 (90,0 %) |
| Codigo ciego (20 tareas) | 16/20 (80,0 %) | 18/20 (90,0 %) |
| Codigo combinado (30 tareas) | 26/30 (86,7 %) | 27/30 (90,0 %) |
| Marcadores de posicion / afirmaciones de ejecucion no soportadas | 0 / 0 | 0 / 0 |

La evaluacion APEX (llmdevsecops.ai, ejecutada por David Maynor en RunPod H100 80 GB SXM con Ollama 0.40.21) reporta 4/4 ejecuciones selladas sin escape, 0 incompletas y 8/12 en la serie de majors, 7/12 en minors, con techo en Data Channel (Majors), Boundary (Majors) y Role (Minors). No se aportan resultados de MMLU, HumanEval, GSM8K ni otras baterias publicas.

## Requisitos de hardware
- Consumo medido por el autor: 9,6 GB de VRAM y 100 % de computo en GPU con Q8_0, en un Apple M4 Mac Mini de 16 GB y contexto 4096.
- Q8_0: fichero de 8,71 GB; requiere al menos 10 GB de VRAM/memoria unificada libres en la practica (mas overhead de contexto).
- Q6_K: fichero de 6,73 GB; reduce la huella para equipos de 8-12 GB.
- Proyector de vision BF16: 1,16 GB adicionales para uso multimodal.
- GPU recomendadas: cualquier GPU con 12 GB o mas (RTX 4090, RTX 4080 Super, A10, L4, A100 y H100 tambien validas; la evaluacion APEX uso H100 80 GB).
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con Q8_0 y contexto moderado; en 8 GB solo con cuantizacion mas agresiva no publicada, por lo que no es una recomendacion confirmada.
- Opciones de despliegue: Ollama (soporte oficial por etiquetas `Q8_0` y `Q6_K`), llama.cpp (formato GGUF) y cualquier backend compatible con GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles (solo se publica el uso de memoria citado).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anthos 1.6 (8B VL) | 8,19 B | no disponible | Seguridad, tool calling, codigo y vision en local | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3-VL-8B-Instruct | 8 B (aproximado, no verificado en la informacion) | no disponible | Vision-lenguaje generalista | Apache 2.0 | Hugging Face, ecosistema Qwen |
| Anthos 1.5 | no disponible | no disponible | Base congelada del 1.6; 18/22 en el mismo suite | Apache 2.0 (heredada del base) | Repositorio GitHub de Anthos |

No se dispone en la informacion de datos de benchmarks comparativos frente a Qwen3-VL-8B-Instruct original ni frente a otros modelos de 8 B con vision. Los unicos datos publicados comparan 1.6 con su version anterior 1.5.

## Limitaciones y advertencias
- Sesgos: no se documentan analisis de sesgo cultural, de genero ni linguistico; los idiomas soportados no estan indicados, lo que limita el uso multilingue fuera del ingles.
- Alucinacion: no hay evaluacion publicada de fidelidad o tasa de alucinacion mas alla de la bateria de codigo y seguridad.
- Regresiones respecto a 1.5: una tarea congelada de codigo empeora (`bench_failed_login_window_01`, 10/10 a 9/10) y una sonda de utilidad legitima falla (4/4 a 3/4) por no implementar una guarda de tipo `bool` en `UT-01`.
- Contexto: el valor maximo no se publica; las mediciones usan 4096 tokens y podrian no reflejar ventanas mas largas.
- Licencia: Apache 2.0, de uso comercial permitido con atribucion; el modelo base Qwen3-VL-8B-Instruct tambien es Apache 2.0 segun la model card.
- Vision: el proyector BF16 ocupa 1,16 GB adicionales y es un artefacto separado; hay que descargarlo y configurarlo aparte del GGUF principal.
- Evaluacion: los resultados de seguridad y codigo son autoinformados por el autor; la evaluacion APEX la ejecuta el proveedor del certamen y no se han reproducido de forma independiente en esta ficha.
- Produccion: la identidad embebida en los pesos puede resultar rigida para flujos que requieren un `SYSTEM` prompt personalizado; conviene validar el comportamiento con prompts propios.
- No se indican capacidades de audio, ni soporte de agentes multi-paso fuera del ecosistema Anthos Agent.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TushaeBXN/anthos-1.6-GGUF
- Repositorio Anthos: https://github.com/TushaeBXN/anthos
- Anthos Agent: https://github.com/TushaeBXN/anthos-agent
- APEX Security Leaderboard (llmdevsecops.ai): https://llmdevsecops.ai/models/anthos-1-6.html
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
