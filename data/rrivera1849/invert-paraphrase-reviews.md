# rrivera1849/invert-paraphrase-reviews

## Resumen

`rrivera1849/invert-paraphrase-reviews` es un ajuste fino de Mistral-7B-v0.3 orientado a la inversión de paráfrasis: dado un texto parafraseado, reconstruye una versión anterior plausible del pasaje. Lo publica el autor rrivera1849 como parte del trabajo «Mitigating Paraphrase Attacks on Machine-Text Detection via Paraphrase Inversion» (Findings of ACL 2025, arXiv:2410.21637), que estudia cómo recuperar el texto original para mejorar la detección de texto generado por máquina.

El checkpoint está entrenado específicamente sobre el dominio RAID MovieReviews (reseñas de películas en inglés), con pares paráfrasis→texto previo. No es un clasificador ni un detector: devuelve texto generado y, según el propio autor, no garantiza recuperar las palabras originales ni identificar autoría. Su relevancia es metodológica: permite evaluar y reforzar técnicas de detección de texto sintético frente a ataques de paráfrasis.

El modelo es un Mistral 7B completo (7.248.023.552 parámetros) en tres shards FP16 safetensors, con tokenizer incluido (~14,5 GB de repositorio), licencia MIT declarada en el Hub y soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Mistral-7B-v0.3) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos publicados en FP16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT declarada en el Hub; aplican también la licencia del modelo base (Apache-2.0) y avisos upstream |
| Formato de pesos | safetensors (3 shards FP16) + tokenizer |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-7B-v0.3`, un transformer decoder-only denso de ~7,25 mil millones de parámetros con atención con ventana deslizante y RoPE, y se ajusta mediante fine-tuning supervisado sobre pares de pasajes: la paráfrasis como entrada y el texto anterior como objetivo. La configuración almacenada y el trainer identifican Mistral-7B-v0.3, aunque el artículo nombra la variante Instruct; los ficheros de split originales no están disponibles para verificarlo.

El prompt de inversión es fijo para ambos tipos de fuente y usa el formato de instrucción de Mistral con etiquetas `[INST]` y un sufijo de salida `###Output:`, con secuencia de parada `\n#####\n`. El cargador oficial (`paraphrase_inversion.Inverter`) fija la revisión `9fa02c2644dab655970d449506c275bf883b4730` y realiza una única generación greedy. Opcionalmente se puede muestrear varias inversiones y seleccionar la más distante estilísticamente mediante ranking LUAR. No se documentan datos de RLHF/DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Generación de texto en inglés orientada a reconstrucción de pasajes previos a una paráfrasis.
- Inversión de paráfrasis en el dominio de reseñas de películas (RAID MovieReviews).
- Generación greedy determinista mediante el loader oficial; muestreo múltiple con selección por ranking LUAR opcional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en detección de texto generado: el modelo permite generar reconstrucciones que simulan un ataque de paráfrasis y evaluar si un detector recupera la señal original.
- Evaluación de robustez de clasificadores: usar las inversiones como entradas adversariales para medir la degradación de detectores de texto sintético en reseñas.
- Reconstrucción estilística en reseñas de cine: recuperar una versión plausible con marcas estilísticas humanas a partir de una paráfrasis, siempre con revisión manual del sentimiento.
- Generación de datos aumentados para entrenamiento: producir pares paráfrasis→texto previo adicionales en el dominio MovieReviews para afinar otros modelos de detección.
- Análisis de preservación de opinión: comparar la polaridad de la paráfrasis y de la reconstrucción para estudiar cuánto cambia el sentimiento tras la inversión.
- Reproducción de experimentos del artículo: ejecutar el pipeline con la revisión fijada y el prompt documentado para replicar los resultados de ACL 2025 Findings.
- Estudio de atribución estilística: emplear el ranking LUAR para seleccionar la inversión más alejada estilísticamente y analizar qué rasgos sobreviven a la paráfrasis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 15-16 GB (7,25 B parámetros × 2 bytes más overhead de KV cache).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para FP16; RTX 4090 (24 GB) suficiente en FP16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en FP16; en GPUs de 8-12 GB requeriría cuantización (no publicada por el autor).
- Opciones de despliegue: el loader oficial `paraphrase_inversion.Inverter` (recomendado, fija revisión y prompt); al ser un Mistral 7B estándar en safetensors, es compatible con vLLM, TGI y transformers, y potencialmente convertible a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda CUDA y una única generación greedy por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rrivera1849/invert-paraphrase-reviews | 7,25 B | no disponible | Inversión de paráfrasis (MovieReviews) | MIT (Hub) + Apache-2.0 base | Hugging Face |
| mistralai/Mistral-7B-v0.3 | 7,25 B | no disponible | Generación de texto general | Apache-2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | no disponible | Instrucciones generales | Apache-2.0 | Hugging Face |

No se dispone de otros checkpoints de inversión de paráfrasis comparables en la información proporcionada; el repositorio del autor menciona varios checkpoints propios con una guía de selección, pero sin datos de rendimiento.

## Limitaciones y advertencias

- La reconstrucción puede alterar el significado, copiar la entrada, reproducir estereotipos o inventar detalles; hay que verificar que se preserve la opinión del reseñista.
- Un texto fluido puede cambiar el sentimiento del pasaje; no debe usarse como evidencia de conducta indebida ni como prueba de autoría.
- El modelo no clasifica autoría ni determina si un pasaje es generado por IA.
- Entrenado solo en inglés y en el dominio RAID MovieReviews; el rendimiento fuera de ese dominio no está documentado.
- La licencia MIT del Hub convive con la licencia Apache-2.0 del modelo base y avisos upstream aplicables; revisar antes de uso comercial.
- La discrepancia entre Mistral-7B-v0.3 (configuración) y la variante Instruct (artículo) no está resuelta, y los ficheros de split originales no están disponibles para verificación.
- El checkpoint fija una revisión concreta en el loader oficial; cambios en el repositorio podrían romper la reproducibilidad si no se usa esa revisión.
- Solo 8 descargas y 0 likes en el Hub: ecosistema de uso muy reducido y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/rrivera1849/invert-paraphrase-reviews
- Implementación: https://github.com/rrivera1849/inversion
- Guía de entrenamiento: https://github.com/rrivera1849/inversion/blob/main/TRAINING.md
- Guía de selección de checkpoints: https://github.com/rrivera1849/inversion#choose-a-checkpoint
- Ranking LUAR: https://github.com/rrivera1849/inversion#how-do-i-choose-among-several-inversions
- Artículo ACL Anthology: https://aclanthology.org/2025.findings-acl.227/
- DOI: https://doi.org/10.18653/v1/2025.findings-acl.227
- arXiv: https://arxiv.org/abs/2410.21637
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
