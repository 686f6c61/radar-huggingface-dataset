# RedHatAI/Qwen3-Next-80B-A3B-Thinking-FP8-dynamic

## Resumen

Qwen3-Next-80B-A3B-Thinking-FP8-dynamic es una versión cuantizada en FP8 del modelo Qwen3-Next-80B-A3B-Thinking de Alibaba Qwen, publicada por Red Hat (RedHatAI) bajo licencia Apache 2.0. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 81.324 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que permite un rendimiento cercano a modelos densos de mayor tamaño con un coste computacional de inferencia mucho menor.

La optimización de Red Hat cuantiza pesos y activaciones de las capas lineales de los bloques transformer a FP8 (esquema FP8_DYNAMIC: pesos por canal mediante PTQ y activaciones dinámicas por token), reduciendo el tamaño en disco y los requisitos de VRAM aproximadamente un 50% respecto al modelo en BF16. Se excluyen de la cuantización la cabeza de salida (lm_head), las compuertas del MoE y las capas de atención lineal.

El modelo es relevante para despliegues en producción que necesitan razonamiento de nivel alto con ventanas de contexto largas y un coste de memoria manejable, ya que el checkpoint FP8 ocupa unos 85 GB y puede servirse con vLLM usando paralelismo tensorial en 2 GPUs. La model card reporta una recuperación de precisión media del 100,04% frente al modelo original en OpenLLM V1, lo que indica que la cuantización apenas degrada la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3NextForCausalLM (transformer Mixture of Experts con atención lineal hibrida) |
| Parametros totales | 81.324.862.720 (81,3 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones por token (variante A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (pesos FP8 por canal, activaciones FP8 dinamicas por token); esquema FP8_DYNAMIC de llm-compressor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (repo de 85,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3NextForCausalLM, un transformer con capas de Mixture of Experts y atención lineal híbrida. La cuantización aplicada por Red Hat solo afecta a los operadores lineales dentro de los bloques transformer del modelo de lenguaje; quedan sin cuantizar la cabeza de salida (lm_head), las compuertas del MoE (`mlp.gate` y `mlp.shared_expert_gate`) y las capas de atención lineal (`linear_attn`). Esta selección preserva los componentes más sensibles a la cuantización en el modelo original.

El proceso de cuantización se realizó con la librería llm-compressor mediante post-training quantization (oneshot) y requiere transformers 4.57.0 o superior. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base (número de tokens, composición), ni sobre si se aplicaron fases de RLHF o DPO. La variante "Thinking" del nombre indica que el modelo base está orientado a razonamiento extendido con etiquetas think, aunque la model card de esta versión cuantizada no detalla ese comportamiento.

## Capacidades

- Generación de texto conversacional y de tipo instructivo, con pipeline text-generation.
- Razonamiento de varios pasos, heredado del modelo base Qwen3-Next-80B-A3B-Thinking (modo de pensamiento con etiquetas think).
- Capacidad de código y matemáticas, evidenciada por los benchmarks de HumanEval, MBPP y GSM8K reportados en la evaluación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card de esta versión cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el modelo es solo de texto (Input: Text, Output: Text).

## Casos de uso

- Razonamiento complejo en producción: el modelo puede resolver problemas de varios pasos con cadenas de pensamiento largas, y su naturaleza MoE con ~3B parámetros activos reduce el coste de inferencia frente a un modelo denso de 80B.
- Generación de código asistida: con resultados en HumanEval y MBPP y soporte de vLLM, puede integrarse en pipelines de revisión y generación de código donde se requiera calidad alta y baja latencia relativa.
- Matemáticas y análisis cuantitativo: el rendimiento en GSM8K (84,76 en la versión FP8) lo hace adecuado para asistentes de resolución de problemas matemáticos y verificación de cálculos.
- Atención al cliente avanzada: al ser un modelo conversacional con contexto potencialmente largo (aunque no confirmado en la ficha), puede gestionar diálogos multi-turno con instrucciones complejas.
- Despliegue en clústeres con GPUs de 80 GB: gracias a la cuantización FP8 y al paralelismo tensorial en 2 GPUs, encaja en infraestructuras con A100/H100 para servir a múltiples usuarios.
- Evaluación y benchmarking interno: útil como referencia para comparar el impacto de la cuantización FP8 frente al modelo BF16 en tareas OpenLLM, con recuperación media del 100,04%.
- Investigación sobre cuantización: sirve como caso de estudio de la técnica FP8_DYNAMIC de llm-compressor aplicada a un MoE con atención lineal híbrida.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación con lm-evaluation-harness y vLLM, tensor_parallel_size=2):

| Categoria | Metrica | Modelo original (BF16) | Version FP8 | Recuperacion (%) |
|---|---|---|---|---|
| OpenLLM V1 | ARC-Challenge (Acc-Norm, 25-shot) | 70,14 | 70,05 | 99,87 |
| OpenLLM V1 | GSM8K (Strict-Match, 5-shot) | 84,61 | 84,76 | 100,18 |
| OpenLLM V1 | HellaSwag (Acc-Norm, 10-shot) | 62,19 | 62,06 | 99,79 |
| OpenLLM V1 | MMLU (Acc, 5-shot) | 84,95 | 85,05 | 100,12 |
| OpenLLM V1 | TruthfulQA (MC2, 0-shot) | 59,29 | 59,51 | 100,37 |
| OpenLLM V1 | Winogrande (Acc, 5-shot) | 77,98 | 77,90 | 99,90 |
| OpenLLM V1 | Media | 73,19 | 73,22 | 100,04 |
| OpenLLM V2 | IFEval (Inst Level Strict Acc, 0-shot) | 44,84 | 42,45 | 94,67 |
| OpenLLM V2 | BBH (Acc-Norm, 3-shot) | 29,73 | 30,74 | 103,0 (parcial) |

No se han publicado en la información disponible resultados completos de HumanEval ni MBPP para esta versión, aunque la model card incluye los comandos de evaluación con evalplus.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa aproximadamente 85 GB en disco; en memoria se requiere un espacio similar más overhead de activaciones y KV cache, por lo que se recomienda al menos 2 GPUs de 80 GB.
- GPUs recomendadas: 2x A100 80GB, 2x H100 80GB o 2x H200; la model card usa tensor_parallel_size=2 en vLLM.
- ¿Cabe en GPU consumer? No de forma directa en una sola RTX 4090 (24 GB); sería necesario un despliegue multi-GPU o cuantizaciones adicionales no proporcionadas.
- Opciones de despliegue: vLLM (soportado y recomendado por la model card, con `--tensor_parallel_size 2`); llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| RedHatAI/Qwen3-Next-80B-A3B-Thinking-FP8-dynamic | 81,3B | ~3B | no disponible | Apache 2.0 | safetensors FP8 |
| Qwen/Qwen3-Next-80B-A3B-Thinking (base) | 81,3B | ~3B | no disponible | Apache 2.0 | safetensors BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos no está disponible en la información proporcionada; la única referencia fiable es el modelo base BF16, frente al cual la versión FP8 mantiene una recuperación media del 100,04% en OpenLLM V1.

## Limitaciones y advertencias

- La cuantización FP8 puede degradar ligeramente tareas de instrucciones: IFEval cae de 44,84 a 42,45 (recuperación del 94,67%), lo que conviene validar en flujos sensibles a seguir instrucciones.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se dispone de datos específicos de mitigación en esta versión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica la ventana de contexto ni los idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-Next-80B-A3B-Thinking.
- El despliegue requiere infraestructura multi-GPU (2x 80 GB) para un rendimiento adecuado; no es apto para GPUs de consumo individuales.
- La model card no documenta el modo thinking ni el formato de plantilla de chat; es necesario consultar la documentación del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen3-Next-80B-A3B-Thinking-FP8-dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://docs.vllm.ai/en/stable/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
