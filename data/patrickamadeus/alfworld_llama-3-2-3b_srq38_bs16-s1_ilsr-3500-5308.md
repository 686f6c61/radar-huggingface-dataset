# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3500.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3500.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en ALFWorld, un entorno de referencia (benchmark) de tareas domésticas basado en TextWorld, en el que un agente debe completar objetivos expresados en lenguaje natural mediante comandos de texto en un entorno simulado. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a evaluar estrategias de entrenamiento con datos de experiencia y reflexión para agentes.

El modelo tiene 3.606.752.256 parámetros totales (según los pesos en safetensors) y parte de la arquitectura transformer densa de Llama 3.2 3B Instruct, con una longitud de contexto heredada del modelo base. La innovación principal no reside en la arquitectura, sino en el procedimiento de entrenamiento: se combinan filas de experiencia experta liberadas por el proyecto osunlp/early-experience con filas de reflexión generadas por un modelo Qwen3.8-27B-FP8 y filtradas con el propio modelo base. Los pesos corresponden a una instantánea en el paso 3.500 de un calendario de 5.308 pasos, por lo que el entrenamiento no está finalizado.

Es relevante ahora porque documenta de forma explícita y reproducible una receta de ajuste fino para agentes en entornos textuales, con nombres de ejecución, hashes de conjuntos de datos y commits de git, y porque reporta un resultado concreto en ALFWorld (85,2 de éxito en 128 episodios del split visto). Su utilidad práctica es limitada fuera de ese entorno, pero es un punto de referencia útil para quienes investigan entrenamiento de agentes con aprendizaje por refuerzo implícito o con datos de reflexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa max length 4.096 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base, sin confirmacion en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer denso con atención estándar; el autor no introduce modificaciones estructurales. El entrenamiento consistió en un SFT completo con LlamaFactory, learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 1. El lote efectivo fue de 16 filas por paso, donde cada paso equivale a una actualización del optimizador.

La etapa 1, etiquetada ILSR, mezcló y barajó dos fuentes: 21.335 filas de experiencia experta liberadas por osunlp/early-experience (alfworld/expert_sft.jsonl) y 21.122 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el modelo base (decisiones D-108 y D-122 del proyecto). En total, 42.457 filas, lo que equivale a 1,32 épocas en el paso 3.500 de un calendario de 5.308 pasos. Los pesos publicados son una instantánea intermedia: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` del repositorio contiene la configuración exacta, los hashes de los conjuntos de datos y el commit de git. La innovación técnica destacable es metodológica: la combinación de datos expertos con datos de reflexión generados y filtrados, junto con una convención de nombres que codifica cada etapa de entrenamiento.

## Capacidades

- Generación de texto y razonamiento en el marco de tareas de ALFWorld: interpretación de objetivos en lenguaje natural y emisión de comandos de texto válidos en el entorno.
- Planificación de acciones multi-paso dentro de entornos domésticos simulados (localizar objetos, desplazarse, manipular, encender aparatos).
- Aprendizaje a partir de datos de reflexión: el ajuste incluye filas que contrastan alternativas de acción con sus resultados reales.
- Herencia de las capacidades del modelo base Llama 3.2 3B Instruct, incluyendo instrucciones generales, aunque no se documenta su preservación tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, específicamente en el entorno ALFWorld; no se documenta un marco de agentes general.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en entrenamiento de agentes textuales: el modelo sirve como punto de comparación reproducible para estudiar el efecto de mezclar datos expertos con datos de reflexión en tareas de ALFWorld, gracias a la documentación de la receta y los hashes de datos.
- Evaluación de estrategias de SFT frente a RL: al ser una instantánea intermedia con resultado reportado (85,2 de éxito), permite medir la contribución de cada etapa del calendario de entrenamiento.
- Reproducción de experimentos: el directorio `resume/` con configuración, hashes y commit de git facilita replicar el ajuste en otras máquinas.
- Generación de comandos en entornos TextWorld: el modelo puede emplearse para producir secuencias de acciones válidas en simuladores domésticos de texto, útil para generar datos sintéticos de trayectorias.
- Estudio de la degradación de capacidades generales: al ser un ajuste completo sobre un modelo instruct, permite analizar cuánto se pierden las habilidades generales tras especializar en un único benchmark.
- Base para ajustes posteriores en tareas de agente: puede servir como inicialización para fine-tunes en otros entornos textuales, dado su tamaño reducido (3,6 mil millones de parámetros) y su formato safetensors.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split visto) | 128 episodios, 50 pasos, temperatura 0,4, semillas 1000+ (validación estilo verl-agent) | 85,2 de éxito (pesos en la actualización 3500 de 5308) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de 3,6 mil millones de parámetros en bf16 se requieren aproximadamente 7,2 GB solo para los pesos, más memoria para el contexto y el estado de atención.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es compatible con GPUs de consumo con suficiente VRAM.
- ¿Cabe en GPU de consumo? Sí, por el tamaño de los pesos (7,2 GB en bf16); en cuantización de 8 bits o inferior cabría en GPUs con 8 GB o menos, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: no disponible en la información proporcionada; el formato safetensors es compatible con frameworks estándar de inferencia (transformers, vLLM, TGI), pero el autor no documenta ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3500.5308 | 3,6 B | No disponible | ALFWorld (agente textual) | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | No disponible en la informacion | Propósito general, instrucciones | llama3.2 | Hugging Face (modelo base) |
| Modelos de agente para ALFWorld de osunlp/early-experience | No disponible | No disponible | ALFWorld | No disponible | Hugging Face (fuente de datos expertos) |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado exclusivamente para ALFWorld y no se documenta su rendimiento en tareas generales; es probable una degradación de las capacidades instruct del modelo base.
- Instantánea intermedia: los pesos corresponden al paso 3.500 de 5.308, por lo que el entrenamiento no está finalizado y el rendimiento podría no ser el óptimo del calendario.
- Sin estado del optimizador: el repositorio solo contiene pesos; reanudar el entrenamiento exactamente requiere el estado guardado en la máquina original.
- Idiomas: no se documenta qué idiomas conserva tras el ajuste; el entorno ALFWorld es en inglés, por lo que el uso en castellano no está validado.
- Riesgo de alucinación: no evaluado en la información proporcionada; en entornos de agente, la emisión de comandos inválidos es un fallo esperable.
- Sesgos: no documentados.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de un despliegue en producción.
- Reproducibilidad: depende de conjuntos de datos externos (osunlp/early-experience) y de un modelo generador de reflexiones (Qwen3.8-27B-FP8) cuyas versiones exactas no se detallan en la model card.
- Sin pipeline declarado: la ficha de Hugging Face no especifica tarea de pipeline, lo que puede complicar la carga automática en algunas herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Conjunto de datos de experiencia experta: osunlp/early-experience (alfworld/expert_sft.jsonl) en Hugging Face
- Documentación interna del proyecto citada: report/DESIGN.md, report/DECISIONS.md (D-107, D-108, D-122), HF_UPLOAD.md
