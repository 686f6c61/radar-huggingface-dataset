# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint LoRA de ajuste fino por preferencias (KTO) derivado del modelo base Qwen/Qwen3.5-2B, publicado por Gusti Triandi Winata (usuario `sanggusti`) dentro de un estudio sobre ajuste con preferencias nativas en entornos de bajos recursos (`s01c_language_medium`, semilla 44). El objetivo es mejorar el rendimiento en razonamiento aritmetico en indonesio utilizando el conjunto de pares de preferencia `sanggusti/gsm8k-id-rft-pairs` (388 filas).

El modelo se presenta como un artefacto de investigacion para evaluar metodos de ajuste por preferencias sobre un modelo de 2B parametros, con licencia MIT y compatible con el ecosistema `transformers`. La etiqueta `qwen3_5_text` y los modulos objetivo del LoRA indican que el backbone es de tipo texto con some soporte de arquitectura hibrida (aparicion de `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`).

La relevancia actual radica en que documenta de forma reproducible un flujo de trabajo de ajuste KTO multilingue con benchmarks publicados (6869 de exactitud en GSM8K en indonesio frente a 6619 del base), lo que permite comparar tecnicas de alineacion sobre modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-2B (tag `qwen3_5_text`, con modulos de proyeccion `in_proj_*`/`out_proj` que sugieren componentes hibridos) |
| Parametros totales | 2B (tamano del base Qwen/Qwen3.5-2B, no verificado en el recuento) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 3072 (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `id` (indonesio) segun la model card; ingles evaluado como referencia |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) aplicado sobre Qwen/Qwen3.5-2B, con `target_modules` en todas las proyecciones lineales (`gate_proj`, `k_proj`, `q_proj`, `down_proj`, `in_proj_qkv`, `in_proj_b`, `up_proj`, `in_proj_a`, `in_proj_z`, `o_proj`, `v_proj`, `out_proj`). El entrenamiento usa KTO (Kahneman-Tversky Optimization) con `beta: 0.1`, `loss_type: kto`, `train_on_inputs: True`, y optimizacion con LR `5e-06`, scheduler cosine (`scheduler_num_cycles: 0.5`), calentamiento del 3% (`warmup_ratio: 0.03`), batch efectivo de 4 (`per_device_batch_size: 2`, `gradient_accumulation_steps: 2`), `max_grad_norm: 1.0`, `weight_decay: 0.0` y 3 epocas.

El conjunto de datos es `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas, lo que representa una cobertura de 0.388 segun la tabla de la model card. No se indica la composicion detallada del dataset ni si hubo etapas previas de SFT o RLHF.

## Capacidades

- Generacion de texto conversacional en indonesio (`language: [id]`).
- Razonamiento aritmetico de problemas tipo GSM8K en indonesio e ingles.
- Ajuste fino por preferencias (KTO) que incrementa la exactitud numerica frente al modelo base.
- Uso como adaptador LoRA sobre Qwen/Qwen3.5-2B en pipelines `transformers`.
- Compatible con endpoints conversacionales (tag `endpoints_compatible`).
- Capacidades multilingues: indonesio e ingles en evaluacion; otras lenguas no documentadas.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en ajuste por preferencias: permite reproducir y comparar KTO frente a SFT/DPO sobre un backbone de 2B usando las semillas y configuraciones publicadas.
- Razonamiento aritmetico en indonesio: se puede desplegar como asistente para resolver problemas de GSM8K en ese idioma, con una exactitud documentada de 0.6869 frente a 0.6619 del base.
- Evaluacion de regresiones cross-linguales: util para medir cuanto se degrada o mejora el rendimiento en ingles (delta +0.76) al especializar un adaptador en indonesio.
- Fine-tuning continuado de bajo coste: al ser un adaptador LoRA de rango 16, se puede fusionar sobre Qwen/Qwen3.5-2B y seguir entrenando con nuevos conjuntos de pares de preferencia.
- Docencia y formacion tecnica: sirve como ejemplo documentado de un flujo completo de entrenamiento KTO con hiperparametros y evaluaciones con intervalos de confianza Wilson.
- Prototipado de asistentes de matematicas en contextos de bajos recursos: el tamano de 2B y la licencia MIT permiten experimentar sin restricciones comerciales, siempre con la advertencia de que se trata de un artefacto de investigacion.
- Banco de pruebas de inferencia: con 3.9 GB de repositorio y 11.9k tokens de contexto maximo de entrenamiento, se puede usar para medir throughput y calidad en despliegues compactos.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048 e intervalos Wilson 95%. La referencia base es el modelo Qwen/Qwen3.5-2B evaluado en el mismo split; el delta se expresa en puntos de exactitud.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7983 [0.776, 0.819] | 1319 | 0.7908 | +0.76 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint KTO nativo | 0.6869 [0.661, 0.711] | 1319 | 0.6619 | +2.50 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; no debe inferirse a partir del recuento de parametros. El repositorio ocupa 3.9 GB.
- GPU recomendadas: no disponible; el tamano del base es de 2B parametros.
- Cabe en GPU de consumo: no confirmado en la documentacion; depende de la cuantizacion no especificada.
- Opciones de despliegue: `transformers` con el adaptador LoRA sobre Qwen/Qwen3.5-2B; compatible con endpoints conversacionales. No se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4` | 2B (base) | 3072 | GSM8K-en 0.7983; GSM8K-id 0.6869 | MIT | Hugging Face, 106 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | GSM8K-en 0.7908; GSM8K-id 0.6619 | la del base, no disponible | Hugging Face |
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r4` | 2B (base) | no disponible | no disponible | no disponible | Hugging Face |
| `sanggusti/dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1` | 2B (base) | no disponible | no disponible | no disponible | Hugging Face (84 descargas) |

No se han encontrado comparativas directas con alternativas de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Es un artefacto de investigacion; la model card remite a los informes del estudio para conocer el alcance, que no se incluyen.
- Licencia MIT: permite uso comercial y modificaciones, pero debe conservarse el aviso de copyright y no hay garantia de idoneidad.
- Riesgo de alucinacion tipico de modelos de 2B y de modelos ajustados con preferencias; no se han publicado tasas de alucinacion.
- Cobertura de datos baja: el conjunto de entrenamiento tiene 388 filas (cobertura 0.388), por lo que la generalizacion a dominios o idiomas distintos no esta demostrada.
- Idiomas: solo se documenta indonesio; el ingles se usa como control de regresion. No hay evidencia sobre castellano u otras lenguas.
- Contexto: no se confirma la ventana de contexto completa del base; 3072 es el `max_length` de entrenamiento, no necesariamente la ventana de inferencia.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; debe validarse antes de uso en produccion.
- No se confirman cuantizaciones disponibles ni soporte en motores de inferencia alternativos a `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4
- Perfil del autor: https://huggingface.co/sanggusti
- Lista de modelos con la etiqueta `indonesian-languages`: https://huggingface.co/models?other=indonesian-languages
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
