# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigacion dentro de un estudio de ajuste nativo de preferencias denominado `s01c_language_medium`, orientado a mejorar el razonamiento matematico en javanes (`jv`), un idioma de bajos recursos.

El modelo parte de un adaptador LoRA entrenado sobre el modelo base y se evalua con el scorer `numeric_match_locale` sobre el conjunto de evaluacion `sanggusti/gsm8k-jv`. El resultado principal es una mejora de +3,94 puntos de exactitud en javanes (de 0,2350 a 0,2745) manteniendo practicamente intacto el rendimiento en ingles (+0,91 puntos, de 0,7908 a 0,7998).

Es relevante porque documenta de forma reproducible (revisiones fijadas de datasets, hiperparametros completos y semillas) una receta de DPO para transferir capacidades matematicas a un idioma de bajos recursos sin degradar el rendimiento en ingles. No obstante, se declara explicitamente como artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de la familia Qwen3.5, segun tag del repositorio) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible como spec del modelo; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (repositorio en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo; el modelo base Qwen3.5-2B es multilingue, aunque la model card solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante DPO (Direct Preference Optimization) con perdida sigmoide (`loss_types: ['sigmoid']`, `beta: 0.1`) aplicado como LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. La configuracion LoRA usa rango `lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05` y modulos lineales completos (`all-linear`), incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones especificas de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`).

El entrenamiento usa el dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y cobertura declarada de 0,325. Hiperparametros: `batch_size` 4, `per_device_batch_size` 1, `gradient_accumulation_steps` 4, `learning_rate` 5e-06, scheduler coseno con `warmup_ratio` 0.03 y `scheduler_num_cycles` 0.5, 3 epocas, `max_grad_norm` 1.0, `weight_decay` 0.0, `max_length` 3072, `truncation_mode` `keep_end` y `train_on_inputs: True`. Semilla 77. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en javanes, con foco en resolucion de problemas matematicos de tipo GSM8K.
- Razonamiento aritmetico de varios pasos, evaluado con coincidencia numerica exacta (`numeric_match_locale`).
- Mantenimiento del rendimiento en ingles: el checkpoint conserva el 79,98 % de exactitud en GSM8K en ingles.
- Ajuste por preferencias: el modelo incorpora senales de preferencia del dataset `gsm8k-jv-rft-pairs` mediante DPO sigmoide.
- Soporte multilingue heredado del modelo base Qwen3.5-2B (no documentado en la model card del checkpoint).
- Tool calling, function calling, uso de agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de metodos de DPO en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 77, revisiones fijadas) para estudiar como el DPO sigmoide afecta a la exactitud en javanes frente al modelo base.
- Investigacion sobre transferencia entre idiomas: permite medir el compromiso entre mejora en javanes (+3,94 puntos) y regresion en ingles (+0,91 puntos) con el mismo conjunto de evaluacion `gsm8k-en`.
- Generacion de respuestas matematicas en javanes para entornos educativos experimentales: el modelo puede resolver problemas aritmeticos de varios pasos en javanes, aunque con una exactitud del 27,45 % que lo hace apto solo para prototipos.
- Punto de partida para ajuste adicional: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, se puede reentrenar o fusionar con el modelo base para experimentos posteriores.
- Analisis de sesgos y calidad linguistica en javanes: util como artefacto para estudiar el comportamiento de modelos de 2B en un idioma de bajos recursos con datos limitados (325 pares de preferencia).
- Reproduccion de experimentos: los enlaces de linaje (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`) permiten replicar el pipeline completo de entrenamiento y evaluacion.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, `max_tokens` 2048 e intervalos de Wilson al 95 %.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7998 [0,777; 0,821] | 1319 | 0,7908 | +0,91 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DPO sigmoide nativo | 0,2745 [0,251; 0,299] | 1319 | 0,2350 | +3,94 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado mas resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,9 GB en safetensors, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7` | No disponible (base Qwen3.5-2B) | No disponible (entrenamiento a 3072) | GSM8K jv 0,2745; GSM8K en 0,7998 | MIT | Hugging Face, 116 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | GSM8K jv 0,2350; GSM8K en 0,7908 | No disponible en esta ficha | Hugging Face |
| Alternativas de ajuste DPO para javanes | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base Qwen3.5-2B, con los deltas indicados en la seccion de benchmarks. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no esta pensado para uso en produccion sin validacion adicional.
- Exactitud baja en javanes: 0,2745 sobre 1319 ejemplos, con intervalo de confianza [0,251; 0,299]; el modelo falla en aproximadamente tres de cada cuatro problemas.
- Datos de entrenamiento muy limitados: solo 325 filas del dataset de pares de preferencia, con cobertura declarada de 0,325.
- Riesgo de alucinacion: no se documenta, pero el bajo rendimiento en aritmetica en javanes sugiere respuestas incorrectas frecuentes en ese idioma.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la model card solo declara javanes; el contexto maximo del modelo base no se especifica.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint de investigacion conviene revisar los terminos del modelo base Qwen3.5-2B, no incluidos en esta ficha.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir requisitos de memoria a partir del tamano del repo (3,9 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
