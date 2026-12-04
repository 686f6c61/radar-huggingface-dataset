# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.3500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.3500.5052 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado como agente para WebShop, un entorno de compras electrónicas simulado donde el agente debe navegar un catálogo, buscar productos y completar objetivos de compra expresados en lenguaje natural. El problema que aborda es el de los agentes conversacionales que deben tomar decisiones secuenciales en entornos con estado parcialmente observable y recompensas escasas.

El entrenamiento sigue la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), combinando filas expertas de demostraciones humanas con filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base. Se trata de un ajuste supervisado completo en bf16 sobre 4 GPUs A100 40GB con DeepSpeed ZeRO-2, y los pesos publicados corresponden a la actualización 3.500 de un calendario de 5.052 actualizaciones (aproximadamente 0.69 épocas sobre 20.207 filas de entrenamiento).

La relevancia de esta publicación es doble: por un lado, demuestra una receta reproducible para transferir capacidades de razonamiento de un modelo mayor (Qwen3.8-27B) a un modelo pequeño (3B) en tareas de agente; por otro, publica un checkpoint intermedio con una tasa de éxito del 44,9% en un conjunto de test de 256 episodios, lo que permite evaluar el efecto del entrenamiento con experiencia temprana en un modelo de 3.600 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el modelo base Llama 3.2 soporta hasta 128K, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin confirmacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (full parameters, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine schedule, 3% warmup |
| Batch efectivo | 4 filas por actualizacion (1 por GPU) |
| Checkpoint publicado | actualizacion 3.500 de 5.052 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso de 3.600 millones de parámetros con atención por grupos (GQA) y activaciones SwiGLU, sin mezcla de expertos ni componentes de estado recurrente. El ajuste fino es completo (todos los parámetros), no LoRA ni QLoRA, realizado en bf16 con checkpointing de gradientes y reparto de datos mediante DeepSpeed ZeRO-2 sobre 4 A100 de 40GB. La pérdida se calcula sobre cada turno del asistente en filas multiturno, es decir, cada respuesta del agente es un objetivo de entrenamiento, no solo la última.

Los datos de entrenamiento combinan 15.678 filas expertas procedentes de las demostraciones humanas publicadas en osunlp/early-experience (directorio webshop/) con 4.529 filas de reflexión generadas por Qwen3.8-27B. El proceso de generación de reflexiones es notable: para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecutó en el entorno, y Qwen3.8-27B (con thinking desactivado) redactó tres reflexiones siguiendo el prompt de la sección 4.3 del paper. Una reflexión se conservaba si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la acción experta; se usaba la primera que cumplía, y los estados sin ninguna reflexión válida se descartaban. El conjunto total asciende a 20.207 filas, y el checkpoint publicado corresponde a 0,69 épocas. La innovación técnica principal es, por tanto, la destilación de experiencia temprana desde un modelo mayor hacia uno menor mediante reflexiones ancladas a resultados reales del entorno, no a texto libre.

## Capacidades

- Navegación de entornos WebShop: interpretar objetivos de compra en lenguaje natural, buscar productos, filtrar por atributos y ejecutar acciones de compra o clic dentro del simulador.
- Razonamiento multi-paso: el agente opera en episodios de hasta 15 pasos, encadenando observaciones y acciones.
- Aprendizaje por reflexión: el modelo ha sido entrenado con reflexiones sobre acciones alternativas, lo que le permite corregir trayectorias tras resultados subóptimos.
- Generación de texto y seguimiento de instrucciones: heredadas del modelo base Llama-3.2-3B-Instruct.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card; el modelo base lo soporta, pero no hay evidencia de que este fine-tune lo mantenga.
- Capacidades multilingües: no confirmadas para este fine-tune; el modelo base es multilingüe, pero el entrenamiento se realizó sobre WebShop, que es en inglés.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en agentes con experiencia temprana: el checkpoint permite reproducir y comparar la receta de Zhang et al. sobre un modelo de 3B, midiendo la tasa de éxito en WebShop con el mismo protocolo de validación (256 episodios, semillas 1000+, temperatura 0,4).
- Evaluación de destilación de reflexiones: sirve para estudiar cuánto conocimiento de un modelo de 27B puede transferirse a uno de 3B mediante reflexiones filtradas por resultado real, sin necesidad de RL.
- Baseline para entrenamiento de agentes en entornos de compra: puede usarse como punto de partida para fine-tunes posteriores sobre catálogos o dominios específicos, dado que es un full fine-tune y no un adaptador.
- Estudio de currículos de datos: al publicarse un checkpoint intermedio (3.500 de 5.052 actualizaciones), permite analizar la curva de aprendizaje y el efecto de las épocas parciales en tareas de agente.
- Simulación de atención al cliente con estado: el modelo puede gestionar conversaciones multiturno con objetivo de compra, aunque su ventana de 4.096 tokens limita la longitud de la interacción.
- Docencia y divulgación: ejemplo compacto y reproducible de pipeline LlamaFactory + DeepSpeed ZeRO-2 + datos de agente para cursos de ajuste fino.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 44,9% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |
| Actualizaciones completadas | 3.500 de 5.052 | 0,69 epocas sobre 20.207 filas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que no existe un conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican pesos cuantizados, habría que generarlos).
- GPU recomendadas: A100 40GB o H100 para entrenamiento o inferencia en bf16 con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB o superior con cuantización de 8 o 4 bits; en bf16 completo requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp y Ollama tras convertir a GGUF; vLLM y TGI para servir en bf16; el formato publicado es safetensors, compatible con transformers.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4_ILSR.3500.5052 | 3,6B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Instrucciones generales | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop del paper Early Experience | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El checkpoint publicado está incompleto: corresponde a la actualización 3.500 de 5.052, por lo que no refleja el resultado final del calendario de entrenamiento.
- La puntuación de 44,9% es optimista: no hay conjunto de validación separado y los checkpoints se comparan sobre el mismo test.
- El conjunto de test usa objetivos sintéticos sobre un catálogo de 1.000 productos, mientras que el entrenamiento usa demostraciones humanas sobre el catálogo completo; existe desajuste de distribución.
- La ventana de contexto efectiva en entrenamiento es de 4.096 tokens, lo que limita episodios largos o historiales extensos.
- El modelo está especializado en WebShop; su rendimiento en tareas generales de texto puede haberse degradado respecto al modelo base tras el full fine-tune.
- Riesgo de alucinación en la selección de productos y atributos, inherente a los modelos de 3B y agravado por la naturaleza secuencial de la tarea.
- No se documentan sesgos específicos ni evaluaciones de seguridad para este fine-tune.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la Llama 3.2 Community License, incluida la atribución "Built with Llama".
- El modelo tiene 33 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- El autor no incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.3500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de experiencia temprana: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558, https://arxiv.org/abs/2510.08558
