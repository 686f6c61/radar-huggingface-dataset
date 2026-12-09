# patrickamadeus/Llama-3.2-3B-imagine-r1-iwm

## Resumen

Llama-3.2-3B-imagine-r1-iwm es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a una tarea concreta: la navegación de entornos web simulados de compra (benchmark WebShop) mediante aprendizaje por imitación combinado con modelado implícito del mundo (implicit world modeling, IWM). El modelo predice las consecuencias reales de acciones alternativas y después imita trayectorias expertas.

El interés del modelo es metodológico más que de producto: documenta de forma explícita el proceso de entrenamiento en dos etapas (primero modelado del mundo sobre 92.662 filas, después imitación sobre 15.678 filas), con hiperparámetros concretos (lr 1e-5, bf16, AdamW 8-bit paginado, longitud máxima 4.096 tokens) y con resultados de éxito medidos sobre WebShop. Es relevante ahora porque ejemplifica la línea de trabajo de "Early Experience" aplicada a agentes, donde el modelado del mundo previo a la imitación mejora la tasa de éxito frente a la imitación pura.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.212.749.824 parámetros reales según safetensors), por lo que hereda sus capacidades lingüísticas base, pero su comportamiento está especializado en la tarea de agente web. La licencia es Llama 3.2, con las restricciones que esta conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del Instruct base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del base Llama-3.2-3B no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (heredados del base Llama-3.2-3B-Instruct, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parámetros, y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT. El entrenamiento se organiza en dos etapas secuenciales: la primera, de modelado del mundo implícito (IWM), entrena sobre 92.662 filas de pares (estado, acción) hacia la siguiente observación, descritas en lenguaje natural por un LLM a partir de la página real siguiente; se ejecutan 23.166 pasos con batch efectivo de 4, equivalentes a una época. La segunda etapa, de imitación (IL), parte de los pesos de la primera y entrena sobre 15.678 filas expertas de WebShop durante 3.920 pasos, también una época.

Los hiperparámetros son idénticos en ambas etapas: learning rate 1e-5, scheduler coseno con 3% de warmup, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. La innovación técnica no reside en la arquitectura sino en el procedimiento: predecir los resultados reales de acciones alternativas (recogidas mediante rewind) antes de imitar al experto, lo que según el paper de referencia eleva la tasa de éxito en WebShop de 41,8 (imitación) a 60,2 (IWM). El nombre del repositorio codifica el benchmark, el modelo, el brazo experimental, el batch y el estado de cada etapa (ambas completas: 23166/23166 y 3920/3920).

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del Llama-3.2-3B-Instruct base.
- Ejecución de tareas de agente web sobre el entorno WebShop: selección de productos, navegación por páginas y aplicación de filtros mediante acciones textuales.
- Modelado de consecuencias de acciones: capacidad entrenada para predecir la siguiente observación dado un estado y una acción.
- Razonamiento multi-paso dentro de una trayectoria de compra (hasta 15 pasos evaluados).
- Comprensión de instrucciones en formato conversacional (chat), al derivar del modelo Instruct.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado en la información disponible.
- Capacidades multilingües específicas: no documentadas más allá de las del modelo base.

## Casos de uso

- Investigación en aprendizaje por refuerzo e imitación para agentes: el modelo sirve como referencia reproducible de la receta IWM (modelado del mundo seguido de imitación), con hiperparámetros y checkpoints documentados paso a paso.
- Evaluación de agentes de compra en WebShop: permite medir tasas de éxito sobre los conjuntos estándar (objetivos 0-499) y limpio (500 objetivos sin tarea de entrenamiento liberada), con intervalos de confianza publicados.
- Baseline para experimentos de modelado del mundo: al predecir la siguiente observación a partir de (estado, acción), se puede usar para comparar variantes de recogida de datos mediante rewind frente a otras estrategias.
- Estudio de currículos de entrenamiento en dos fases: útil para analizar cómo afecta el orden modelado-del-mundo → imitación frente a imitación directa en tareas de decisión secuencial.
- Generación de trayectorias sintéticas de navegación web: el modelo puede producir secuencias de acciones plausibles para aumentar datasets de agentes, siempre con validación posterior.
- Prototipado de asistentes de compra acotados: en entornos controlados y con supervisión, puede gestionar conversaciones multi-turno de selección de producto, aunque su especialización estrecha limita su uso fuera de WebShop.
- Docencia y reproducción de experimentos: el nombre del repositorio y la model card permiten reconstruir exactamente las etapas y los conteos de pasos, lo que facilita la replicación en cursos de IA.

## Benchmarks y rendimiento

Tasa de éxito en WebShop (%), temperatura 0,4, 15 pasos, con intervalo de confianza al 95%:

| Conjunto de prueba | Tasa de éxito |
|---|---|
| Objetivos estándar 0-499 | 38,2 (33,8-42,6) |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 33,0 (29,0-37,2) |

Referencia del paper Early Experience (Tabla 1, Llama-3.2-3B, WebShop):

| Configuración | Tasa de éxito |
|---|---|
| Imitación | 41,8 |
| Modelado implícito del mundo (IWM) | 60,2 |
| Self-reflection | 52,7 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.096 tokens el consumo práctico ronda 8-10 GB.
- En cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB (aunque no se distribuyen GGUF oficiales en el repositorio).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes y throughput alto; RTX 4090, RTX 3090 o L40S para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en tarjetas de 8-12 GB sería necesario cuantizar, lo que requiere convertir los pesos a GGUF o AWQ por cuenta propia.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (estos últimos previa conversión a GGUF); transformers con carga estándar de safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-r1-iwm | 3.212.749.824 | 4.096 (entrenamiento) | Agente WebShop (IWM + IL) | llama3.2 | Hugging Face (29 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | ~3.200 millones | 128.000 tokens (nativo) | Propósito general, chat | llama3.2 | Hugging Face (ampliamente distribuido) |
| Configuración de imitación del paper (mismo base) | ~3.200 millones | 4.096 | Agente WebShop (solo IL) | llama3.2 | No publicada como checkpoint en la información disponible |
| Configuración self-reflection del paper (mismo base) | ~3.200 millones | 4.096 | Agente WebShop | llama3.2 | No publicada como checkpoint en la información disponible |

Las dos alternativas del paper se incluyen por ser la comparación directa reportada (41,8 y 52,7 frente a 60,2 de IWM), aunque sus pesos no constan como publicados. Frente al Instruct base, este modelo pierde generalidad y gana especialización en la tarea de agente.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a WebShop; su rendimiento fuera de esa tarea no está evaluado y probablemente degrade las capacidades generales del base.
- La tasa de éxito reportada (38,2 en objetivos estándar) es inferior a la del paper para la misma receta (60,2), lo que sugiere diferencias en datos, evaluación o implementación que la model card no aclara.
- Riesgo de alucinación en la predicción de observaciones: el modelado del mundo se entrenó sobre descripciones escritas por un LLM, no sobre páginas literales, lo que puede introducir desviaciones respecto al entorno real.
- Sesgos: no documentados; al heredar el base Llama-3.2, arrastra los sesgos de sus datos de preentrenamiento, no evaluados aquí.
- Idiomas: no se declaran; el entrenamiento se realizó presumiblemente en inglés (WebShop), por lo que el rendimiento en castellano no está verificado.
- Licencia Llama 3.2: impone restricciones de uso comercial, obligaciones de atribución ("Built with Llama") y límites de usuarios mensuales para determinados despliegues; revisar los términos antes de producción.
- Contexto limitado a 4.096 tokens en entrenamiento, muy por debajo de los 128.000 del base, lo que restringe trayectorias y conversaciones largas.
- Repositorio con muy poca tracción (29 descargas, 0 likes) y sin pipeline declarado; no hay garantía de mantenimiento ni de soporte.
- No se distribuyen cuantizaciones oficiales; el despliegue en hardware modesto exige trabajo adicional de conversión y validación.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-r1-iwm
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia (Early Experience, Tabla 1): no disponible como enlace en la información proporcionada
- Repositorio de LlamaFactory: no disponible como enlace en la información proporcionada
- Benchmark WebShop: no disponible como enlace en la información proporcionada
