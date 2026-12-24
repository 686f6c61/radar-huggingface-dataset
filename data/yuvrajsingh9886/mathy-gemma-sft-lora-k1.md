# YuvrajSingh9886/mathy-gemma-sft-lora-k1

## Resumen

`YuvrajSingh9886/mathy-gemma-sft-lora-k1` es un adaptador LoRA para el modelo instructivo Gemma-3-270m-it de Google, entrenado por el usuario YuvrajSingh9886 dentro del proyecto Mathy. El adaptador se ha afinado mediante SFT con un ejemplo few-shot (k=1) sobre el conjunto GSM8K de OpenAI, que contiene 7.473 problemas de matemáticas elementales en entrenamiento y 1.319 en test.

El objetivo no es generalista sino especializar un modelo muy pequeño (270 millones de parámetros) en resolución de problemas aritméticos con un formato estructurado de etiquetas `reasoning` y `answer`. La relevancia radica en dos aspectos: por un lado, demuestra que con LoRA de rango bajo (r=16, α=128) y un presupuesto de entrenamiento reducido ejecutado en Apple Silicon (MPS) se puede mejorar la precisión estricta de Gemma-3-270m-it en GSM8K del 6,60 % (k=0 full-FT) al 11,12 % (k=1 LoRA), convirtiéndose en la variante Gemma-3-270m-it con mejor estricta precisión del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-3) con adaptador LoRA |
| Parámetros totales | 270M (modelo base) + adaptador LoRA r=16, α=128, dropout 0,05 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantización | no disponible (no se documentan versiones GGUF/INT8 del adaptador) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA adapter; requiere `google/gemma-3-270m-it` como base) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA sobre `google/gemma-3-270m-it`, un transformer decoder-only de 270 millones de parámetros con atención estándar (Gemma-3). El adaptador se entrena con TRL `SFTTrainer` en precisión `bfloat16` sobre MPS (Apple Silicon), con `r=16`, `α=128`, `dropout=0,05` aplicado a todas las capas lineales. La tasa de aprendizaje óptima encontrada por Optuna es `2,607e-4`, batch efectivo 2 (`bs=1, ga=2`), 4 epochs seleccionando el mejor checkpoint por `eval_loss`, `max_length=1024` y `packing=false`.

El dataset es `openai/gsm8k` (7.473 ejemplos de train, 1.319 de test), con formato de salida que envuelve el razonamiento en etiquetas `reasoning` y el resultado final en etiquetas `answer`. Se entrena con `k=1` ejemplo few-shot (semilla 7). La innovación principal es metodológica: cuantifica estrictamente el impacto de LoRA frente a full fine-tuning sobre un modelo de 270M en tarea matemática, y compara sistemáticamente `k` (k=0, 1, 3) entre variantes. Se advierte que Gemma-3 produce logits NaN en `fp16`, por lo que la evaluación debe realizarse en `bfloat16`.

## Capacidades

- Resolución de problemas aritméticos de palabra (word problems) al estilo GSM8K.
- Generación de cadena de razonamiento paso a paso dentro de etiquetas `reasoning`.
- Extracción controlada de la respuesta final dentro de etiquetas `answer` (formato estricto).
- Capacidad instructiva heredada del modelo base Gemma-3-270m-it (conversacional ligera).
- No se documenta soporte de tool calling, function calling ni uso en modo agente multi-paso.
- Capacidades multilingües muy limitadas: el adaptador se ha entrenado exclusivamente en inglés.
- No dispone de visión, audio ni modos de "thinking" más allá del formato de etiquetas.

## Casos de uso

- Evaluación educativa en aritmética básica: el modelo puede procesar enunciados cortos y devolver la respuesta moldeada en etiquetas `answer`, útil como baseline en aplicaciones de tutoría matemática elementales.
- Investigación de post-entrenamiento de modelos pequeños: sirve como referencia reproducible de la mejora obtenida con LoRA (k=1) frente a full-FT en un modelo de 270M (0,1112 estricta frente a 0,1064).
- Prototipado rápido en Apple Silicon: al entrenarse y evaluarse en MPS con `bfloat16`, se puede iterar localmente sin GPU dedicada para validar hipótesis de SFT en dominios matemáticos.
- Benchmark interno de pipelines de evaluación matemática: puede usarse como objeto de prueba en harness tipo `lm-eval` con las métricas `exact_match,strict-match` y `exact_match,flexible-extract` sobre GSM8K.
- Educación asistida con formato estructurado: el patrón `reasoning`/`answer` permite a herramientas de downstream parsear la traza de razonamiento y separar el resultado numérico final.
- Análisis comparativo entre arquitecturas pequeñas: forma parte de una colección que compara Gemma-3-270m-it con SmolLM2-360M-Instruct bajo el mismo esquema de SFT, permitiendo experimentos controlados sobre tamaño y familia.

## Benchmarks y rendimiento

GSM8K test, n=1319, gen greedy, 3 semillas `{7, 42, 1234}`:

| Métrica | Resultado |
|---|---|
| strict (`exact_match,strict-match`) | 0,1112 ± 0,0022 |
| flex (`exact_match,flexible-extract`) | 0,0662 ± 0,0016 |
| Proper tags (ambas etiquetas cerradas) | no disponible |

Comparativa interna del proyecto Mathy (Gemma-3-270m-it):

| Modelo | Tipo | k | strict |
|---|---|---:|---:|
| mathy-gemma-sft-k0 | Full-FT | 0 | 0,0660 |
| mathy-gemma-sft-k1 | Full-FT | 1 | 0,1064 |
| mathy-gemma-sft-k3 | Full-FT | 3 | 0,0983 |
| mathy-gemma-sft-lora-k0 | LoRA | 0 | 0,0462 |
| mathy-gemma-sft-lora-k1 (este) | LoRA | 1 | 0,1112 |
| mathy-gemma-sft-lora-k3 | LoRA | 3 | 0,1001 |

Referencia en SmolLM2-360M-Instruct (otra familia):

| Modelo | Tipo | k | strict |
|---|---|---:|---:|
| mathy-smollm2-sft-k0 | Full-FT | 0 | 0,1653 |
| mathy-smollm2-sft-k1 | Full-FT | 1 | 0,1825 |
| mathy-smollm2-sft-lora-k0 | LoRA | 0 | 0,1835 |
| mathy-smollm2-sft-lora-k1 | LoRA | 1 | 0,1676 |

Harness: `lm-eval` con tarea GSM8K personalizada (`max_gen_toks=1024`, `batch_size=32`, `bfloat16` en MPS).

## Requisitos de hardware

- VRAM estimada: el modelo base de 270M en `bfloat16` ocupa aproximadamente 540 MB de pesos; con adaptador LoRA y overhead de activaciones, cómodamente por debajo de 2 GB en inferencia.
- GPU recomendadas: cualquier GPU NVIDIA con más de 2 GB (GTX 1650, RTX 3050 en adelante); A100, H100 no son necesarias pero pueden alojar el modelo con holgura.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 2080 Ti, incluso en GPUs de portátil con 4 GB. También funciona en Apple Silicon (M1/M2/M3) vía MPS en `bfloat16`.
- Despliegue: transformers + PEFT es la vía documentada; puede convertirse a GGUF fusionando el LoRA con el base para `llama.cpp` u Ollama, aunque no está publicado ese artefacto.
- Latencia y throughput: no se han publicado mediciones. Con 270M y generaciones de hasta 1024 tokens, la latencia será baja en cualquier GPU moderna; no hay datos concretos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-gemma-sft-lora-k1 | 270M base + LoRA | no disponible | 0,1112 | Apache 2.0 | Hugging Face, adaptador PEFT |
| google/gemma-3-270m-it | 270M | no disponible | no disponible (base) | Gemma Terms | Hugging Face |
| mathy-smollm2-sft-lora-k0 | 360M base + LoRA | no disponible | 0,1835 | Apache 2.0 | Hugging Face, adaptador PEFT |
| mathy-gemma-sft-k1 (full-FT) | 270M | no disponible | 0,1064 | Apache 2.0 | Hugging Face |

Dentro del proyecto Mathy, `mathy-gemma-sft-lora-k1` es el mejor adaptador Gemma-3-270m-it en precisión estricta. En la familia SmolLM2-360M-Instruct los modelos obtienen cifras notablemente mayores (0,1676–0,1835), lo que sugiere que el modelo base de Gemma-3-270m-it es menos favorable para esta tarea con este esquema de SFT.

## Limitaciones y advertencias

- Rendimiento matemático muy bajo en términos absolutos (11,12 % de exactitud estricta en GSM8K); no es apto para uso productivo real.
- `fp16` produce logits NaN en Gemma-3 según el autor: la inferencia debe hacerse en `bfloat16`.
- El adaptador está entrenado solo en inglés y sobre un único dataset (GSM8K); el dominio fuera de aritmética elemental está fuera de su distribución.
- No se han publicado métricas de "proper tags" para este adaptador, lo que impide verificar la tasa de generaciones que respetan exactamente el formato `reasoning`/`answer`.
- Riesgo alto de alucinación en pasos intermedios: el modelo puede producir razonamientos plausibles con resultados incorrectos; no debe confiarse en él sin validación posterior.
- Licencia Apache 2.0 del adaptador, pero hereda las condiciones de uso de Gemma-3 del modelo base; hay que revisar los términos de Gemma al desplegarlo.
- El repositorio tiene 0 descargas y 0 likes: no existe validación por parte de la comunidad ni soporte activo.
- Repo con tamaño 0.0 GB: los archivos del adaptador son muy pequeños y deben combinarse con el base antes de usarse.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-lora-k1
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Colección Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Dataset/logs/evals Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-gemma-sft-lora
- Código y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
