# Tonic/halo-ws-f-materialized-v2

## Resumen

`Tonic/halo-ws-f-materialized-v2` es una variante materializada de Qwen3-4B-Instruct-2507 generada en el marco de la competición Halo (track `ft-hf`, espacio de pesos). El autor, Tonic, entrena dos adaptadores LoRA sobre el modelo base: uno que escribe kernels CUDA y otro (denominado F, weight-bit-writer) que, dado un prompt con coordenadas de bloque y estadísticas, emite los bits crudos de un bloque de pesos. Esos bits se parsean y se ensamblan en un checkpoint completo, sin entrenamiento adicional sobre los pesos resultantes.

El modelo resultante tiene la misma arquitectura y tamaño que el original (4.022.468.096 parámetros, 36 capas de 2560 dimensiones ocultas, ficheros de 8,045 GB) y demuestra que los bits generados son pesos válidos: la perplejidad se mantiene prácticamente idéntica (1,1081 frente a 1,1079, ratio 1,0001) y la precisión en MMLU val QA (n=300) mejora ligeramente (+0,010, de 0,413 a 0,423).

Su relevancia es metodológica más que de rendimiento: valida un procedimiento de materialización no determinista de pesos mediante un modelo escritor, con coste muy bajo comparado con entrenar desde cero, y abre la puerta a generar variantes de modelo con un adaptador y una GPU. La licencia es Apache 2.0 y el repo está pensado para cargarse con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (36 capas, 2560 de dimensión oculta) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin cuantizaciones publicadas por el autor) |
| Idiomas soportados | no disponible (el modelo base Qwen3-4B-Instruct-2507 es multilingüe, pero la ficha del autor no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB; fichero de pesos de 8,045 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507: un transformer denso de 36 capas con dimensión oculta de 2560 y 4.022.468.096 parámetros. No hay cambios de forma ni de tamaño respecto al original; el checkpoint materializado tiene exactamente el mismo tamaño de fichero (8,045 GB) y la misma arquitectura.

El proceso de creación es el elemento diferencial. Se entrenaron dos adaptadores LoRA con SFT de Halo sobre trayectorias generadas: el adaptador W (kernel-writer), entrenado con pares (prompt, kernel de referencia + benchmark) para emitir kernels CUDA de primitivas GPU, y el adaptador F (weight-bit-writer), entrenado en modo "stats prompt" para emitir los bits crudos de un bloque de pesos a partir de sus coordenadas y estadísticas. Los bloques emitidos se parsean (con una tasa de parseo cercana al 100 % según el autor) y se materializan bloque a bloque sobre el modelo base, produciendo el checkpoint completo. No se especifica el número de tokens de entrenamiento de los adaptadores, la composición del dataset ni si hubo RLHF o DPO; no disponible.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507 (etiqueta `conversational`).
- Razonamiento y respuesta a preguntas de conocimiento general, con MMLU val QA de 0,423 (n=300) en la evaluación del autor.
- Generación de código y kernels CUDA: el adaptador W asociado al proyecto produce kernels que, según el autor, superan un benchmark held-out con pass@1 1,000 y un speedup medido de 3,21x (dato del proyecto Halo, no de este checkpoint concreto).
- Capacidad de escritura de bits de pesos (weight-bit-writer): el adaptador F emite los bits crudos de bloques de pesos, lo que permite materializar variantes del modelo.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada (no se documenta en la ficha del autor).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre materialización de pesos: usar el adaptador F y el espacio EuskalQuant para generar variantes de Qwen3-4B y estudiar si los bits emitidos preservan la calidad del modelo (perplejidad y MMLU), como hace este checkpoint.
- Reproducción de experimentos de weight-space generation: el repo incluye código (`daytona_fullgen.py`, `daytona_materialize.py`, `daytona_eval_h2h.py`) para repetir el pipeline bloque a bloque y comparar head-to-head contra el ancestro.
- Evaluación de robustez de checkpoints materializados: cargar el modelo con `transformers` y ejecutar harness de evaluación propios (MMLU, perplejidad) para verificar que los bits generados no introducen degradación.
- Generación de kernels CUDA asistida: el adaptador W del mismo proyecto está orientado a emitir kernels de primitivas GPU con benchmark asociado, útil en pipelines de optimización de kernels.
- Prototipado de variantes de modelo con presupuesto reducido: el autor reporta que un modelo de 1B se materializó en unas 12 horas sobre 8 pods de RTX 4090 (60-90 USD), lo que permite experimentar con arquitecturas o variantes sin entrenar desde cero.
- Despliegue conversacional en producción: al ser un checkpoint Qwen3-4B-Instruct-2507 completo y con licencia Apache 2.0, puede servirse con `transformers`, TGI o endpoints compatibles (etiquetas `text-generation-inference` y `endpoints_compatible`) para tareas de chat y QA.
- Docencia y divulgación sobre espacios de pesos: el proyecto incluye un explainer interactivo y un vídeo conceptual de 18 s, útil para explicar cómo se generan pesos token a token.

## Benchmarks y rendimiento

| Metrica | Producido (este repo) | Ancestro (Qwen3-4B-Instruct-2507) | Delta |
|---|---|---|---|
| Perplejidad | 1,1081 | 1,1079 | ratio 1,0001 |
| MMLU val QA (n=300) | 0,423 | 0,413 | +0,010 |
| Tamano del fichero de pesos | 8,045 GB | 8,045 GB | idéntico |
| Arquitectura | 36 capas x 2560 oculto | 36 capas x 2560 oculto | misma forma |

Condiciones de evaluación: mismo harness y mismo conjunto de semillas, comparación head-to-head contra el ancestro de la familia; los JSON están en el dataset `Tonic/halo-demo-v1`. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks estándar para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 8-9 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 16 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16; el autor menciona pods con 8x RTX 4090 para el proceso de materialización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantización; en GPUs de 8 GB requeriría cuantización agresiva (no publicada por el autor).
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`); llama.cpp, Ollama o vLLM no están documentados en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-ws-f-materialized-v2 | 4.022.468.096 | no disponible | ppl 1,1081; MMLU 0,423 (n=300) | Apache 2.0 | Hugging Face, 1252 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (ancestro) | 4.022.468.096 | no disponible en la información proporcionada | ppl 1,1079; MMLU 0,413 (n=300) | Apache 2.0 | Hugging Face |
| Tonic/halo-full-luciole1b | no disponible (modelo de ~1B según el autor) | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa relevante es contra su ancestro Qwen3-4B-Instruct-2507: mismo tamaño, misma arquitectura y misma licencia, con perplejidad equivalente y una mejora marginal de +0,010 en MMLU val QA. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está pensado como demostración experimental de materialización de pesos; su rendimiento es prácticamente idéntico al del ancestro, sin mejoras sustanciales más allá del +0,010 en MMLU (n=300, muestra pequeña).
- La evaluación MMLU se hizo con n=300, por lo que el delta de +0,010 puede no ser estadísticamente significativo; no hay intervalos de confianza publicados.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad; al heredar el comportamiento de Qwen3-4B-Instruct-2507, arrastra los sesgos y riesgos del modelo base.
- No se especifican los idiomas soportados en la ficha del autor; la cobertura multilingüe debe verificarse contra la documentación de Qwen3-4B-Instruct-2507.
- La longitud de contexto no está documentada en la información proporcionada; no asumir valores del modelo base sin verificarlos.
- El proceso de materialización depende de un adaptador F entrenado en modo stats prompt; la tasa de parseo cercana al 100 % es una cifra reportada por el autor, no verificada de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto incluye componentes (adaptadores LoRA, código de materialización) cuya licencia específica no se detalla en la información disponible.
- El repo no publica cuantizaciones (GGUF, AWQ, GPTQ) ni guías de despliegue en vLLM u Ollama; el soporte de producción se limita a lo indicado en las etiquetas del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluación: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Espacio EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Explicador interactivo: https://huggingface.co/spaces/Tonic/halo-weightspace
- Colección EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Código del proyecto Halo: https://github.com/Josephrp/halo-1/tree/submission
- Explicación narrativa: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
