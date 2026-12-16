# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo (series `s01b_language_medium`). El modelo está especializado en razonamiento aritmético sobre el conjunto de datos GSM8K en inglés, con el objetivo de evaluar la transferencia de capacidades matemáticas hacia idiomas de bajos recursos (indonesio, javanés, minangkabau y sundanés).

El ajuste se realizó sobre 914 filas de `sanggusti/gsm8k-en-rft` durante 3 épocas con LoRA (`r=16`, `alpha=32`, todos los módulos lineales), y se evaluó con el scorer `numeric_match_locale` a temperatura 0.0. Los resultados muestran una mejora modesta en inglés (+1,44 puntos sobre la base, 0,8052 de exactitud) y ganancias variables en los idiomas de destino, lo que lo convierte en un artefacto de investigación más que en un modelo de producción.

El repositorio ocupa 3,9 GB en formato safetensors y usa la arquitectura `qwen3_5_text` a través de la librería `transformers`. La model card lo declara explícitamente como "research artifact".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, segun tag de la libreria) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (idioma de entrenamiento); evaluado tambien en id, jv, min, su |
| Licencia | MIT (segun la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante SFT con adaptadores LoRA. Los hiperparámetros documentados son: `batch_size=4`, `learning_rate=0.0002`, `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `n_epochs=3`, `max_grad_norm=1.0`, `weight_decay=0.0`, `scheduler_num_cycles=0.5` y `train_on_inputs=True`. Los módulos objetivo de LoRA incluyen `k_proj`, `v_proj`, `q_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_z`, `in_proj_a`, `in_proj_qkv` e `in_proj_b`, lo que sugiere la presencia de capas con proyecciones de estado en el modelo base.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y una cobertura de 0,914. La evaluación se realizó con el scorer `numeric_match_locale`, decodificación greedy (`temperature=0.0`) y un máximo de 2048 tokens, con intervalos de confianza Wilson al 95 %. No se documentan detalles sobre RLHF, DPO ni composición lingüística del dataset de entrenamiento más allá de que el idioma de entrenamiento es `en`.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas tipo GSM8K (problemas verbales de matemáticas de nivel escolar).
- Resolución de problemas matemáticos de varios pasos con salida numérica verificable.
- Capacidad multilingüe parcial y no dirigida: el ajuste se hizo solo en inglés, pero se midió transferencia a indonesio, javanés, minangkabau y sundanés (con resultados muy desiguales).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte de decodificación especulativa ni optimizaciones de inferencia específicas.

## Casos de uso

- Evaluación de transferencia lingüística en investigación: el modelo sirve como punto de medida para estudiar cuánto conocimiento matemático adquirido en inglés se transfiere a idiomas de bajos recursos (id, jv, min, su), dado que la model card publica exactitudes por idioma con intervalos Wilson.
- Reproducción de experimentos de ajuste por preferencias: los hiperparámetros, revisiones de dataset y semilla (`seed 11`) están documentados, lo que permite replicar o comparar configuraciones dentro de la serie `s01b_language_medium`.
- Generación de soluciones numéricas en pipelines de evaluación automática: al evaluarse con `numeric_match_locale` a temperatura 0.0, es adecuado para benchmarks deterministas de aritmética escolar.
- Aprendizaje de técnicas LoRA sobre módulos lineales completos: la configuración de `target_modules` (incluyendo proyecciones de estado como `in_proj_qkv`) sirve de referencia para ajustar otros modelos de la misma familia.
- Estudio de degradación multilingüe: las caídas drásticas en javanés (0,2964) y sundanés (0,2729) frente a inglés (0,8052) lo convierten en un caso de análisis de sesgo lingüístico en modelos pequeños.
- Base para experimentos de round-trip: los splits `rt` (round-trip) permiten medir cómo cambia la exactitud al reformular problemas entre idiomas, útil en trabajos de robustez multilingüe.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos Wilson al 95 %, n=1319 por condición):

| Evaluacion | Condicion | Exactitud | Base | Delta |
|---|---|---|---|---|
| en | nativo (idioma de entreno y eval coinciden) | 0,8052 [0,783, 0,826] | 0,7908 | +1,44 |
| en (pro1) | nativo sobre re-instanciacion pro1 | 0,7498 [0,726, 0,772] | 0,7460 | +0,38 |
| id | ancla en ingles (entrenado en en) | 0,6960 [0,671, 0,720] | 0,6619 | +3,41 |
| id (rt) | split round-trip | 0,7263 [0,702, 0,750] | no disponible | no disponible |
| jv | ancla en ingles | 0,2964 [0,272, 0,322] | 0,2350 | +6,14 |
| jv (rt) | split round-trip | 0,6732 [0,647, 0,698] | no disponible | no disponible |
| min | ancla en ingles | 0,3025 [0,278, 0,328] | 0,2775 | +2,50 |
| min (rt) | split round-trip | 0,6444 [0,618, 0,670] | no disponible | no disponible |
| su | ancla en ingles | 0,2729 [0,250, 0,298] | 0,2441 | +2,88 |
| su (rt) | split round-trip | 0,6899 [0,664, 0,714] | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros del Hub no está verificado y la model card no lo indica; no se debe inferir del tamaño del repositorio (3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card declara `library_name: transformers`, por lo que la vía documentada es `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/...qwen35-2b-sft-r1`) | no disponible | no disponible | 0,8052 | MIT (segun model card) | Hugging Face, 44 descargas |
| `Qwen/Qwen3.5-2B` (base) | no disponible | no disponible | 0,7908 | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01b_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables (mismo tamaño o misma tarea) en la información suministrada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo etiqueta explícitamente como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- Sesgo lingüístico severo: el ajuste se hizo solo en inglés y la transferencia a javanés (0,2964), minangkabau (0,3025) y sundanés (0,2729) es muy inferior a la del inglés (0,8052), con una brecha de más de 50 puntos en el ancla en inglés.
- Riesgo de alucinación en problemas matemáticos: no se documentan mecanismos de verificación ni modo de razonamiento extendido; las respuestas se evalúan solo por coincidencia numérica.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; los idiomas evaluados son de bajos recursos y los resultados en ellos son poco fiables.
- Licencia: la model card indica MIT, pero el campo de licencia del Hub figura como no disponible; conviene verificar antes de uso comercial.
- Sin datos de cuantización, hardware ni despliegue: no hay información sobre requisitos de VRAM, latencia o compatibilidad con motores de inferencia.
- Repositorio con muy poca tracción (44 descargas, 0 likes) y sin datos verificados de parámetros; no hay garantía de mantenimiento ni soporte.
- El campo de idiomas del Hub figura como no disponible aunque la model card declara `language: [en]`.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluacion citados: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-en-pro1`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-rt`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-jv-rt`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-min-rt`, `sanggusti/gsm8k-su`, `sanggusti/gsm8k-su-rt` (repositorios en Hugging Face bajo el usuario `sanggusti`)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la informacion disponible.
