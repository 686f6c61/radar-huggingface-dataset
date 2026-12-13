# staccs/Qwen2.5-72B-Instruct-lecore-mlx

## Resumen

Este repositorio contiene una cuantización en formato MLX del modelo Qwen2.5-72B-Instruct, publicada por el usuario staccs bajo la etiqueta "open bake". No se trata de un modelo nuevo: es una conversión a 3 bits (con mezcla de precisión por capa) del checkpoint oficial de Qwen, pensada para ejecutarse con mlx-lm sobre Apple Silicon. El autor aplica una asignación de bits no uniforme —2, 3 y 4 bits según la sensibilidad medida de cada tensor lineal— para reducir el tamaño a unos 26,8 GB de pesos manteniendo la perplexity lo más baja posible.

El interés de esta ficha es doble. Por un lado, documenta una técnica de cuantización mixta basada en la divergencia KL sobre distribuciones de siguiente token, con un histograma de bits explícito y mediciones de perplexity sobre los pesos realmente publicados. Por otro, la model card mezcla afirmaciones técnicas verificables con referencias a un "circuito" no demostrado (manifiestos qwencoin, Leanify, TensorFold) que el propio autor reconoce como pendientes o fallidas en su tabla de compuertas. Cualquier evaluación debe ceñirse a los datos medidos: pesos de 26,80 GB, 2,948 bits por peso y perplexity de 7,8869 en WikiText-2.

El modelo base Qwen2.5-72B-Instruct es un transformer denso de 72.706.203.648 parámetros con 128.000 tokens de vocabulario y ventana de contexto de 131.072 tokens (según la documentación oficial de Qwen, no incluida en la información proporcionada por el autor de esta conversión). Esta versión MLX hereda esas capacidades, pero solo se ha validado su carga en Apple Silicon mediante mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2ForCausalLM, model_type qwen2) |
| Parametros totales | 72.706.203.648 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-72B-Instruct declara 131.072 tokens en su documentacion oficial) |
| Tipos de cuantizacion | MLX affine 3-bit con mezcla por capa: 2, 3 y 4 bits en tensores lineales; embeddings 4-bit; lm_head 6-bit; group size 64 |
| Idiomas soportados | en (segun la model card y los tags del repo) |
| Licencia | other (no se detalla el texto de la licencia en la informacion disponible) |
| Formato de pesos | safetensors (6 shards, 26,80 GB), tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-72B-Instruct original: un transformer decoder-only denso con atención completa, RoPE y SwiGLU en las capas feed-forward. Esta conversión no modifica la topología ni reentrena pesos; solo aplica cuantización post-entrenamiento con `mlx_lm.convert` y un `quant_predicate` por capa. El procedimiento del autor es explícito: cada tensor lineal se cuantiza de forma aislada a 2, 3 y 4 bits (afín, grupo 64) y se mide el daño como KL(fp16 || cuantizado) sobre distribuciones de siguiente token en una mezcla de calibración de 3.066 tokens de WikiText-2 train, 1.022 tokens de código Python y una sonda estructurada propia (prosa, código, SQL, markdown). Después se parte de 4 bits en todo y se aplican degradaciones greedy con el menor daño por byte ahorrado hasta encajar en el presupuesto.

El histograma resultante de tensores lineales es {'2': 295, '3': 174, '4': 91, '8': 0}, con embeddings a 4 bits y lm_head a 6 bits. No hay información sobre el dataset de preentrenamiento o ajuste del modelo base en la información proporcionada, ni sobre si hubo RLHF o DPO (el checkpoint original de Qwen sí los emplea, pero este repositorio no documenta ese proceso). Tampoco se aportan innovaciones de decodificación especulativa ni atención lineal: la única aportación técnica medible es el esquema de asignación de bits por capa guiado por KL.

## Capacidades

- Generación de texto conversacional en inglés, heredada del checkpoint Instruct de Qwen2.5-72B.
- Razonamiento y matemáticas: la model card reporta 82,1 % en MMLU 5-shot y 83,0 % en GSM8K estricto sobre subconjuntos, lo que indica que la cuantización conserva buena parte de la capacidad del modelo base.
- Generación de código: el autor mide perplexity específica en código Python (3,5566 frente a 2,5563 en bf16), lo que sugiere un uso viable para tareas de programación, aunque con degradación medible.
- Soporte de tool calling y function calling: no verificado en esta conversión; el modelo base lo soporta, pero no hay pruebas en los pesos cuantizados.
- Capacidades de agente y razonamiento multi-paso: no verificadas en esta conversión.
- Multilingüismo: la model card declara únicamente inglés; el modelo base soporta más idiomas, pero no se ha validado aquí.
- Modo thinking, visión o audio: no disponibles en esta conversión.

## Casos de uso

- Inferencia local en Mac de 36 GB o más: el caso de uso principal y documentado. Con 26,80 GB de pesos, el modelo cabe en un Mac Studio o MacBook Pro de 36 GB ajustando el límite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000`), y en equipos de 128 GB como Strix Halo con holgura para KV cache.
- Prototipado de asistentes conversacionales en inglés sin conexión: al ejecutarse con mlx-lm sobre Apple Silicon, permite iterar sobre prompts y plantillas de chat en local sin depender de APIs externas.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia reproducible para estudiar el impacto de la asignación mixta de bits (2/3/4) medida con KL y perplexity sobre pesos publicados.
- Generación y revisión de código en local: la perplexity de 3,5566 en código Python y el tamaño manejable permiten usarlo como asistente de programación en entornos sin GPU NVIDIA, aceptando la degradación respecto a bf16.
- Investigación sobre degradación por cuantización: comparar los resultados de MMLU y GSM8K de este repo con los de una cuantización uniforme de 3 bits (que el autor simula con 84,0 % y 92,0 %) ofrece un punto de partida para estudiar mezclas de precisión.
- Despliegue en estaciones de trabajo Apple para tareas de análisis de texto largo: si se confirma el contexto del modelo base, podría emplearse para resumir o clasificar documentos extensos, aunque no hay validación de contexto largo en esta conversión.

## Benchmarks y rendimiento

Datos medidos por el autor sobre los pesos publicados, dequantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 82,1 % | 83,0 % | 75,0 % |
| 3-bit affine uniforme, grupo 64 (simulado) | 84,0 % | 92,0 % | 76,0 % |

Perplexity sobre los pesos publicados (secuencia 512, dequantizados con `mx.dequantize` en bf16):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32.704 tok) | Python ppl (8.176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 5,0688 | 2,5563 |
| Este repo (leCore Unicron mix) | 26,80 | 2,948 | 7,8869 | 3,5566 |

No se han publicado resultados de benchmarks de tareas downstream adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 26,80 GB de pesos; con overhead de ejecución el autor indica 27,46 GB totales. En Mac de 24 GB no cabe; en 36 GB cabe ajustando el límite de memoria cableada; en 128 GB (Strix Halo) cabe con margen.
- GPU recomendadas: Apple Silicon con memoria unificada de 36 GB o superior (M2 Max, M3 Max, M4 Max, M2/M3 Ultra). No hay soporte documentado para CUDA en esta conversión.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada suficiente; no en RTX 4090 (24 GB) ni en GPUs NVIDIA de 24 GB.
- Opciones de despliegue: mlx-lm es la única vía validada. El autor menciona TensorFold (ROCm, MLX, MPS) como trabajo en curso con PRs abiertos, pero afirma que no se ha generado ningún token desde ningún checkpoint con esos loaders.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen2.5-72B-Instruct-lecore-mlx | 72,7 B | no disponible | MLX safetensors, mixta 2/3/4 bits | other | Hugging Face, 204 descargas |
| Qwen/Qwen2.5-72B-Instruct | 72,7 B | 131.072 tokens (documentacion oficial) | safetensors bf16 | Qwen license | Hugging Face, oficial |
| Cuantizaciones GGUF de Qwen2.5-72B-Instruct (p. ej. Q4_K_M) | 72,7 B | 131.072 tokens | GGUF, 4 bits uniforme | Qwen license | Hugging Face, comunidad |

La comparación directa con cuantizaciones GGUF es la más relevante: ambas son conversiones post-entrenamiento del mismo checkpoint, pero esta versión MLX solo se ejecuta en Apple Silicon, mientras que GGUF funciona en llama.cpp y Ollama sobre CPU y GPU. En rendimiento, el autor reporta que su mezcla queda por debajo de una cuantización uniforme de 3 bits simulada en MMLU (82,1 % frente a 84,0 %) y muy por debajo en GSM8K estricto (83,0 % frente a 92,0 %), lo que sugiere que la asignación greedy por KL no optimiza necesariamente tareas de razonamiento.

## Limitaciones y advertencias

- La model card contiene afirmaciones no verificadas sobre "circuitos" (qwencoin, Leanify, SHA-256) que el propio autor retira o marca como pendientes; la compuerta `forward-reads-circuit` figura como fallida. No deben tomarse como capacidades del modelo.
- La licencia es "other" y no se detalla su texto; antes de un uso comercial hay que consultar la licencia del modelo base Qwen2.5-72B-Instruct en su repositorio oficial.
- Solo se declara inglés; no hay validación multilingüe en esta conversión.
- La cuantización mixta degrada el rendimiento respecto a bf16: perplexity en WikiText-2 de 7,8869 frente a 5,0688, y en código Python de 3,5566 frente a 2,5563.
- Los benchmarks se ejecutaron sobre subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K) con ruido de ±2 a 4 puntos; no son comparables con evaluaciones completas.
- No hay validación de contexto largo, tool calling ni comportamiento agéntico en estos pesos.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- El despliegue está limitado a mlx-lm en Apple Silicon; los loaders alternativos (TensorFold) están en PRs abiertos y sin tokens generados.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que añade ruido e incertidumbre sobre el contenido exacto del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
