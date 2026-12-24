# SrivatsaOO5/merlin-fermo

## Resumen

Merlin (publicado como `SrivatsaOO5/merlin-fermo`) es un modelo de lenguaje experimental de autor individual (`SrivatsaOO5`) construido como un transformer causal con mezcla de expertos dispersa (MoE) de enrutamiento top-1: un router transformer causal lee el contexto y envía cada token a exactamente uno de 90 expertos feed-forward idénticos. El modelo resuelve el problema de entrenar e inferir un LM a escala de juguete con activaciones por token muy bajas, manteniendo solo el router y un experto activos por paso.

Con 10.526.336 parámetros totales, ventana de contexto de 512 tokens y un único idioma (inglés), Merlin se posiciona como una pieza de investigación reproducible sobre enrutamiento disperso en transformers pequeños, no como un modelo de producción. Su interés radica en la transparencia del entrenamiento (dataset público `HuggingFaceFW/fineweb`, 363.642.215 tokens en una sola pasada) y en un detalle de implementación poco habitual: los expertos que no reciben tokens en un paso no se actualizan, incluidos weight decay y momentum.

La licencia Apache 2.0 y los pesos en safetensors permiten reutilizarlo, pero el modelo no está ajustado a instrucciones ni a seguridad, y requiere código propio (`modelling.py`) porque no carga con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa, enrutamiento top-1 |
| Parametros totales | 10.526.336 |
| Parametros activos | Router (5 capas, 1.016.448 params) + 1 experto de los 90 (99.840 params por experto) + embedding (524.288 params) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente fp16 o fp32; la model card no especifica) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio PyTorch) |

Desglose de parámetros según la model card:

| Componente | Detalle | Parámetros |
|---|---|---|
| Router | 5 capas causales, anchura 128, 4 cabezas, RoPE | 1.016.448 |
| Expertos | 90 x (128 → 390 → 128) | 8.985.600 |
| Embedding | 4.096 tokens, atado a la salida | 524.288 |
| Total | | 10.526.336 |

## Arquitectura y entrenamiento

Merlin es un transformer causal con atención estándar y RoPE en el router (5 capas, dimensión 128, 4 cabezas), seguido de una capa MoE con 90 expertos FFN de dos capas (128 → 390 → 128). El enrutador está integrado en el propio transformer causal: la representación contextual se usa para seleccionar un único experto por token (top-1 sin dispersión softmax sobre varios expertos). El vocabulario tiene 4.096 tokens y el embedding está atado a la matriz de salida.

El entrenamiento se realizó sobre los primeros 1.000 MB del stream de texto de `HuggingFaceFW/fineweb` (`sample-10BT`), tokenizados con el tokenizador de `narla7/nemo-27m`, totalizando 363.642.215 tokens en 11.098 pasos y una única pasada por los datos. Optimizador AdamW con warmup y decaimiento coseno, learning rate máximo 0,002, batch de 64 y precisión fp16. Como innovación técnica destacable, los expertos que no reciben ningún token en un paso no se actualizan en absoluto (ni gradiente, ni weight decay, ni momentum), lo que evita interferencias entre expertos ociosos.

Resultados de validación publicados (3.774.839 tokens retenidos):

| Métrica | Valor |
|---|---|
| Validation loss (cross-entropy) | 3,0046 |
| Validation perplexity | 20,18 |
| Training loss (última ventana de logging) | 2,9922 |
| Expertos usados en validación | 90 / 90 |

## Capacidades

- Generación de texto autoregresiva en inglés, con ventana máxima de 512 tokens.
- Razonamiento y coherencia limitados: los ejemplos de la model card muestran continuaciones gramaticalmente parciales y factualmente incorrectas.
- Capacidad de enrutamiento disperso top-1: todos los 90 expertos se activan en validación, lo que indica que no hay colapso de enrutamiento.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento multipaso, ni de etiquetas think.
- No soporta visión ni audio.
- Capacidades multilingües: únicamente inglés; no se ha entrenado ni evaluado en otros idiomas.
- No está ajustado a instrucciones (sin SFT, RLHF ni DPO): no sigue chat templates.

## Casos de uso

- Investigación sobre arquitecturas MoE dispersas: Merlin sirve como banco de pruebas pequeño y reproducible para experimentar con enrutamiento top-1, número de expertos y políticas de actualización selectiva de expertos, con un coste de entrenamiento trivial (363 millones de tokens en un solo epoch).
- Estudio de la política de actualización de expertos ociosos: el diseño que omite weight decay y momentum en expertos sin tokens permite compararlo experimentalmente con implementaciones MoE convencionales y medir el impacto en perplexity y cobertura de enrutamiento.
- Fine-tuning didáctico y educativo: con 10,5 millones de parámetros y código propio (`modelling.py`, `train.py`), es adecuado para enseñar el ciclo completo de preentrenamiento, tokenización, evaluación de loss y despliegue sin depender de `transformers`.
- Evaluación de tokenizadores: el baseline de pérdida y perplejidad (3,0046 / 20,18) con el tokenizador de `narla7/nemo-27m` sirve como referencia para comparar tokenizadores alternativos de tamaño similar sobre el mismo stream de fineweb.
- Generación de texto exploratoria en local sobre CPU: el tamaño reducido permite ejecutar `python modelling.py` en equipos sin GPU y medir latencias de un modelo MoE top-1 frente a un denso equivalente.
- Pruebas de cuantización y compresión en modelos pequeños: el bajo número de parámetros activos por token facilita validar pipelines de cuantización (por ejemplo, a 8 o 4 bits) con pérdidas medibles rápidamente; no hay resultados publicados, pero el modelo es lo bastante pequeño como para hacer barrido exhaustivo.
- Análisis de enrutamiento y carga de expertos: la instrumentación del router permite estudiar la distribución de tokens entre los 90 expertos y detectar desequilibrios a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta métricas de entrenamiento y validación:

| Métrica | Merlin | Notas |
|---|---|---|
| Validation loss (CE) | 3,0046 | 3.774.839 tokens retenidos |
| Validation perplexity | 20,18 | Depende del tokenizador |
| Training loss | 2,9922 | Última ventana de logging |
| Tokens de entrenamiento | 363.642.215 | 1 epoch sobre 1.000 MB de fineweb |
| Pasos | 11.098 | Batch 64, fp16 |

La propia model card advierte que las pérdidas solo son comparables con modelos que usen el mismo tokenizador y datos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 10,5 millones de parámetros en fp32 el modelo ocupa unos 42 MB, y en fp16 unos 21 MB; el coste real vendrá de la caché KV para contexto de 512 tokens con 4 cabezas y 5 capas, del orden de unos pocos MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no necesita A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060 e incluso en GPUs de portátil.
- Cabe en consumer GPU sin problemas, y también en CPU: `modelling.py` usa la GPU si está disponible y la CPU en caso contrario.
- Opciones de despliegue: el modelo no carga con `transformers`, por lo que no es directamente desplegable en vLLM, TGI ni Ollama sin portar el código a esas librerías. La vía documentada es el script `modelling.py` con PyTorch y safetensors; se requiere `tokenizers<1`.
- Latencia y throughput estimados: no disponibles; no se publican mediciones. Por tamaño (≈10 M parámetros, 1 experto activo por token) se espera una latencia de milisegundos por token en CPU y aún menor en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Ajuste a instrucciones | Disponibilidad |
|---|---|---|---|---|---|---|
| Merlin (`SrivatsaOO5/merlin-fermo`) | 10.526.336 | 512 | Transformer causal + MoE top-1 (90 expertos) | Apache 2.0 | No | Hugging Face, código propio |
| Modelo base del tokenizador citado (`narla7/nemo-27m`) | ≈27 M (según el nombre) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| MoE de referencia de juguete tipo Switch Transformer reducido | No disponible | No disponible | Transformer + MoE top-1 | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada, por lo que no se ofrecen cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Modelo de investigación sin ajuste a instrucciones ni a seguridad: puede producir texto incorrecto, incoherente u ofensivo, como muestran los propios ejemplos de la model card (por ejemplo, respuesta incongruente ante "In the early morning, the city").
- Riesgo alto de alucinación: entrenado con un único epoch sobre 363 millones de tokens de web, sin datasets de hechos, matemáticas o código; no debe usarse para tareas factuales.
- Ventana de contexto de 512 tokens: insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo inglés; el tokenizador proviene de `narla7/nemo-27m` y el vocabulario es de 4.096 tokens, lo que limita la cobertura de vocabulario y la calidad de la tokenización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset `HuggingFaceFW/fineweb` (`sample-10BT`) para usos derivados de los datos de entrenamiento.
- Incompatibilidad con `transformers`: requiere clonar el repositorio y ejecutar `modelling.py`; no se puede integrar directamente en vLLM, TGI, Ollama, llama.cpp ni en pipelines de inferencia estándar sin trabajo de portabilidad.
- No hay publicación de mediciones de latencia, memoria ni benchmarks de tareas, lo que impide evaluar su comportamiento en producción.
- El aviso de la model card indica que las pérdidas solo son comparables con modelos del mismo tokenizador y datos.

## Enlaces

- Hugging Face: https://huggingface.co/SrivatsaOO5/merlin-fermo
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Fuente del tokenizador: https://huggingface.co/narla7/nemo-27m
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
