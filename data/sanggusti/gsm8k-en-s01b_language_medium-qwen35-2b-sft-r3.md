# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino (SFT con LoRA) del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación dentro de un estudio de "native-preference-tuning" (serie `s01b_language_medium`, semilla 33). El objetivo del experimento es medir cómo afecta el ajuste fino en inglés sobre GSM8K a la capacidad aritmética del modelo en inglés y en varios idiomas de Indonesia (indonesio, javanés, minangkabau y sundanés), incluyendo evaluaciones "round-trip".

El modelo no es un modelo de propósito general: es un checkpoint de investigación de 2 B de parámetros (etiqueta de arquitectura `qwen3_5_text`, pesos en `safetensors`, librería `transformers`) entrenado sobre 914 filas del dataset `sanggusti/gsm8k-en-rft` durante 3 épocas con LoRA (`r=16`, `alpha=32`, todos los módulos lineales). Su relevancia es metodológica: demuestra que un ajuste fino en inglés de bajo coste produce mejoras notables en idiomas de bajos recursos (hasta +5,16 puntos en javanés) sin degradar apenas el rendimiento en inglés.

El repositorio ocupa 3,9 GB y no incluye información sobre longitud de contexto, cuantizaciones ni idiomas declarados en los metadatos de Hugging Face (la model card declara `language: [en]` y licencia MIT en el frontmatter, aunque los metadatos de la plataforma no la recogen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (`qwen3_5_text`), con proyecciones lineales en atención y MLP; detalles exactos no disponibles |
| Parametros totales | 2 B (según el nombre del modelo base `Qwen/Qwen3.5-2B`; recuento no verificado en el repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos `safetensors` sin cuantizar) |
| Idiomas soportados | Inglés (declarado en la model card); evaluado además en indonesio, javanés, minangkabau y sundanés |
| Licencia | MIT (según frontmatter de la model card); no disponible en metadatos de Hugging Face |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de texto de 2 B de parámetros de la familia Qwen3.5. El ajuste se realizó mediante LoRA con `r=16`, `alpha=32`, `dropout=0.05` y módulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y proyecciones específicas `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` (típicas de arquitecturas híbridas con componentes de estado espacial o atención lineal, aunque no se detalla la arquitectura interna). Los hiperparámetros de entrenamiento incluyen `batch_size=4`, `learning_rate=2e-4`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3`, `scheduler_num_cycles=0.5` y `train_on_inputs=True`.

Los datos de entrenamiento consisten en 914 filas del dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac...`), una variante de GSM8K en inglés con respuestas de razonamiento (RFT: rejection fine-tuning o reasoning fine-tuning). No se especifica el número total de tokens vistos ni si hubo etapas adicionales de RLHF o DPO. El estudio evalúa con el scorer `numeric_match_locale`, decodificación greedy (`temperature=0.0`) y `max_tokens=2048`, con intervalos de confianza de Wilson al 95 % sobre 1319 ejemplos por condición.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas de matemáticas de primaria en varios pasos).
- Resolución de problemas matemáticos en inglés con precisión del 78,62 % en el split de evaluación nativo.
- Transferencia cross-lingual: el ajuste en inglés mejora el rendimiento en indonesio (+4,17 puntos), javanés (+5,16), minangkabau (+2,88) y sundanés (+4,09) respecto al modelo base.
- Capacidad de "round-trip": el modelo mantiene un rendimiento del 66-74 % cuando se evalúa en splits traducidos de ida y vuelta entre idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües limitadas a los idiomas evaluados en el estudio; no hay declaración formal de cobertura idiomática.

## Casos de uso

- Investigación sobre transferencia cross-lingual en matemáticas: el checkpoint sirve como punto de comparación para medir cuánto de la capacidad aritmética en inglés se transfiere a idiomas de bajos recursos (indonesio, javanés, minangkabau, sundanés) tras un SFT ligero con LoRA.
- Reproducción de experimentos de preference tuning: al publicar hiperparámetros, semilla y revisiones de datasets, permite replicar la serie `s01b_language_medium` y comparar variantes (por ejemplo, `r3` frente a otras rondas).
- Evaluación de métodos de ajuste eficiente (LoRA): útil para estudiar el efecto de `r=16` y `alpha=32` sobre módulos lineales concretos en un modelo de 2 B.
- Benchmarking de robustez multilingüe: los splits "round-trip" permiten analizar la degradación del razonamiento matemático cuando los enunciados se traducen automáticamente.
- Docencia y formación: ejemplo reproducible de pipeline SFT con `transformers` y `safetensors` sobre un dataset pequeño (914 filas) y un modelo pequeño (2 B).
- Generación de problemas matemáticos de primaria en inglés como tarea auxiliar, siempre que se valide la corrección numérica con un scorer externo.

## Benchmarks y rendimiento

Evaluación con `numeric_match_locale`, `temperature=0.0`, `max_tokens=2048`, n=1319 por condición. Intervalos de confianza de Wilson al 95 %. Delta = checkpoint menos modelo base en puntos de precisión.

| Evaluación | Condición | Precisión | Base | Delta | Dataset |
|---|---|---|---|---|---|
| en | nativo (idioma de entrenamiento = evaluación) | 0,7862 [0,763; 0,807] | 0,7908 | -0,45 | `sanggusti/gsm8k-en@7b1298ef` |
| en (pro1) | nativo sobre re-instanciación pro1 | 0,7475 [0,723; 0,770] | 0,7460 | +0,15 | `sanggusti/gsm8k-en-pro1@aea87643` |
| id | ancla en inglés (entrenado en en) | 0,7036 [0,678; 0,728] | 0,6619 | +4,17 | `sanggusti/gsm8k-id@4123fdb5` |
| id (rt) | split round-trip | 0,7415 [0,717; 0,764] | no disponible | no disponible | `sanggusti/gsm8k-id-rt@8f456925` |
| jv | ancla en inglés (entrenado en en) | 0,2866 [0,263; 0,312] | 0,2350 | +5,16 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (rt) | split round-trip | 0,6740 [0,648; 0,699] | no disponible | no disponible | `sanggusti/gsm8k-jv-rt@7412f485` |
| min | ancla en inglés (entrenado en en) | 0,3063 [0,282; 0,332] | 0,2775 | +2,88 | `sanggusti/gsm8k-min@d468efb6` |
| min (rt) | split round-trip | 0,6649 [0,639; 0,690] | no disponible | no disponible | `sanggusti/gsm8k-min-rt@32a21140` |
| su | ancla en inglés (entrenado en en) | 0,2851 [0,261; 0,310] | 0,2441 | +4,09 | `sanggusti/gsm8k-su@f1708e79` |
| su (rt) | split round-trip | 0,6854 [0,660; 0,710] | no disponible | no disponible | `sanggusti/gsm8k-su-rt@83cd9ad4` |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 2 B en `safetensors` en `fp16`/`bf16` ocupa aproximadamente 4 GB de pesos; el repo completo ocupa 3,9 GB.
- GPU recomendadas: no se especifican. Por tamaño, cabría en GPUs de consumo con 8-12 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) en precisión reducida; en A100/H100 sería trivial pero innecesario.
- Cabe en GPU de consumo: probablemente sí en `fp16`/`bf16` con 8 GB o más, aunque no hay confirmación en la model card.
- Opciones de despliegue: `transformers` (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3` | 2 B | no disponible | 0,7862 (scorer `numeric_match_locale`) | MIT (según model card) | Hugging Face, 59 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2 B | no disponible | 0,7908 (mismo scorer) | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01b_language_medium` | 2 B | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de otros modelos comparables de 2 B en la información proporcionada para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- El ajuste en inglés no mejora el rendimiento nativo en inglés (delta -0,45 puntos), aunque sí mejora el rendimiento en los idiomas de Indonesia evaluados.
- El rendimiento absoluto en javanés, minangkabau y sundanés es bajo (28-31 % en el ancla en inglés), lo que limita su uso directo en esos idiomas.
- Riesgo de alucinación en problemas matemáticos: aunque el scorer numérico mitiga parcialmente el problema, no se evalúa la corrección del razonamiento intermedio.
- No se documenta la longitud de contexto máxima ni el comportamiento con entradas largas.
- La licencia MIT aparece solo en el frontmatter de la model card; los metadatos de Hugging Face no la recogen, por lo que conviene verificarla antes de uso comercial.
- No se especifican sesgos conocidos, datos de entrenamiento completos ni composición del dataset más allá de las 914 filas de `gsm8k-en-rft`.
- El recuento de parámetros de 2 B proviene del nombre del modelo base y no está verificado en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-en-pro1`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-rt`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-jv-rt`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-min-rt`, `sanggusti/gsm8k-su`, `sanggusti/gsm8k-su-rt` (referenciados en la model card; no se proporcionan URLs directas)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
