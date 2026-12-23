# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r4

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r4` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación. El modelo aplica DiscOpop, una variante de DPO combinada con pérdida de SFT sobre la respuesta elegida (`loss_types = ['discopop', 'sft']`, pesos `[1.0, 1.0]`), sobre el conjunto de pares `sanggusti/gsm8k-id-rft-pairs` (388 filas, revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`).

El objetivo declarado es el ajuste de preferencias en un idioma de bajos recursos (`id`, indonesio) dentro de un estudio denominado `s01c_language_medium`, con semilla 44. El entrenamiento se realizó con LoRA (`lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, todos los módulos lineales) durante 3 épocas, con `max_length = 3072`, `learning_rate = 5e-06` y `beta = 0.1`.

Su relevancia es metodológica más que de rendimiento: sirve como punto de control reproducible para estudiar cómo afecta el ajuste de preferencias nativo en indonesio al rendimiento aritmético, midiendo simultáneamente la regresión en inglés. Los resultados publicados muestran un delta de +0,08 puntos en inglés y +0,00 en indonesio respecto al modelo base, es decir, sin mejora medible en la tarea objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del Hub no está verificado y no debe inferirse) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó `max_length = 3072` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el modelo base es multilingüe, pero la card solo declara `id` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamano del repositorio | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | LoRA + DiscOpop (DPO con pérdida SFT sobre la respuesta elegida) |
| Dataset de entrenamiento | `sanggusti/gsm8k-id-rft-pairs` (388 filas) |
| Semilla | 44 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante LoRA con `target_modules` que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección de estado `in_proj_qkv`, `in_proj_a`, `in_proj_b` y `in_proj_z`, lo que sugiere la presencia de capas híbridas con proyecciones de estado en el modelo base. El rango LoRA es 16 con alpha 32 y dropout 0,05.

El entrenamiento usa el método DiscOpop, que combina una pérdida DPO (`beta = 0.1`, `discopop_tau = 0.05`) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se ejecutaron 3 épocas con `per_device_batch_size = 1`, `batch_size = 4`, `gradient_accumulation_steps = 4`, optimizador con scheduler coseno (`scheduler_num_cycles = 0.5`), `warmup_ratio = 0.03`, `weight_decay = 0.0`, `max_grad_norm = 1.0`, `min_lr_ratio = 0.0`, `train_on_inputs = True` y `truncation_mode = keep_end`. El conjunto de datos tiene 388 filas con cobertura declarada de 0,388.

## Capacidades

- Generación de texto conversacional en indonesio, orientada a la resolución de problemas aritméticos de estilo GSM8K.
- Razonamiento matemático de nivel escolar (la tarea objetivo es GSM8K traducido al indonesio).
- Ajuste de preferencias para alinear las respuestas con pares de respuestas elegidas/rechazadas del dataset `gsm8k-id-rft-pairs`.
- Capacidades heredadas del modelo base Qwen3.5-2B (generación de texto general, multilingüismo), aunque no están documentadas en esta ficha.
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible` en los tags) y con la librería `transformers`.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de control reproducible (semilla 44, hiperparámetros documentados) para comparar variantes de DiscOpop frente a DPO estándar o SFT puro en indonesio.
- Evaluación de regresión multilingüe: permite medir si el ajuste en indonesio degrada el rendimiento en inglés, con un protocolo de evaluación ya definido (`numeric_match_locale`, temperatura 0,0, 2048 tokens máximos, intervalos de Wilson al 95 %).
- Reproducción de experimentos de alineación: la card documenta la configuración de la serie (`configs/series/s01c_language_medium.yaml`), las revisiones de datos fijadas y las exportaciones de evaluación, lo que facilita replicar el pipeline completo.
- Generación de respuestas matemáticas en indonesio para conjuntos de datos sintéticos: el modelo puede usarse para producir soluciones paso a paso a problemas aritméticos en indonesio, útiles como datos de entrenamiento o de evaluación para modelos más grandes.
- Línea base para estudios de destilación o ajuste posterior: al ser un adaptador LoRA sobre un modelo de 2B, puede servir como referencia de partida en experimentos de ajuste continuado con otros métodos de preferencias.
- Pruebas de integración en pipelines de `transformers`: el formato safetensors y la compatibilidad con endpoints permiten desplegarlo en entornos de evaluación automatizada sin infraestructura especializada.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7915 [0,769; 0,813] | 1319 | 0,7908 | +0,08 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint DiscOpop nativo | 0,6619 [0,636; 0,687] | 1319 | 0,6619 | +0,00 | `sanggusti/gsm8k-id@4123fdb5` |

El ajuste no produce mejora medible en la tarea objetivo en indonesio (delta +0,00) y mantiene el rendimiento en inglés dentro del margen de error (+0,08).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El recuento de parámetros del Hub no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y con endpoints del Hub; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 3,9 GB, dato que puede orientar sobre el espacio en disco necesario, pero no sobre la VRAM de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/...-qwen35-2b-discopop-r4`) | No disponible | No disponible (entrenamiento a 3072) | 0,6619 (n=1319) | MIT | Hugging Face, 136 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,6619 (n=1319) | No disponible en esta ficha | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no está validado para uso en producción.
- Sin mejora medible en la tarea objetivo: el delta en indonesio es +0,00 y en inglés +0,08, ambos dentro del margen de error, por lo que no hay evidencia de que el ajuste aporte beneficio.
- Dataset muy pequeño: 388 filas con cobertura de 0,388, lo que limita la generalización y aumenta el riesgo de sobreajuste a los pares de preferencia.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; el modelo hereda el comportamiento del base Qwen3.5-2B.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: la card solo declara indonesio (`id`) como idioma; el comportamiento en otros idiomas no está documentado salvo la evaluación de regresión en inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no obstante, el modelo base tiene su propia licencia, que debe verificarse antes de su uso.
- Formato del adaptador: los tags indican `lora` y `base_model:adapter:Qwen/Qwen3.5-2B`; debe comprobarse si el repositorio contiene pesos fusionados o un adaptador LoRA que requiera cargar el modelo base.
- Contexto efectivo: no se documenta la longitud de contexto nativa del modelo; el entrenamiento truncó a 3072 tokens con `truncation_mode = keep_end`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
