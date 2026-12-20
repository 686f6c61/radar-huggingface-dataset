# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint de ajuste por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigacion dentro de un estudio de ajuste por preferencias nativo sobre lenguas de bajos recursos, en concreto javanes (`jv`), usando como datos el conjunto `sanggusti/gsm8k-jv-rft-pairs` (325 filas) para mejorar la resolucion de problemas aritmeticos de tipo GSM8K en javanes.

El modelo se entrena mediante LoRA (r=16, alpha=32, todos los modulos lineales) con 3 epocas, tasa de aprendizaje 5e-06 y longitud maxima de 3072 tokens. Su interes radica en que documenta un resultado medible en un idioma poco representado: +3,64 puntos de exactitud en javanes respecto al base (0,2714 frente a 0,2350, n=1319) sin degradar el ingles (+1,36 puntos, 0,8044 frente a 0,7908). Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (transformer), adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | ~2B en el modelo base (el repositorio incluye pesos en safetensors; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3072 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`) como idioma objetivo; ingles como referencia de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de ~2B parametros, y aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`. El entrenamiento usa DPO con perdida sigmoide (`beta=0.1`), 3 epocas, `batch_size=4` con acumulacion de gradientes de 4 (`per_device_batch_size=1`), `learning_rate=5e-06`, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True` y truncamiento `keep_end`. Semilla 55.

Los datos provienen de `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y una cobertura de 0,325. La evaluacion emplea el scorer `numeric_match_locale`, decodificacion con temperatura 0,0 y hasta 2048 tokens generados, con intervalos de confianza de Wilson al 95 %. El checkpoint pertenece a la serie `s01c_language_medium` del estudio de ajuste por preferencias nativo.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K en javanes e ingles.
- Razonamiento paso a paso orientado a problemas de matematicas de primaria (formato GSM8K).
- Conversacion multi-turno (etiqueta `conversational` en el modelo).
- Ajuste por preferencias que refuerza respuestas correctas en javanes manteniendo el rendimiento en ingles.
- Capacidades multilingues limitadas a javanes e ingles segun la evaluacion publicada; no hay datos de otros idiomas.
- No se documenta soporte de tool calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de DPO en lenguas de bajos recursos: sirve como punto de comparacion reproducible (semilla 55, configuracion `s01c_language_medium`) frente a otros checkpoints de la misma serie.
- Investigacion sobre regresion linguistica: permite medir el equilibrio entre mejora en javanes (+3,64 puntos) y mantenimiento del ingles (+1,36 puntos) con el mismo split de evaluacion.
- Generacion de respuestas aritmeticas en javanes para conjuntos de datos educativos: el modelo puede producir soluciones paso a paso de problemas GSM8K traducidos a javanes.
- Benchmarking de cuantizacion y despliegue: al ser un modelo de ~2B, se puede usar para probar pipelines de inferencia en `transformers` con decodificacion determinista (temperatura 0,0).
- Estudio de adaptadores LoRA: el repositorio documenta modulos objetivo y hiperparametros, lo que permite reproducir o ablar el adaptador sobre el base.
- Validacion de scorers: util para probar el scorer `numeric_match_locale` y la metodologia de intervalos de Wilson en evaluaciones de matematicas multilingues.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO-sigmoide nativo | 0,2714 [0,248; 0,296] | 1319 | 0,2350 | +3,64 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 3,9 GB. Para un modelo de ~2B en fp16 se puede estimar en torno a 4-5 GB de VRAM, pero el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano del base (~2B) es plausible en GPUs consumer con suficiente VRAM, pero no hay dato verificado.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5` | ~2B (base Qwen3.5-2B) | 3072 | 0,2714 (n=1319) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | ~2B | no disponible | 0,2350 (n=1319) | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | ~2B | 3072 | no disponible | MIT (segun el autor) | Hugging Face |

No se dispone de datos de otros modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Exactitud en javanes baja en terminos absolutos (0,2714), lo que implica una tasa de error elevada en tareas aritmeticas.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad ni de seguridad.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT permite uso comercial, pero el alcance del estudio y la calidad del checkpoint no estan garantizados para entornos productivos.
- Cobertura de datos limitada: solo 325 filas de entrenamiento (cobertura 0,325), lo que puede limitar la generalizacion.
- Idiomas: solo se evalua javanes e ingles; no hay evidencia de otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Repositorio de estudio y configuracion (`configs/series/s01c_language_medium.yaml`, `docs/experiments.md`): no disponible como URL en la informacion proporcionada.
