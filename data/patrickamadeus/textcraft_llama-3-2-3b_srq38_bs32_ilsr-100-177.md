# patrickamadeus/textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.100.177

## Resumen

textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.100.177 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea TextCraft, un entorno de agentes basado en texto en el que el modelo debe fabricar objetos mediante comandos de crafteo. El modelo no es un asistente generalista: es un checkpoint intermedio (actualización 100 de una programación de 177) entrenado con aprendizaje supervisado sobre trayectorias expertas y filas de reflexión generadas a partir de resultados reales del modelo base.

La relevancia del artefacto es metodológica: reproduce el enfoque "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) sobre un modelo pequeño de 3.600 millones de parámetros, con reflexiones escritas por un modelo mayor (Qwen3.8-27B) y filtradas por el propio modelo base. El resultado declarado es una tasa de éxito del 47,1% en 170 objetivos de test retenidos, sin trayectoria de entrenamiento liberada.

El repositorio contiene únicamente pesos en safetensors (7,2 GB), sin estado del optimizador, y hereda la licencia llama3.2. No se publican idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2 no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención con RoPE, y aplica un ajuste fino completo de todos los parámetros en bf16 con gradient checkpointing mediante LlamaFactory. El entrenamiento se ejecutó sobre 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 5e-06, schedule coseno con 3% de warmup, semilla 0 y batch de 32 filas por actualización (8 por GPU), con longitud máxima de 4.096 tokens. La pérdida se calcula en cada turno del asistente, de modo que en filas multi-turno cada respuesta es objetivo.

Los datos combinan 2.992 pasos expertos liberados del dataset osunlp/early-experience (374 trayectorias de AgentGym AgentTraj-L, una fila por paso) con 2.657 filas de reflexión escritas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base, filtradas por el propio modelo base. El proceso de reflexión: para cada estado experto, el modelo base propone acciones alternativas, cada una se ejecuta en el entorno, Qwen3.8-27B (con razonamiento desactivado) redacta tres reflexiones con el prompt de la sección 4.3 del paper y se conserva la primera que sea completa, evite las palabras prohibidas del release y conduzca al modelo base a la acción experta; los estados sin reflexión válida se descartan. En total, 5.649 filas de entrenamiento y 0,57 épocas al alcanzar la actualización 100.

## Capacidades

- Ejecución de episodios de agente en el entorno TextCraft: interpretar el estado, elegir comandos de crafteo y encadenar pasos hasta un objetivo.
- Razonamiento multi-paso dentro de un episodio, con hasta 20 rondas por episodio en la evaluación declarada.
- Generación de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Aprendizaje por experiencia temprana: el checkpoint incorpora reflexiones destiladas de resultados reales de acciones alternativas, no solo imitación de trayectorias expertas.
- Soporte de tool calling y function calling: no disponible de forma específica en la model card; solo el uso como agente en TextCraft.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible; el modelo es solo texto.

## Casos de uso

- Investigación en aprendizaje de agentes: servir como punto de comparación reproducible del método Early Experience sobre un modelo de 3B, ya que el checkpoint y las filas de reflexión están publicados.
- Evaluación de técnicas de destilación de reflexiones: comparar el rendimiento del ajuste con reflexiones de Qwen3.8-27B frente al modelo base sin ajustar en los mismos 170 objetivos retenidos.
- Entrenamiento de agentes en entornos de crafteo: usar el checkpoint como inicialización para continuar el schedule hasta la actualización 177 o para fine-tuning en variantes del entorno TextCraft.
- Estudio de currículos con datos sintéticos filtrados: analizar el efecto del filtrado por el modelo base (completitud, palabras prohibidas, convergencia a la acción experta) sobre la tasa de éxito final.
- Base para experimentos de agentes en entornos de texto con acciones discretas: el formato de una fila por paso y la pérdida en cada turno facilitan adaptar el pipeline a otros entornos tipo ALFWorld o ScienceWorld.
- Despliegue en laboratorio con recursos limitados: al ser un modelo de 3,6B parámetros, cabe en una sola GPU de 40 GB en bf16 y permite iterar experimentos de agente sin clústeres grandes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| TextCraft (170 objetivos retenidos, 1 episodio, máx. 20 rondas, temperatura 0.4, top-p 1.0) | 47,1% de tasa de éxito | Checkpoint en la actualización 100 de 177; sin conjunto de validación separado, por lo que la puntuación del mejor checkpoint es optimista |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; aproximadamente 10-12 GB en la práctica con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB. Los artefactos cuantizados no están publicados y habría que generarlos.
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento; para inferencia basta una RTX 4090, RTX 3090, L40S o A10G.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 12 GB o más en bf16; en 8 o 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: vLLM y TGI para servir en bf16; llama.cpp y Ollama requieren convertir los safetensors a GGUF; también es posible usar transformers con accelerate.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.100.177 | 3,6B | 4.096 (entrenamiento) | Agente TextCraft | llama3.2 | Pesos en HF, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Asistente general | llama3.2 | Pesos en HF |
| Checkpoints del paper Early Experience sobre modelos mayores | no disponible | no disponible | Agentes en múltiples entornos | no disponible | no disponible en la información proporcionada |

La comparación directa con el modelo base en TextCraft no se publica en la model card; el 47,1% de éxito corresponde solo al checkpoint ajustado.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 100 de 177, con 0,57 épocas; el schedule no ha terminado y el rendimiento puede mejorar al completarlo.
- Evaluación optimista: no hay conjunto de validación separado y los checkpoints se comparan sobre el mismo test, por lo que el 47,1% está sesgado al alza.
- Protocolo de evaluación no estándar: la temperatura 0.4, top-p 1.0 y el límite de 20 rondas no provienen del paper, que no incluye TextCraft, así que los números no son directamente comparables con otros trabajos.
- Especialización estrecha: el ajuste fino completo sobre datos de un único entorno puede degradar capacidades generales del modelo base; no se han publicado evaluaciones de retención.
- Riesgo de alucinación en comandos: el agente puede emitir acciones no válidas en el entorno; la tasa de éxito del 47,1% implica que más de la mitad de los episodios fallan.
- Idiomas y sesgos: no se documentan idiomas soportados ni análisis de sesgos; al heredar de Llama 3.2, arrastra los sesgos del modelo base sin mitigación específica.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, con restricciones para entidades con más de 700 millones de usuarios mensuales y obligaciones de atribución ("Built with Llama").
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este punto sin reconstruir el estado.
- Procedencia de los datos de reflexión: dependen de un modelo de terceros (Qwen3.8-27B) y de un filtrado por el propio modelo base, lo que puede introducir sesgos del filtro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SRq38_bs32_ILSR.100.177
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: https://arxiv.org/abs/2510.08558
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
