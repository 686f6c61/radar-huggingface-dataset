# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste por preferencias (DPO con pérdida sigmoid) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti dentro de un estudio denominado "native-preference-tuning" (configuración de serie `s01c_language_medium`, semilla 11). El objetivo es mejorar el rendimiento en razonamiento matemático escolar en indonesio (`id`) sin degradar el rendimiento en inglés.

El ajuste se realizó con LoRA sobre todos los módulos lineales (`all-linear`) usando el dataset `sanggusti/gsm8k-id-rft-pairs` (388 filas, revisión fijada en la model card), derivado de GSM8K traducido al indonesio. El modelo está pensado como artefacto de investigación: la propia model card lo etiqueta como "research artifact" y no declara idiomas soportados en los metadatos de Hugging Face (solo el tag `language: [id]` en el README).

Es relevante porque documenta una receta reproducible de preferencia nativa para un idioma de bajos recursos, con evaluación numérica en dos idiomas y deltas medidos frente al modelo base. Los resultados declarados son modestos pero positivos: +2,58 puntos de exactitud en indonesio y +0,83 en inglés frente al base fijado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformers (modelo de texto `qwen3_5_text`, base Qwen3.5-2B) |
| Parámetros totales | No disponible (el recuento no está verificado; no inferir del tamaño de pesos) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la model card; la configuración de entrenamiento usa `max_length` 3072 |
| Tipos de cuantización | No disponible (no se declaran cuantizaciones publicadas; solo pesos safetensors) |
| Idiomas soportados | `id` (indonesio) según README; campo `language` de HF: no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,9 GB) |

Metadatos adicionales del repo: librería `transformers`, pipeline `text-generation`, tags `low-resource`, `indonesian-languages`, `preference-tuning`, `research`, `lora`, `dpo_sigmoid`, `conversational`, `endpoints_compatible`. Dataset de entrenamiento: `sanggusti/gsm8k-id-rft-pairs`. Modelo base: `Qwen/Qwen3.5-2B` (tag `base_model:adapter`).

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA en todos los módulos lineales (`all-linear`) con los siguientes módulos objetivo: `up_proj`, `k_proj`, `o_proj`, `in_proj_qkv`, `in_proj_b`, `gate_proj`, `out_proj`, `in_proj_z`, `v_proj`, `down_proj`, `q_proj`, `in_proj_a`. Los hiperparámetros declarados son: `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05, `learning_rate` 5e-06, scheduler coseno con 0,5 ciclos, `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, 3 épocas, `per_device_batch_size` 1 con acumulación de gradiente de 4 (batch efectivo de 4), `max_length` 3072 con `truncation_mode` `keep_end`, `train_on_inputs` True.

La optimización es DPO con variante de pérdida `sigmoid`, `beta` 0,1. Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` en la revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y una cobertura indicada de 0,388. No se declara el número de tokens de entrenamiento ni la composición detallada del dataset, ni se documenta RLHF adicional o una fase SFT previa más allá de la referencia al studio de preferencia nativa.

El elemento distintivo es la replicabilidad del linaje: configuraciones en `configs/series/s01c_language_medium.yaml`, pines de revisiones en `data/dataset_revisions.json`, exportaciones de evaluación en `logs/<series>/<benchmark>/<lang>/<condition>/` y registro del estudio en `docs/experiments.md` (sección 3).

## Capacidades

- Generación de texto conversacional (`text-generation`, tag `conversational`).
- Razonamiento matemático escolar en indonesio, entrenado y evaluado con GSM8K traducido (`sanggusti/gsm8k-id@4123fdb5`).
- Mantenimiento del rendimiento en inglés: el checkpoint se evalúa contra el base en `sanggusti/gsm8k-en@675872dd` con delta positivo.
- Ajuste por preferencias (DPO sigmoid), orientado a alinear respuestas en el idioma objetivo.
- Compatibilidad con la librería `transformers` y con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades multimodales (visión, audio): no documentadas; el pipeline declarado es exclusivamente text-generation.
- Modo think / etiquetas think: no documentado en la model card.

## Casos de uso

- Evaluación de métodos de DPO en idioma de bajos recursos: el checkpoint sirve como punto de control experimental comparable frente al base `Qwen/Qwen3.5-2B` en exactitud numérica en indonesio, con intervalos Wilson 95% proporcionados.
- Investigación sobre regresión de idioma en ajustes localizados: el par de evaluaciones `en` e `id` permite medir si el ajuste en indonesio degrada la capacidad en inglés, algo habitual al afinar adaptadores LoRA.
- Tutoría de matemáticas escolares en indonesio para pruebas de concepto: sirve para generar soluciones paso a paso a problemas de aritmética verbal, con evaluación automatizada mediante el scorer `numeric_match_locale`.
- Construcción de pipelines de generación de datos sintéticos en indonesio: el modelo puede usarse para producir pares de soluciones candidatas que servirían como material de anotación o de preferencia.
- Benchmarking de infraestructura de inferencia con modelos de tamaño pequeño (2B): útil para medir latencia, throughput y cuantización en GPUs de consumo antes de escalar a modelos mayores.
- Base para experimentos de destilación o adaptación a otros idiomas de bajos recursos de la misma familia lingüística, reentrenando el adaptador LoRA con el mismo esquema de hiperparámetros documentado.
- Validación de reproducibilidad en investigación académica: al estar documentados semilla, revisiones de dataset y configuración de serie, permite replicar el experimento de forma controlada.

## Benchmarks y rendimiento

Evaluación declarada en la model card con el scorer `numeric_match_locale`, temperatura de decodificación 0,0, `max_tokens` 2048 e intervalos de confianza Wilson al 95%. La referencia base es el modelo base fijado, evaluado sobre el mismo split; el delta se expresa en puntos de exactitud entre el checkpoint y el base.

| Eval | Condición | Exactitud | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint DPO-sigmoid nativo | 0,6876 [0,662; 0,712] | 1319 | 0,6619 | +2,58 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de MMLU, HumanEval, GSM8K nativo en inglés estándar ni otros benchmarks fuera de los dos anteriores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros está explícitamente sin verificar y la ficha advierte de no inferir el tamaño desde el repo (3,9 GB, que incluye pesos del adaptador y posiblemente del modelo base en formato safetensors).
- GPU recomendadas: no disponibles; no se han publicado mediciones ni requisitos.
- Ajuste en GPU de consumo: no confirmado en la model card; el entrenamiento usó `per_device_batch_size` 1, `max_length` 3072 y batch efectivo de 4, lo que sugiere requisitos moderados, pero sin cifras verificadas.
- Opciones de despliegue: `transformers` (librería declarada) y compatibilidad con endpoints; no se mencionan vLLM, llama.cpp, Ollama ni TGI. No hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1` (este) | No disponible (sin verificar) | No disponible | GSM8K-id 0,6876; GSM8K-en 0,7991 (scorer `numeric_match_locale`) | MIT | Hugging Face, 96 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible | No disponible | GSM8K-id 0,6619; GSM8K-en 0,7908 (misma evaluación) | No disponible en la información proporcionada | Hugging Face (referenciado como base) |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Referenciados indirectamente en el linaje del estudio |
| Otros adaptadores DPO para indonesio o GSM8K traducido | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se han identificado en la información proporcionada modelos comparables de terceros del mismo tamaño o tarea con los que establecer una tabla comparativa completa.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente ("Research artifact") y remite al informe del estudio para el alcance; no está validado para uso en producción.
- Alcance de idioma limitado: solo se evalúa indonesio e inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación: típico de modelos de 2B afinados con preferencias sobre un dominio estrecho (problemas aritméticos escolares); no se han publicado tasas de alucinación ni filtros de seguridad.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento con 388 filas introduce sesgo de dominio y de distribución hacia el subconjunto específico del dataset.
- Contexto de entrenamiento de 3072 tokens con truncado `keep_end`: las secuencias más largas se recortan por el inicio, lo que puede afectar a tareas que dependan del preámbulo.
- Licencia MIT: permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia, que debe comprobarse por separado antes de un despliegue comercial.
- Advertencia sobre parámetros: el recuento de parámetros del repo está sin verificar; no debe deducirse el tamaño de pesos ni la VRAM a partir de los 3,9 GB del repositorio.
- Evaluación numérica con n=1319 por condición y un único scorer (`numeric_match_locale`): el delta de +0,83 en inglés está dentro del margen de confianza y no debe interpretarse como una mejora robusta.
- Uso de adaptador LoRA: según las etiquetas (`base_model:adapter`), el checkpoint puede requerir el modelo base para cargarse; conviene verificar el formato de pesos antes de desplegar.
- Etiquetas think: no se documenta si el checkpoint conserva el modo de razonamiento del base; la decodificación de evaluación usó temperatura 0,0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`)
- Dataset de evaluación en indonesio: `sanggusti/gsm8k-id` (revisión `4123fdb5`)
- Dataset de evaluación en inglés: `sanggusti/gsm8k-en` (revisión `675872dd`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper: no disponible
- Blog del autor: no disponible
- Repositorio de código del estudio: no disponible (la model card menciona rutas internas como `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json` y `docs/experiments.md`, sin URL)
- Demo: no disponible
