# sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1

## Resumen

`dev-gsm8k-min-dpo-discopop-smoke-pref-r1` es un checkpoint de ajuste fino (fine-tuning) de tipo adapter LoRA desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de "native preference tuning" centrado en lenguas de bajos recursos, concretamente el minangkabau o minang (`min`), una lengua austronesia hablada en Sumatra Occidental (Indonesia). El metodo de entrenamiento es DiscOpop, que combina DPO (Direct Preference Optimization) con una pérdida SFT sobre la respuesta elegida (chosen).

El modelo resuelve la necesidad de adaptar un LLM generalista de 2B de parámetros a una lengua de bajos recursos mediante preferencias humanas, manteniendo las capacidades del base sin requerir el reentrenamiento completo. Es relevante como artefacto de investigación reproducible: el autor documenta los hiperparámetros LoRA, la arquitectura del adapter y la línea de linaje experimental.

Se trata de un checkpoint de desarrollo (pilot/smoke run), no de un modelo de producción: no está evaluado, no se han registrado los datos de entrenamiento y sus hiperparámetros más allá de la configuración del adapter no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, base `Qwen/Qwen3.5-2B`) con adapter LoRA |
| Parametros totales | No disponible el recuento verificado; modelo base de 2B de parámetros (recuento sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo del ajuste; idiomas del base no detallados |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 con 2B de parámetros. El adapter LoRA se configura con `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`, aplicado sobre un conjunto amplio de proyecciones: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`, `gate_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b` y `in_proj_a`. La presencia de `in_proj_z`, `in_proj_b` y `in_proj_qkv` indica que el base incorpora bloques atencionales con proyecciones de estado/convolution en la capa de atención, propias de la arquitectura de la serie Qwen 3.5.

El entrenamiento utiliza el metodo DiscOpop (DPO con una pérdida SFT adicional sobre la respuesta elegida), con el objetivo de alinear el modelo hacia preferencias en la lengua minangkabau. El autor no registra los datos de entrenamiento en el repositorio, ni el numero de tokens, ni la composición del dataset. No se documenta si hubo RLHF o DPO adicional más allá del método DiscOpop. El run es un "smoke test" de una serie experimental fuera del registro de la serie (dev run outside the registry).

## Capacidades

- Generación de texto en el idioma objetivo del ajuste (minangkabau), aunque el base Qwen 3.5 es multilingüe.
- Razonamiento y matemáticas: el checkpoint deriva de un estudio sobre GSM8K, pero no hay evaluación publicada que confirme el rendimiento en esta tarea.
- Conversación multi-turno (tag `conversational`).
- Investigación en ajuste por preferencias (preference tuning) y aprendizaje de bajos recursos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión ni audio.
- No se documenta modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el modelo sirve como artefacto experimental para estudiar el efecto de DiscOpop (DPO + SFT sobre chosen) en la lengua minangkabau sobre un base de 2B.
- Reproducibilidad de experimentos: permite reproducir la configuración LoRA publicada (`r=16`, `alpha=32`, `dropout=0.05`, target modules) sobre `Qwen/Qwen3.5-2B` para comparar contra otros checkpoints de la misma serie.
- Evaluación de calidad de adaptación lingüística: util para medir la deriva de un base multilingüe al ser ajustado a una lengua de bajos recursos, antes de aplicar el modelo a producción.
- Prototipado conversacional en minangkabau: el tag `conversational` y la licencia MIT permiten prototipos de diálogo en dicha lengua, siempre que se valide previamente el rendimiento por no estar evaluado.
- Estudio comparativo de metodos de preferencia: como checkpoint de una serie DiscOpop, sirve para comparar DPO puro frente a DPO con pérdida SFT sobre chosen.
- Base para cuantización y despliegue local: al derivar de un modelo de 2B y estar en safetensors, puede convertirse a GGUF y probarse en equipos de consumo para experimentación, con la advertencia de que no hay evals publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "No evals of this checkpoint found in `logs/` (unevaluated)" y que no hay sweep exports que referencien el checkpoint. No se deben inferir números de rendimiento del hecho de que el estudio esté asociado a GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros es "sin verificar" y no se debe inferir el tamano de pesos ni la VRAM a partir de él. Al derivar de un modelo de 2B, en la practica cabría esperar un rango de pocos GB en FP16 y menos en cuantización, pero esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponible en la información publicada.
- Cabe en GPU de consumo: no confirmado (el tamano del repo es de 3.9 GB, lo que sugiere un conjunto de pesos y adapter manejable, pero no es un dato de VRAM de inferencia).
- Opciones de despliegue: `transformers` (librería declarada), compatible con endpoints; vLLM, llama.cpp, Ollama o TGI no están documentados como compatibles en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1` | Base 2B (sin verificar) | No disponible | Sin evaluar | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | Benchmark del base no aportado | Ver licencia del base | Hugging Face |
| Otros checkpoints de la serie DiscOpop | No disponible | No disponible | No disponible | No disponible | No disponible |

Alternativas de la misma categoría (adaptaciones LoRA a lenguas de bajos recursos sobre modelos de ~2B) no están documentadas en la información disponible. No se conocen modelos comparables con datos verificables de esta ficha.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no es un modelo final ni destinado a producción.
- No evaluado: no hay resultados de benchmarks que confirmen su calidad en minangkabau ni en tareas como GSM8K.
- Los datos de entrenamiento no están registrados en el repositorio; no se conoce composición, tamano ni procedencia.
- Hiperparámetros incompletos: solo se documenta la configuración del adapter LoRA; el resto de hiperparámetros de entrenamiento no está registrado.
- Riesgo de alucinación: no cuantificado; al ser un ajuste por preferencias sobre un base generalista, el base mantiene sus sesgos y tasas de alucinación, que no se han medido.
- Sesgos conocidos: no documentados por el autor; los sesgos del base Qwen 3.5 subyacen al checkpoint.
- Limitaciones de idioma: solo `min` está declarado como idioma en la model card; el soporte multilingüe del base no se detalla.
- Licencia MIT declarada para el repositorio, pero conviene verificar las condiciones de la licencia del base (`Qwen/Qwen3.5-2B`) antes de uso comercial.
- Etiquetas `endpoints_compatible` y `region:us` presentes en los metadatos del repo; el alcance del recuento de parámetros está sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
