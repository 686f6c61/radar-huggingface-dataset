# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con pérdida sigmoide) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio de ajuste de preferencias nativo para lenguas con pocos recursos (`s01c_language_medium`, semilla 22). El entrenamiento se centra en indonesio (`id`) y utiliza el conjunto `sanggusti/gsm8k-id-rft-pairs` (388 filas, revisión fijada) para mejorar el razonamiento aritmético en esa lengua.

El modelo no es un lanzamiento generalista, sino un artefacto de investigación reproducible: la model card documenta hiperparámetros completos (LoRA con r=16, alpha=32, beta=0.1, 3 épocas, learning rate 5e-6, longitud máxima 3072), las revisiones exactas de los datasets y las métricas de evaluación con intervalos de confianza de Wilson. Su relevancia radica en mostrar una ganancia medible de precisión en GSM8K en indonesio (+3,71 puntos sobre la base) sin degradar el rendimiento en inglés (+1,52 puntos), lo que sirve como evidencia empírica de que el DPO con datos sintéticos de RFT puede mejorar tareas matemáticas en idiomas de bajos recursos.

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors bajo la librería `transformers`, con la arquitectura `qwen3_5_text` declarada en los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de texto, segun tag del repositorio) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el nombre del checkpoint indica 2B como referencia de la base, pero no se confirma en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso `max_length` de 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) como idioma objetivo; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | DPO (sigmoid) con LoRA |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste DPO con pérdida sigmoide sobre adaptadores LoRA. Los hiperparámetros documentados son: `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05, módulos objetivo `all-linear` (incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), `beta` 0.1, `learning_rate` 5e-6, `lr_scheduler_type` cosine con `warmup_ratio` 0.03, `scheduler_num_cycles` 0.5, `weight_decay` 0.0, `max_grad_norm` 1.0, `batch_size` 4 con `gradient_accumulation_steps` 4 (`per_device_batch_size` 1), 3 épocas, `max_length` 3072, `truncation_mode` `keep_end` y `train_on_inputs` True.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft-pairs` en la revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y una cobertura declarada de 0.388. La evaluación usa el scorer `numeric_match_locale` con temperatura de decodificación 0.0 y un máximo de 2048 tokens generados; los intervalos son de Wilson al 95 % y la referencia base es el modelo base fijado evaluado sobre el mismo split. El linaje del experimento se documenta en `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md` (sección 3).

## Capacidades

- Generación de texto en indonesio e inglés, orientada a razonamiento aritmético y resolución de problemas tipo GSM8K.
- Razonamiento matemático de varios pasos con evaluación por coincidencia numérica (`numeric_match_locale`).
- Ajuste de preferencias mediante DPO sigmoide, que refuerza respuestas correctas frente a incorrectas en el dominio de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; solo se documenta el razonamiento matemático.
- Capacidades multilingües: orientado a indonesio, con regresión medida en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para medir el efecto del DPO sigmoide con LoRA sobre un modelo base de 2B en indonesio, usando el split fijado `sanggusti/gsm8k-id@4123fdb5` y el scorer `numeric_match_locale`.
- Tutoría de matemáticas en indonesio: el modelo puede resolver problemas aritméticos de primaria y secundaria planteados en indonesio, con una precisión medida del 69,90 % en GSM8K-id, adecuada para entornos educativos con revisión humana.
- Generación de datos sintéticos de razonamiento: al estar ajustado con pares de RFT, puede producir trazas de solución en indonesio que alimenten pipelines de destilación o aumento de datos para modelos mayores.
- Regresión multilingüe en pipelines de ajuste: su evaluación en inglés (80,59 %) permite usarlo como control para detectar olvido catastrófico al ajustar modelos Qwen3.5 en otros idiomas.
- Prototipado de asistentes conversacionales en indonesio: con 2B parámetros de base y pesos safetensors, es viable desplegarlo en una GPU de consumo para demos de atención al cliente o FAQ en indonesio, siempre que las respuestas se validen.
- Benchmarking de métodos de preferencia: comparar DPO sigmoide frente a otras variantes (IPO, KTO) sobre el mismo dataset y semilla, usando las métricas y revisiones publicadas como línea base.
- Investigación sobre alineación con datos escasos: con solo 388 filas de entrenamiento, es un caso de estudio de cuánto puede mejorarse un modelo de 2B con datos de preferencia de bajo volumen.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8059 [0.784, 0.826] | 1319 | 0.7908 | +1.52 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DPO-sigmoid nativo | 0.6990 [0.674, 0.723] | 1319 | 0.6619 | +3.71 | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0.0 y máximo de 2048 tokens. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el recuento de parámetros no está verificado y no debe inferirse del nombre del checkpoint ni del tamaño del repositorio (3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio declara `transformers` como librería; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2 | no disponible (base Qwen3.5-2B) | no disponible | 0.6990 | MIT | Hugging Face, 61 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | no disponible | 0.6619 | no disponible | Hugging Face |
| Alternativas DPO sobre Qwen3.5-2B en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros checkpoints comparables en la información proporcionada; la única comparación documentada es frente al modelo base en el mismo split.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no está pensado como modelo de producción generalista.
- Riesgo de alucinación: no se documenta una evaluación específica de fidelidad factual; el ajuste se limita a pares de preferencia matemáticos.
- Sesgos conocidos: no disponibles; el entrenamiento con 388 filas y una única semilla (22) limita la generalización.
- Cobertura de idioma: solo se evalúa indonesio e inglés; el comportamiento en otras lenguas no está medido.
- Restricciones de licencia: la model card declara MIT, pero la licencia del modelo base `Qwen/Qwen3.5-2B` no se detalla en la información disponible y debe verificarse antes de uso comercial.
- Contexto: la longitud de contexto efectiva del modelo no está documentada; el entrenamiento usó `max_length` 3072 y la evaluación 2048 tokens de generación.
- Datos de entrenamiento de bajo volumen (388 filas, cobertura 0.388) y una sola semilla: los deltas positivos deben interpretarse con cautela.
- El recuento de parámetros no está verificado; no se deben derivar estimaciones de VRAM del nombre del checkpoint ni del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
