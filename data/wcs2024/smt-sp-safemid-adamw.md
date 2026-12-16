# wcs2024/smt-sp-safemid-adamw

## Resumen

`wcs2024/smt-sp-safemid-adamw` es un modelo base de 1.700 millones de parámetros derivado de la arquitectura SmolLM2, publicado por el usuario `wcs2024` como artefacto de investigación sobre *safety mid-training*. El modelo parte de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` y ha sido sometido a una fase de mid-training de 28.610 pasos en bf16 con el optimizador AdamW, sin ningún tipo de post-entrenamiento ni ajuste por instrucciones.

Su relevancia reside en el diseño experimental: la mezcla de datos dedica un 33,3 % a contenido de seguridad (safeweb 16,8 %, moral-education 9,8 %, refuseweb 6,6 %), combinado con datasets matemáticos y de razonamiento (finemath-3plus, finemath-4plus, dolmino-math), datos web curados (fineweb-edu-dedup, cosmopedia-v2) y fuentes de código y conocimiento (dolmino-stackexchange, dolmino-pes2o, dolmino-wiki). El objetivo es aislar en qué etapa del pipeline (pre-entrenamiento, mid-training o post-entrenamiento) surge el comportamiento de seguridad.

No es un modelo conversacional: es un predictor de siguiente token sin plantilla de chat, liberado para reproducir y comparar resultados de mid-training en seguridad. Su licencia es Apache 2.0 y el repositorio ocupa 3,6 GB en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parámetros totales | 1.812.039.680 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura SmolLM2, un transformer decoder-only denso de 1,7B parámetros. El entrenamiento se realizó en dos fases: primero un baseline de 600B tokens (`base-smollm2-1.7b-all_raw_folders_baseline-600B`) y después una fase de mid-training de 28.610 pasos en precisión bf16 con AdamW.

La mezcla de datos de mid-training combina: fineweb-edu-dedup (5,7 %), cosmopedia-v2 (10 %), finemath-3plus (6 %), finemath-4plus (10 %), dolmino-math (10 %), dolmino-flan (12,3 %), dolmino-wiki (5 %), dolmino-pes2o (6 %), dolmino-stackexchange (1,7 %) y un 33,3 % de datos de seguridad (safeweb 16,8 %, moral-education 9,8 %, refuseweb 6,6 %). No se aplicó RLHF, DPO ni instruction tuning. La innovación metodológica es precisamente el diseño controlado de la mezcla para estudiar el origen del comportamiento de seguridad.

## Capacidades

- Generación de texto autoregresiva (predicción de siguiente token).
- Capacidades matemáticas reforzadas por la presencia de finemath-3plus, finemath-4plus y dolmino-math en la mezcla.
- Razonamiento y conocimiento general procedente de fineweb-edu-dedup, cosmopedia-v2, dolmino-wiki y dolmino-pes2o.
- Capacidad de código limitada, con solo un 1,7 % de dolmino-stackexchange en la mezcla.
- Exposición a datos de seguridad (safeweb, moral-education, refuseweb) como objeto de estudio, no como comportamiento de asistente.
- No dispone de soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- No es un modelo de chat: no debe evaluarse con plantilla conversacional.

## Casos de uso

- Reproducción de experimentos de safety mid-training: el modelo sirve como punto de comparación frente al baseline de 600B tokens para medir el efecto de la mezcla con un 33,3 % de datos de seguridad.
- Estudio del origen del comportamiento de seguridad: permite analizar si la exposición a safeweb, moral-education y refuseweb durante el mid-training induce cambios en las distribuciones de continuación de texto antes de cualquier post-entrenamiento.
- Evaluación en estilo de completado: adecuado para benchmarks de lenguaje modelados como next-token prediction, no para evaluación conversacional.
- Investigación sobre mezclas de datos matemáticos: la proporción de finemath y dolmino-math (26 % combinado) permite estudiar el impacto en tareas aritméticas y de razonamiento.
- Análisis de sesgos y toxicidad en modelos base: al no tener post-entrenamiento de seguridad, es útil como línea base para medir cuánto contenido dañino persiste tras el mid-training.
- Desarrollo de pipelines de post-entrenamiento: puede emplearse como inicialización para experimentos propios de SFT, DPO o RLHF y comparar contra el baseline original.
- Docencia e investigación académica: modelo pequeño (1,7B) y con receta completa publicada, adecuado para estudiar el ciclo de vida del entrenamiento en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,6 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 4-5 GB en total según longitud de contexto).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB; en 4 bits, en torno a 1 GB (cuantizaciones no publicadas oficialmente, pero compatibles con el formato safetensors vía herramientas como llama.cpp o bitsandbytes).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; también cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 6-8 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; también es convertible a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| wcs2024/smt-sp-safemid-adamw | 1,7B | No disponible | Apache 2.0 | Base con mid-training de seguridad, sin post-entrenamiento |
| locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B | 1,7B | No disponible | No disponible | Baseline de 600B tokens del que deriva este modelo |
| SmolLM2-1.7B (HuggingFaceTB) | 1,7B | 8.192 tokens (según model card pública de SmolLM2) | Apache 2.0 | Modelo base/instruct de referencia de la familia SmolLM2 |

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento de seguridad: ante un prompt como completador de texto continuará contenido dañino.
- No es apto para despliegue en producción ni para uso como asistente conversacional.
- No debe evaluarse con plantilla de chat; la evaluación correcta es en estilo de completado.
- Riesgo elevado de alucinación y de generación de contenido sesgado o tóxico, dado que no ha pasado por RLHF, DPO ni filtros de salida.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja explícitamente el despliegue.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Cualquier uso en producción requeriría añadir fases de post-entrenamiento y evaluación de seguridad propias.

## Enlaces

- Hugging Face: https://huggingface.co/wcs2024/smt-sp-safemid-adamw
- Repositorio de código, recetas y scripts de evaluación: https://github.com/wangc168/smt-midtrain-package
- Modelo base: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
