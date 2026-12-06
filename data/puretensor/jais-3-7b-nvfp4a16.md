# puretensor/Jais-3-7B-NVFP4A16

## Resumen

Jais-3-7B-NVFP4A16 es una versión cuantizada del modelo Jais-3-7B de inception42, publicada por PureTensor. Se trata de un transformer decoder-only de aproximadamente 9.000 millones de parámetros (8.999.178.240 según los safetensors) especializado en árabe e inglés, que ha sido comprimido de BF16 a un esquema NVFP4A16 (pesos de 4 bits, activaciones de 16 bits) mediante GPTQ, reduciendo el tamaño del repositorio de 18 GB a 8 GB. El checkpoint se distribuye en formato compressed-tensors con soporte para vLLM y transformers.

El modelo base Jais-3-7B es la tercera generación de la familia Jais, orientada a generación de texto conversacional y razonamiento en árabe. Esta versión cuantizada mantiene la plantilla de chat del modelo original, que exige un campo de razonamiento (etiquetas think) en los turnos del asistente. La relevancia de esta release radica en que demuestra una cuantización FP4 con pérdida de calidad mínima en árabe y matemáticas, y un incremento de throughput de aproximadamente 2x en vLLM sobre GPU Blackwell.

Es una release de prueba, no afiliada ni respaldada por los autores del modelo base, con licencia Apache-2.0. El calibrado se realizó con 2.048 muestras de chat (1.024 en árabe de `arbml/CIDAR` y 1.024 en inglés de `mlabonne/open-perfectblend`), y los benchmarks reportados muestran diferencias estadísticamente no significativas en ArabicMMLU y GSM8K respecto a BF16, y una caída de 0,79 puntos en MMLU inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Jais-3, requiere `trust_remote_code`) |
| Parametros totales | 8.999.178.240 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16 (pesos 4-bit E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor); GPTQ `block_size` 128, `dampening_frac` 0.01, `actorder` static |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `nvfp4-pack-quantized`; compatible con vLLM y transformers (+ `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 36 bloques con capas `Linear` en todas ellas, según detalla la model card de la cuantización. La versión NVFP4A16 cuantiza únicamente los pesos de esas capas `Linear`; se mantienen en BF16 los embeddings de tokens, la cabeza de salida, todas las normalizaciones y todas las activaciones (esquema W4A16). El método de cuantización es GPTQ con orden de activación estático y calibración sobre 2.048 muestras de chat de hasta 2.048 tokens cada una, combinando instrucciones y respuestas en árabe (`arbml/CIDAR`) e inglés (`mlabonne/open-perfectblend`). Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

No se detalla en la información disponible la composición del dataset de preentrenamiento del modelo base, ni si hubo RLHF/DPO. La model card sí menciona que la plantilla de chat del modelo base requiere un campo de razonamiento (`reasoning_content`) en los turnos del asistente, y que para calibración y evaluación se pasó un `reasoning_content` vacío. La innovación técnica destacable es el uso de NVFP4 (formato FP4 con escala FP8 por grupo de 16 y escala FP32 por tensor), que permite servir el modelo con el kernel weight-only FP4 de vLLM (`MarlinNvFp4LinearKernel`) y obtener aproximadamente el doble de throughput que BF16.

## Capacidades

- Generación de texto conversacional en árabe e inglés, con plantilla de chat que incluye campo de razonamiento (etiquetas think).
- Razonamiento y conocimiento factual evaluado en ArabicMMLU (68,38 de accuracy) y MMLU (72,75).
- Razonamiento matemático evaluado en GSM8K (84,08 exact match).
- Capacidad multilingüe limitada a árabe e inglés según los metadatos del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.
- Modo thinking: la plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente (etiquetas think).

## Casos de uso

- Asistencia conversacional en árabe: el modelo puede gestionar diálogos multi-turno en árabe con calidad prácticamente idéntica a BF16 (ArabicMMLU 68,38 frente a 68,51), lo que lo hace adecuado para chatbots de atención al cliente en mercados arabófonos con requisitos de coste de serving reducidos.
- Serving de alto throughput en producción: al ocupar 8 GB en disco frente a 18 GB de BF16 y ofrecer ~2,08x de throughput en vLLM con un solo stream, es adecuado para despliegues con muchas peticiones concurrentes sobre GPU Blackwell.
- Razonamiento matemático en árabe e inglés: con GSM8K de 84,08 (frente a 85,60 en BF16), sirve para tutores o asistentes educativos que resuelvan problemas aritméticos paso a paso, siempre que se acepte una pérdida de ~1,5 puntos.
- Evaluación comparativa de técnicas de cuantización: el checkpoint incluye métricas detalladas de KL divergence, perplejidad y tests pareados de McNemar, por lo que es útil como referencia para investigar el impacto de NVFP4 en modelos bilingües árabe-inglés.
- Generación de contenido bilingüe árabe-inglés: para resúmenes, redacción y traducción informal entre ambos idiomas, aprovechando el calibrado mixto con datos de ambos idiomas.
- Prototipado en estaciones de trabajo con GPU consumer de gama alta: el tamaño de 8 GB permite cargar el modelo en GPUs con 16-24 GB de VRAM (aunque la ganancia de velocidad requiere kernel FP4, típicamente en hardware Blackwell), facilitando experimentación local sin infraestructura de datacenter.
- Despliegue en vLLM con API compatible OpenAI: mediante `vllm serve PureTensorAI/Jais-3-7B-NVFP4A16 --trust-remote-code`, integrándose en pipelines existentes de generación de texto.

## Benchmarks y rendimiento

Resultados reportados por el autor de la cuantización, con BF16 como referencia y lm-evaluation-harness 0.4.13 (sin plantilla de chat, GSM8K flexible-extract):

| Benchmark | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| ArabicMMLU, accuracy (14.455 preguntas) | 68,51 | 68,38 | -0,13 | 565 perdidas, 546 ganadas, p = 0,59 |
| GSM8K, exact match (1.319 problemas) | 85,60 | 84,08 | -1,52 | 70 perdidas, 50 ganadas, p = 0,08 |
| MMLU, accuracy (14.042 preguntas) | 73,54 | 72,75 | -0,79 | 465 perdidas, 353 ganadas, p = 1e-4 |
| WikiText-2 perplexity (131.072 tokens) | 10,13 | 10,42 | +0,29 | |

Divergencia KL respecto a BF16 (teacher-forced, ventanas de 1.024 tokens):

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (ingles) | 131.072 | 0,038 | 0,33 | 90,4% |
| Chat (`HuggingFaceH4/ultrachat_200k`, test_sft, 256 conversaciones, ingles) | 238.748 | 0,076 | 1,11 | 91,3% |
| Arabe (`arbml/CIDAR`, 256 pares desde la fila 9.000) | 64.040 | 0,057 | 0,71 | 90,8% |

Rendimiento en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0) con `MarlinNvFp4LinearKernel`, generaciones greedy de 256 tokens:

| Métrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via completions API (flexible-extract) | 85,44 | 84,23 |
| Throughput, single stream | 1,00x | 2,08x |
| Throughput, 8 concurrentes | 1,00x | 2,08x |
| Throughput, 32 concurrentes | 1,00x | 1,86x |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,0 GB en disco; en vLLM con kernel FP4 se mantienen los pesos empaquetados en 4 bits, por lo que se estima un uso de VRAM en torno a 8-10 GB más overhead de KV cache (no confirmado explícitamente en la información disponible). En transformers los pesos se expanden a 16 bits al cargar, por lo que la VRAM requerida se aproxima a la de BF16 (~18 GB).
- GPU recomendadas: NVIDIA Blackwell (compute capability 12.0) para aprovechar el kernel weight-only FP4 de vLLM; en otras arquitecturas la ganancia de velocidad no está garantizada según la model card.
- Cabe en GPU consumer: sí en términos de tamaño de pesos (8 GB), pero la aceleración FP4 requiere hardware Blackwell; en GPUs consumer no Blackwell el modelo cargaría en transformers expandido a 16 bits.
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/Jais-3-7B-NVFP4A16 --trust-remote-code`) y transformers con `pip install compressed-tensors` y `trust_remote_code=True`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ~2,08x frente a BF16 en single stream y 8 concurrentes, y 1,86x con 32 concurrentes, medido con generaciones greedy fijas de 256 tokens; los valores variarán en otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| puretensor/Jais-3-7B-NVFP4A16 | ~9B | no disponible | Apache-2.0 | safetensors NVFP4A16 | Cuantizado W4A16, foco arabe/ingles, ~2x throughput en vLLM Blackwell |
| inception42/Jais-3-7B (BF16) | ~9B | no disponible | Apache-2.0 | safetensors BF16 | Modelo base sin cuantizar; 18 GB; referencia de calidad |
| Otros modelos arabes de ~7-9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han proporcionado datos de benchmarks de otros modelos comparables en la información disponible, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- En transformers los pesos se expanden a 16 bits al cargar, por lo que el ahorro es solo de disco y descarga; la ganancia de velocidad requiere un motor con kernel FP4, como vLLM.
- Una sola tirada de calibración, sin semillas repetidas; no se ejecutaron evaluaciones de seguridad, dialectos ni contexto largo sobre el modelo cuantizado.
- El autor advierte que las puntuaciones de benchmark pueden moverse uno o dos puntos entre tiradas de calibración de la misma receta; la caída de MMLU es real para este fichero pero pequeña.
- Mantener el comportamiento por defecto del tokenizer: todo el texto de calibración y los benchmarks comienzan con el token de inicio de texto que el tokenizer del modelo añade por defecto. El modelo de 0,9B de la misma familia, cuyo tokenizer no lo añade, falló completamente sin ese token al cuantizarse igual; este checkpoint no se ha probado sin él.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos de lenguaje.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de idioma: solo árabe e inglés según los metadatos.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; la release no está afiliada ni respaldada por los autores del modelo original.
- Es una release de prueba ("test release"), no un artefacto validado para producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Jais-3-7B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Dataset de calibración árabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibración inglés: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de chat para KL: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
