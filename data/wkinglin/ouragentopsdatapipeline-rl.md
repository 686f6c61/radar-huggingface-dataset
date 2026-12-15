# wkinglin/OurAgentOpsDataPipeline-RL

## Resumen

OurAgentOpsDataPipeline-RL es un conjunto de dos checkpoints de ajuste fino (fine-tuning) derivados de Qwen/Qwen3.5-9B, desarrollados por el usuario wkinglin. El modelo está entrenado con Tree-GRPO (una variante de GRPO, Group Relative Policy Optimization) para una tarea muy concreta: la atribución en línea de fallos (online failure attribution) en trayectorias de agentes multi-agente. Es decir, dado el rastro de ejecución de un sistema de agentes, el modelo identifica en qué paso y qué agente provocó el fallo.

El repositorio contiene pesos de inferencia en BF16 (no estado de entrenamiento), divididos en cuatro shards safetensors comprimidos con Zstandard. El tamaño total del repo es de 29,3 GB. La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación especializado en diagnóstico de fallos de agentes, con métricas de evaluación históricas publicadas por el autor y sin datos de benchmarks estándar (MMLU, HumanEval, etc.).

La licencia es dual: las contribuciones originales del ajuste fino y los resúmenes de evaluación están bajo MIT, mientras que el material upstream de Qwen mantiene Apache-2.0. No se dispone de información sobre idiomas soportados más allá de lo heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B; detalles de la arquitectura base no disponibles en la información proporcionada) |
| Parametros totales | No disponible (modelo base de 9B según el identificador Qwen3.5-9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el repo usa compresión Zstandard sin pérdida, no cuantización) |
| Idiomas soportados | No disponible |
| Licencia | MIT (contribuciones originales) + Apache-2.0 (material upstream de Qwen) |
| Formato de pesos | Safetensors BF16 comprimidos con Zstandard (`.safetensors.zst`), con índice `model.safetensors.index.json` y verificación `weights.sha256.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante Tree-GRPO, una variante de aprendizaje por refuerzo con optimización de política relativa a grupos (GRPO) aplicada sobre estructuras de árbol, orientada a la atribución de fallos en trayectorias multi-agente. Se publican dos checkpoints con configuraciones distintas de regularización KL y número de pasos: uno con KL=0.1 en el paso 10 y otro con KL=0.2 en el paso 15. Ambos se entrenaron en BF16 y se distribuyen como pesos de inferencia, sin estado de entrenamiento (optimizador, scheduler, etc.).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO más allá del propio Tree-GRPO. Tampoco se detallan innovaciones técnicas de decodificación especulativa, atención lineal u otras. El autor indica explícitamente que los prompts crudos, las trazas, las predicciones y los diagnósticos no forman parte de esta release.

## Capacidades

- Atribución en línea de fallos en trayectorias de agentes multi-agente: identifica el paso (step accuracy) y el agente (agent accuracy) responsables de un fallo.
- Razonamiento sobre historiales de ejecución de agentes, tanto en modo incremental (historial parcial) como con historial completo.
- Evaluación sobre conjuntos como Captain GAIA y TraceElephant (cuatro subconjuntos).
- Capacidades generales de generación de texto y razonamiento heredadas del modelo base Qwen3.5-9B (no documentadas específicamente en esta release).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado específicamente al diagnóstico de agentes, no a la ejecución de tareas de agente.
- Capacidades multilingües: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Diagnóstico post-mortem de sistemas de agentes: dado el log de una ejecución fallida de un pipeline multi-agente, el modelo señala el paso y el agente que originaron el error, lo que acelera la depuración en entornos de producción con muchos agentes.
- Monitorización en línea de agentes: integrado en un sistema de observabilidad (AgentOps), el modelo puede clasificar fallos conforme se generan las trazas, usando el modo de historial incremental para no requerir la trayectoria completa.
- Evaluación de calidad de pipelines de agentes: en fase de desarrollo, se usa para medir la tasa de atribución correcta (step/agent accuracy) sobre conjuntos de trazas etiquetadas como Captain GAIA o TraceElephant.
- Investigación en aprendizaje por refuerzo aplicado a agentes: como referencia reproducible de Tree-GRPO sobre Qwen3.5-9B para estudiar el efecto de KL y pasos de entrenamiento en la atribución de fallos.
- Construcción de datasets de atribución de fallos: el modelo puede preetiquetar trazas para luego revisarlas manualmente, reduciendo el coste de anotación en proyectos de AgentOps.
- Análisis de causa raíz en entornos de CI/CD de agentes: cuando una tarea automatizada falla, el modelo ayuda a distinguir si el fallo proviene de un agente concreto, de un paso de planificación o de una herramienta invocada.
- Benchmarking interno de sistemas multi-agente: comparar versiones de un pipeline de agentes midiendo cuántos fallos atribuye correctamente el modelo a cada componente.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de evaluación de atribución de fallos del autor (resultados agregados históricos, no una prueba de inferencia nueva). Las filas usan configuraciones de evaluación distintas y no constituyen una comparación directa entre checkpoints.

| Checkpoint | Configuración de evaluación | Ejemplos | Step accuracy | Agent accuracy | Ambos |
|---|---|---:|---:|---:|---:|
| KL=0.1, step 10 | Captain GAIA, historial incremental | 73 | 32,9 % (24/73) | 56,2 % (41/73) | 30,1 % (22/73) |
| KL=0.1, step 10 | Captain GAIA, historial completo | 73 | 17,8 % (13/73) | 57,5 % (42/73) | 16,4 % (12/73) |
| KL=0.2, step 15 | TraceElephant (4 subconjuntos), historial completo | 174 | 21,3 % (37/174) | 59,8 % (104/174) | 17,8 % (31/174) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo base de 9B en BF16 requiere del orden de 18-20 GB de VRAM solo para pesos, más overhead de activaciones y KV cache; el repo ocupa 29,3 GB comprimido con Zstandard, por lo que el espacio en disco tras descomprimir será mayor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible de forma confirmada; un modelo de 9B en BF16 no cabe en GPUs consumer de 16 GB sin cuantización, y esta release no publica pesos cuantizados.
- Opciones de despliegue: carga mediante Transformers con una versión que soporte Qwen3.5, tras descomprimir los shards con `zstd -dk model-*.safetensors.zst` y verificar contra `weights.sha256.json`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la categoría de atribución de fallos en trayectorias de agentes multi-agente. Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OurAgentOpsDataPipeline-RL (este) | Base 9B (no detallado) | No disponible | Atribución de fallos en agentes | MIT + Apache-2.0 | Hugging Face (repo wkinglin) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Propósito general | Apache-2.0 | Hugging Face |
| Alternativas especializadas en atribución de fallos de agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo especializado en atribución de fallos, no un modelo de propósito general; su uso fuera de esa tarea no está documentado.
- Las métricas publicadas son resultados históricos agregados y las filas corresponden a configuraciones de evaluación distintas, por lo que no deben interpretarse como ranking entre checkpoints.
- No se publican prompts crudos, trazas, predicciones ni diagnósticos, lo que limita la reproducibilidad de la evaluación.
- El repositorio raíz no es directamente cargable: hay que descargar un subdirectorio de checkpoint concreto, descomprimir los shards y verificar su SHA-256 antes de cargar con Transformers.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de atribución de causa raíz conviene validar las salidas contra las trazas.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: las contribuciones originales son MIT, pero el material upstream de Qwen retiene Apache-2.0; revisar `NOTICE.md` antes de uso comercial.
- El modelo no incluye estado de entrenamiento, por lo que no es directamente reanudable para continuar el ajuste fino sin reconstruir el pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wkinglin/OurAgentOpsDataPipeline-RL
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Checkpoint KL=0.1, step 10: https://huggingface.co/wkinglin/OurAgentOpsDataPipeline-RL/tree/main/OurAgentOpsDataPipeline/model/grpo_qwen35_9b_sliding_v17_m4_kl01/global_step_10/actor/huggingface
- Checkpoint KL=0.2, step 15: https://huggingface.co/wkinglin/OurAgentOpsDataPipeline-RL/tree/main/OurAgentOpsDataPipeline/model/grpo_qwen35_9b_sliding_v17_m4_kl02/global_step_15/actor/huggingface
- Aviso de licencia (NOTICE.md): https://huggingface.co/wkinglin/OurAgentOpsDataPipeline-RL/blob/main/NOTICE.md
