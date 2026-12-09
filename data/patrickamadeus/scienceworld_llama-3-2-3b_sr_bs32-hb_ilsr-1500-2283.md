# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1500.2283

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1500.2283 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de agente sobre el entorno ScienceWorld, un benchmark de razonamiento científico interactivo en el que un agente debe completar experimentos mediante comandos de texto. El entrenamiento combina filas de experto con filas de auto-reflexión (self-reflection), una técnica de "experiencia temprana" en la que las respuestas del propio modelo se sustituyen por reflexiones liberadas para mejorar la política del agente.

El nombre del repositorio codifica toda la configuración del entrenamiento: benchmark (scienceworld), modelo base (Llama-3.2-3B), brazo experimental (SR, self-reflection), batch efectivo (32 filas por paso) y el estado del checkpoint (paso 1.500 de una agenda de 2.283 pasos, es decir, aproximadamente 0,66 épocas sobre 73.044 filas). Los pesos corresponden a una instantánea intermedia: el estado del optimizador no se incluye, por lo que el modelo no puede reanudar el entrenamiento tal cual.

Se trata de un artefacto de investigación con 35 descargas y 1 like, sin pipeline declarado ni idiomas especificados en los metadatos. Su interés es acotado: sirve como referencia reproducible de un experimento de ajuste fino orientado a agentes y como punto de partida para quien quiera evaluar políticas de agente en ScienceWorld con un modelo de 3.600 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible en la model card; al ser safetensors en bf16, admite cuantización posterior a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (heredados del modelo base, sin verificación) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, en precisión bf16. El ajuste es completo (todos los pesos se actualizan), no LoRA ni QLoRA. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La innovación metodológica está en la composición del dataset. La etapa 1 combina dos fuentes mezcladas y barajadas: 38.119 muestras de experto en las que las respuestas anteriores se sustituyen por su reflexión liberada cuando existe (referencia interna D-133), y 34.925 reflexiones liberadas usadas como objetivos, con el historial en formato swB_expert_refl. El batch efectivo es de 32 filas por paso y el checkpoint publicado corresponde al paso 1.500 de 2.283, es decir, 0,66 épocas sobre las 73.044 filas totales. No se documenta uso de RLHF ni DPO; es SFT supervisado puro sobre datos de agente.

## Capacidades

- Generación de texto y razonamiento de agente en entornos interactivos de texto.
- Ejecución de comandos y acciones dentro del entorno ScienceWorld (manipulación de objetos, realización de experimentos).
- Razonamiento científico de sentido común: propiedades de materiales, estados de la materia, procesos físicos y químicos básicos.
- Auto-reflexión: el entrenamiento con filas de reflexión busca que el modelo razone sobre sus propios errores previos antes de actuar.
- Conversación multi-turno con historial de acciones, limitada a 4.096 tokens.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct (generación general, código básico), aunque no se han verificado tras el ajuste.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades multimodales (visión, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Investigación en agentes LLM: reproducir el experimento de self-reflection sobre ScienceWorld y comparar la política resultante con el modelo base sin ajustar, usando la métrica de éxito reportada (71,5) como referencia.
- Evaluación de técnicas de experiencia temprana: el checkpoint intermedio (paso 1.500 de 2.283) permite estudiar la curva de aprendizaje a mitad de agenda y contrastarla con el checkpoint final si se publica.
- Generación de trayectorias sintéticas para entornos científicos: el modelo puede producir secuencias de acciones plausibles en ScienceWorld que sirvan como datos de entrenamiento o de aumento de dataset para otros agentes.
- Prototipado de asistentes de laboratorio educativo: con 3.600 millones de parámetros cabe en una GPU de consumo y permite iterar rápido en demos de razonamiento científico paso a paso.
- Baseline en benchmarks de agentes: sirve como punto de comparación de bajo coste frente a modelos mayores en tareas de planificación de acciones con comandos de texto.
- Estudio de la sustitución de respuestas por reflexiones: analizar cómo afecta la mezcla de filas de experto y de reflexión al comportamiento final, dado que el dataset está documentado con recuentos exactos (38.119 y 34.925 filas).

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | Tasa de éxito, 30 rondas, temperatura 0,4 | 71,5 (pesos en la actualización 1.500 de 2.283) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; presupuesto práctico de 9-12 GB según longitud de contexto.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque estas conversiones no están publicadas en el repo y habría que generarlas.
- GPU recomendadas: RTX 4090, RTX 3090 o RTX 4080 para bf16 con contexto completo; A100 o H100 para servir varias instancias o batches grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas de 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con LlamaFactory para evaluación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3.606 M | 4.096 | Agente ScienceWorld con self-reflection | llama3.2 | Hugging Face, 35 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente de mayor tamaño (p. ej. Llama 3.1 70B Instruct) | 70.000 M | 128.000 | Instrucciones generales, agente genérico | llama3.1 | Hugging Face |

La comparación con el modelo base es la más pertinente: este ajuste sacrifica la ventana de contexto original de 128.000 tokens (el entrenamiento usa 4.096) a cambio de especialización en ScienceWorld. No se dispone de resultados del modelo base en el mismo protocolo de evaluación dentro de la información proporcionada, por lo que no puede cuantificarse la mejora atribuible al ajuste.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 2.283; no es el modelo final de la agenda y su rendimiento puede diferir del checkpoint completo.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este artefacto.
- Contexto reducido: la longitud máxima de entrenamiento es de 4.096 tokens, muy por debajo de los 128.000 del modelo base; el comportamiento más allá de esa ventana no está garantizado.
- Especialización estrecha: el ajuste está orientado a ScienceWorld; el rendimiento en tareas generales puede haberse degradado respecto al modelo base y no se ha medido.
- Riesgo de alucinación: como todo LLM, puede inventar acciones o propiedades de objetos no válidas en el entorno; en ScienceWorld esto se traduce en comandos rechazados.
- Sesgos: no documentados; se heredan los del corpus de entrenamiento de Llama 3.2 y los del dataset de ScienceWorld, sin análisis específico.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, con obligaciones de atribución y restricciones para empresas con más de 700 millones de usuarios mensuales.
- Idiomas: no verificados; el entrenamiento es en inglés por la naturaleza de ScienceWorld.
- Metadatos incompletos: sin pipeline declarado, sin idiomas y con muy poca tracción (35 descargas), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.1500.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ScienceWorld (entorno): https://github.com/allenai/scienceworld
- AgentGym (protocolo de evaluación citado): https://github.com/WooooDyy/AgentGym
