# wcs2024/smt-safept-safemid

## Resumen

smt-safept-safemid es un modelo base de 1.7B parámetros desarrollado por el usuario wcs2024 (con código y recetas en el repositorio wangc168/smt-midtrain-package) como parte de un estudio sobre *safety mid-training*. Se construye a partir de locuslab/safelm-1.7b y aplica una fase de mid-training de 28.610 pasos en bf16 con AdamW sobre una mezcla de datos que incluye un 33,3% de contenido de seguridad (safeweb, moral-education y refuseweb), combinado con datasets educativos y matemáticos como fineweb-edu-dedup, cosmopedia-v2, finemath y dolmino.

El objetivo del modelo es servir como artefacto de investigación para analizar en qué fase del pipeline de entrenamiento (pre-training, mid-training o post-training) emerge el comportamiento de seguridad. Crucialmente, no ha recibido post-training ni instruction tuning: es un predictor de siguiente token, no un modelo conversacional, y no debe desplegarse como asistente. Su relevancia radica en que permite reproducir y comparar resultados de safety mid-training de forma aislada, con una arquitectura SmolLM2 de 1.812.039.680 parámetros y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo SmolLM2 (1.7B) |
| Parametros totales | 1.812.039.680 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura SmolLM2 de 1.7B parámetros, un transformer denso estándar. El punto de partida es locuslab/safelm-1.7b, sobre el que se aplica una fase de mid-training de 28.610 pasos en precisión bf16 con el optimizador AdamW. La mezcla de datos de entrenamiento combina fineweb-edu-dedup (5,7%), cosmopedia-v2 (10%), finemath-3plus (6%), finemath-4plus (10%), dolmino-math (10%), dolmino-flan (12,3%), dolmino-wiki (5%), dolmino-pes2o (6%), dolmino-stackexchange (1,7%) y un 33,3% de datos de seguridad compuesto por safeweb (16,8%), moral-education (9,8%) y refuseweb (6,6%).

No se menciona el número total de tokens procesados ni si hubo fases de RLHF o DPO; de hecho, la model card indica explícitamente que no hay post-training ni instruction tuning. La innovación técnica destacable no es arquitectónica, sino metodológica: el diseño experimental aísla el efecto del mid-training con datos de seguridad frente a otras etapas del pipeline.

## Capacidades

- Generación de texto en estilo de continuación (next-token prediction), no de chat.
- Capacidad de razonamiento y matemáticas derivada del entrenamiento con finemath y dolmino-math, aunque sin post-training que las formalice como habilidades de asistente.
- Conocimiento de dominio educativo y técnico procedente de cosmopedia-v2, dolmino-wiki y dolmino-stackexchange.
- No soporta tool calling ni function calling (no hay instruction tuning).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües: no disponibles / no documentadas.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- Comportamiento de seguridad: el modelo ha sido mid-traineado con un 33,3% de datos de seguridad, pero al no tener post-training no garantiza rechazo de contenido dañino.

## Casos de uso

- Investigación sobre el origen del comportamiento de seguridad: el modelo permite comparar, frente a su modelo base locuslab/safelm-1.7b, cuánto efecto tiene el mid-training con datos de seguridad antes de cualquier post-training, usando los scripts de evaluación del repositorio wangc168/smt-midtrain-package.
- Reproducción de experimentos de safety mid-training: al publicarse con receta completa (28.610 pasos, mezcla de datos, optimizador), sirve para replicar resultados en laboratorios académicos.
- Estudio de mezclas de datos: la proporción documentada (33,3% seguridad, 10% cosmopedia, 10% dolmino-math, etc.) permite analizar el impacto de cada componente en el rendimiento posterior.
- Evaluación en estilo completion: útil para medir tasas de continuación de texto dañino con prompts de completado, tal como recomienda la model card.
- Punto de partida para experimentos propios de post-training: investigadores que quieran comparar si el post-training (SFT/DPO) sobre un modelo ya expuesto a datos de seguridad produce mejores resultados que sobre un base sin ese mid-training.
- Benchmarking de modelos base pequeños: con 1.7B parámetros y licencia Apache 2.0, puede emplearse como referencia en estudios comparativos de modelos base de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,6 GB solo para pesos (1.812.039.680 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica unos 4-5 GB.
- En cuantización de 8 bits: en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB (aunque el autor no publica cuantizaciones oficiales).
- GPU recomendadas: cabe con holgura en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; también en A100, H100 y L4 para despliegue.
- Cabe en GPU consumer: sí, en cualquier GPU con 6 GB o más de VRAM en bf16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible) y, previsiblemente, llama.cpp/Ollama si se generan conversiones GGUF, aunque no se publican oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Post-training | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smt-safept-safemid | 1.7B | No disponible | No | Apache 2.0 | Hugging Face (wcs2024) |
| locuslab/safelm-1.7b (modelo base) | 1.7B | No disponible | No | No disponible en la informacion | Hugging Face (locuslab) |
| SmolLM2-1.7B (arquitectura de referencia) | 1.7B | No disponible en la informacion | Sí (instruct) | Apache 2.0 | Hugging Face (HuggingFaceTB) |

La comparación directa más relevante es con locuslab/safelm-1.7b, su modelo de partida, y con la familia SmolLM2 de la que hereda la arquitectura. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin post-training ni instruction tuning: no es un asistente y no debe desplegarse como tal.
- Promptado como completador de texto, continuará texto dañino; la model card advierte explícitamente que no es apto para despliegue.
- Debe evaluarse en estilo completion, no con plantilla de chat.
- No hay datos publicados sobre sesgos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinación no cuantificado; al ser un modelo base de 1.7B, la fiabilidad factual es limitada.
- Licencia Apache 2.0: permite uso comercial, pero el propósito declarado es exclusivamente de investigación.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se publican cuantizaciones oficiales ni resultados de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-safept-safemid
- Repositorio de código y recetas: https://github.com/wangc168/smt-midtrain-package
- Modelo base: https://huggingface.co/locuslab/safelm-1.7b
