# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre la base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti como parte de un estudio de investigación sobre ajuste por preferencias nativo en lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento matemático en indonesio (`id`) sin degradar el rendimiento en inglés, empleando un conjunto de pares de preferencias derivado de GSM8K en indonesio (`sanggusti/gsm8k-id-rft-pairs`).

Se trata de un ajuste LoRA (r=16, alpha=32, todos los módulos lineales) entrenado durante 3 épocas con una tasa de aprendizaje de 5e-6, longitud máxima de 3072 tokens y semilla 44. El checkpoint se publica como artefacto de investigación: la model card lo etiqueta explícitamente como "research artifact" y remite a informes del estudio para conocer su alcance. Su relevancia radica en que documenta de forma reproducible una receta de KTO sobre un modelo pequeño (2B) para una tarea y un idioma específicos, con métricas de evaluación y referencias de linaje completas.

El repositorio ocupa 3.9 GB y se distribuye en formato safetensors con la librería `transformers`. No se especifica la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5_text`, ni el número exacto de parámetros más allá de la denominación "2B" del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (etiqueta `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | Aproximadamente 2B (según el nombre del modelo base `Qwen/Qwen3.5-2B`); recuento exacto no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; inglés evaluado como referencia de regresión |
| Licencia | MIT (según el frontmatter de la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino mediante LoRA con rango 16, alpha 32, dropout 0.05 y módulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_b`, `in_proj_a`, `in_proj_z` y `out_proj`. El método de optimización es KTO (`loss_type: kto`) con beta 0.1, sobre el conjunto `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, 388 filas, cobertura 0.388).

Los hiperparámetros de entrenamiento incluyen batch size 4, acumulación de gradientes 2, learning rate 5e-6 con scheduler coseno (0.5 ciclos, warmup ratio 0.03), weight decay 0.0, max grad norm 1.0, 3 épocas, `train_on_inputs: True` y longitud máxima de 3072 tokens. La evaluación usa el scorer `numeric_match_locale` con temperatura de decodificación 0.0 y hasta 2048 tokens generados, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento matemático en indonesio, evaluado específicamente sobre GSM8K en ese idioma.
- Razonamiento aritmético de varios pasos orientado a problemas de tipo GSM8K.
- Mantenimiento del rendimiento en inglés tras el ajuste (evaluado como regresión).
- Ajuste por preferencias mediante KTO, lo que implica capacidad de alinearse con pares de respuestas preferidas/no preferidas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.
- Capacidades multilingües limitadas a indonesio e inglés según la información disponible.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo KTO afecta al rendimiento matemático en indonesio frente al inglés, con métricas y linaje documentados.
- Evaluación comparativa de recetas KTO: permite contrastar hiperparámetros (rango LoRA, beta, learning rate) contra la base `Qwen/Qwen3.5-2B` usando el mismo split de evaluación (`sanggusti/gsm8k-id@4123fdb5`).
- Tutoría matemática en indonesio: el modelo puede resolver problemas aritméticos de varios pasos en ese idioma, adecuado para prototipos de asistencia educativa en contextos donde el inglés no es la lengua principal.
- Generación de datos sintéticos de razonamiento matemático: al estar ajustado sobre pares de preferencias de GSM8K en indonesio, puede emplearse para producir soluciones candidatas que luego se filtran con el scorer `numeric_match_locale`.
- Regresión multilingüe en pipelines de evaluación: su evaluación en inglés (`gsm8k-en@7b1298ef`) lo hace útil como control para detectar olvido catastrófico al ajustar modelos pequeños en un idioma específico.
- Prototipado de bajo coste en GPU de consumo: al ser un modelo de aproximadamente 2B parámetros en safetensors, puede cargarse en `transformers` para experimentos rápidos de inferencia con temperatura 0.0 y hasta 2048 tokens.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7983 [0.776, 0.819] | 1319 | 0.7908 | +0.76 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint KTO nativo | 0.6869 [0.661, 0.711] | 1319 | 0.6619 | +2.50 | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son de Wilson al 95 %. El delta se expresa en puntos de precisión respecto a la base fijada evaluada sobre el mismo split. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de aproximadamente 2B parámetros en safetensors, la estimación razonable en fp16 ronda los 4-5 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponibles en la model card.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM en fp16, aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay versiones GGUF publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4` | ~2B | No disponible (max_length de entrenamiento 3072) | 0.6869 (n=1319) | MIT | Hugging Face, safetensors |
| `Qwen/Qwen3.5-2B` (base) | ~2B | No disponible | 0.6619 (n=1319) | No disponible en la informacion | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | ~2B | No disponible | No disponible | No disponible | No disponible en la informacion |

La comparativa se limita a la base y al propio checkpoint, ya que no se proporcionan datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado como modelo de producción.
- Licencia MIT declarada en el frontmatter, pero la ficha de Hugging Face indica "no disponible"; conviene verificar la licencia efectiva antes de uso comercial.
- Cobertura de datos limitada: el conjunto de entrenamiento tiene 388 filas y cobertura 0.388, lo que restringe la generalización fuera de la distribución de GSM8K en indonesio.
- Riesgo de alucinación en razonamiento matemático fuera del dominio GSM8K; la evaluación se limita a `numeric_match_locale` sobre ese benchmark.
- Contexto de entrenamiento de 3072 tokens; no se documenta la longitud de contexto nativa del modelo base, por lo que el comportamiento con secuencias más largas no está garantizado.
- Idiomas soportados limitados a indonesio e inglés según la información disponible; no hay evaluación en otras lenguas.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
