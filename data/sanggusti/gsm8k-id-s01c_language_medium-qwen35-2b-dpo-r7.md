# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste por preferencias nativo denominado `s01c_language_medium`, orientado a mejorar el razonamiento aritmetico en indonesio (`id`) sobre el conjunto de datos GSM8K traducido, manteniendo al mismo tiempo el rendimiento en ingles.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, todas las capas lineales) entrenado durante 3 epocas sobre 388 pares de preferencia del dataset `sanggusti/gsm8k-id-rft-pairs`, con una longitud maxima de 3072 tokens y una tasa de aprendizaje de 5e-06. Se trata de un artefacto de investigacion de bajo recurso, no de un modelo de proposito general.

Su relevancia radica en que documenta de forma reproducible (semilla 77, hiperparametros completos, revisiones fijadas de datasets y evaluaciones con intervalos de Wilson) el efecto de DPO en un idioma de bajos recursos, mostrando una mejora de +3,03 puntos en indonesio y +2,43 puntos en ingles respecto al base en el scorer `numeric_match_locale`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3072 tokens (longitud maxima usada en entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de tipo texto (`qwen3_5_text`). El adaptador se aplica a todas las capas lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b` y `in_proj_a`. La presencia de modulos `in_proj_*` sugiere componentes de atencion lineal o hibridos en el base, aunque la model card no detalla la arquitectura interna del mismo.

El entrenamiento usa DPO con perdida sigmoide (`loss_types: ['sigmoid']`), beta=0.1, 3 epocas, batch efectivo de 16 (batch_size 4 x gradient_accumulation_steps 4, con per_device_batch_size 1), learning rate 5e-06 con scheduler coseno, warmup_ratio 0.03, weight_decay 0.0, max_grad_norm 1.0, lora_r 16, lora_alpha 32, lora_dropout 0.05, `train_on_inputs: True` y truncation_mode `keep_end`. Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953...`), con 388 filas y cobertura 0.388. No se indica el numero total de tokens de entrenamiento ni si hubo fases adicionales de RLHF.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles (etiqueta `conversational`).
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en un idioma de bajos recursos.
- Capacidad multilingue limitada: el entrenamiento se centra en `id`, con evaluacion de regresion en `en`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla, hiperparametros y revisiones fijadas) para estudiar el efecto de DPO sigmoide sobre un modelo de 2B en indonesio.
- Evaluacion de regresion multilingue: permite medir si el ajuste en indonesio degrada o mejora el rendimiento en ingles, con datos de evaluacion publicados (+2,43 puntos en `en`).
- Experimentos de destilacion o merging de adaptadores: al ser un LoRA de r=16 sobre Qwen3.5-2B, puede combinarse con otros adaptadores o fusionarse para comparar configuraciones.
- Prototipado de tutoria matematica en indonesio: para preguntas de aritmetica de nivel escolar (GSM8K), el modelo alcanza un 69,22 % de acierto numerico en `id`, adecuado para demos internas mas que para produccion.
- Analisis de datos sinteticos de preferencia: el dataset `gsm8k-id-rft-pairs` y el checkpoint permiten estudiar como se comportan los pares de preferencia generados por RFT en tareas numericas.
- Baseline para estudios de alineacion: util como referencia en comparativas de metodos DPO (sigmoid frente a otras variantes) sobre el mismo base y dataset.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8150 [0.793, 0.835] | 1319 | 0.7908 | +2.43 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO sigmoide nativo | 0.6922 [0.667, 0.717] | 1319 | 0.6619 | +3.03 | `sanggusti/gsm8k-id@4123fdb5` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parametros y el repo ocupa 3.9 GB (adaptador LoRA mas artefactos); no se infiere VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; al tratarse de un base de 2B, es plausible en GPUs de consumo con cuantizacion, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (`endpoints_compatible`). No se publican pesos GGUF ni configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7` | Base 2B + LoRA (total no disponible) | 3072 (entrenamiento) | id 0.6922; en 0.8150 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del modelo) | No disponible | id 0.6619; en 0.7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B + LoRA | 3072 (entrenamiento) | No disponible | MIT (segun este checkpoint) | No disponible |

No se dispone de datos de benchmarks de terceros para comparar con modelos de la misma categoria en indonesio.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion sin validacion adicional.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de alucinacion; el scorer `numeric_match_locale` solo mide coincidencia numerica.
- Cobertura de datos limitada: 388 filas con cobertura 0.388 del dataset de pares de preferencia, lo que restringe la generalizacion.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: entrenado para indonesio; el rendimiento en otros idiomas distintos de `id` y `en` no esta evaluado.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- Caveat de despliegue: es un adaptador LoRA, no un modelo completo; requiere cargar el base `Qwen/Qwen3.5-2B` y aplicar el adaptador.
- Datos no verificados: el recuento de parametros del Hub no esta verificado; no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Datos de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Datos de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
