# zdh2026/TALA-1.2B-100B

## Resumen

TALA 1.2B es un modelo de lenguaje de tipo base (pretrained, sin ajuste por instrucciones ni alineamiento) desarrollado por el usuario zdh2026 dentro de un proyecto de investigacion sobre arquitecturas transformer con recursividad. Su aportacion principal es un mecanismo de latentes compartidos derivados del token: una parte del estado oculto se comparte entre capas y recursiones (latente Base, de 1024 dimensiones) y otra es especifica de cada ejecucion de capa (latente Stage, de 256 dimensiones), y lectores especificos por capa combinan ambas al construir claves y valores. El objetivo declarado es reducir el cuello de botella de la cache KV en transformers con bucles.

El modelo tiene 1.252.518.784 parametros unicos, 26 capas fisicas y cuatro recursiones, con tokenizador GPT-2 de 4.096 tokens de contexto de entrenamiento. Se publica como el checkpoint base final de una ejecucion de 100.000 millones de tokens sobre un corpus derivado de FineWeb-Edu, en formato safetensors FP32 y con un cargador nativo propio (no es compatible con transformers de Hugging Face de forma directa).

Es relevante ahora como pieza de investigacion reproducible: incluye paper, repositorio de codigo, receta de entrenamiento y utilidades de inferencia incremental. No obstante, al ser un modelo base en ingles, sin datos publicados de benchmarks y con un ecosistema de herramientas muy limitado, su uso en produccion es hoy muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recursivo (looped) con latentes compartidos derivados del token (Base y Stage) |
| Parametros totales | 1.252.518.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible (el bundle publicado es FP32 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), con cargador nativo TALA y manifiesto de verificacion |

## Arquitectura y entrenamiento

TALA es un transformer con recursividad: 26 capas fisicas se ejecutan cuatro veces, de modo que el modelo realiza 104 ejecuciones de capa con solo 1.250 millones de parametros unicos. La innovacion central es la separacion del estado en dos latentes. El latente Base (1024 dimensiones) se deriva del token y se comparte entre capas y recursiones; el latente Stage (256 dimensiones) transporta informacion del estado oculto de la ejecucion actual de la capa. Lectores especificos por capa combinan ambas contribuciones al formar las claves y los valores de la atencion, lo que segun el autor alivia el crecimiento de la cache KV tipico de los transformers con bucles.

El entrenamiento se realizo sobre 100.000 millones de tokens de un corpus basado en FineWeb-Edu (ODC-By 1.0, sujeto a los terminos de Common Crawl), con tokenizador GPT-2 (codificacion `gpt2` de tiktoken, ID 50256 como fin de texto) y contexto de 4.096 tokens. La model card no detalla la composicion exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base, no se declara alineamiento por preferencias. La receta de entrenamiento concreta esta publicada en el repositorio (configuracion `tala_l26_100b.json`).

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo continuacion de prompt (modelo base, sin formato de instrucciones).
- Razonamiento y conocimiento general derivados del preentrenamiento sobre FineWeb-Edu, sin garantias de calidad por falta de evaluacion publicada.
- Inferencia incremental documentada en el repositorio, con backend "absorbed".
- Carga verificada de pesos: el cargador comprueba tamanos y sumas de verificacion del manifiesto y valida estrictamente claves y formas del state dict.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso estructurado.
- Multilingue: no; solo ingles.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion sobre eficiencia de cache KV: el modelo permite reproducir los experimentos del paper sobre latentes compartidos y medir el ahorro de memoria en atencion frente a un transformer recursivo convencional.
- Experimentos de arquitecturas recursivas: sirve como base para estudiar el equilibrio entre profundidad efectiva (104 ejecuciones) y numero de parametros unicos (1.250 millones) en tareas de modelado de lenguaje.
- Generacion de texto en ingles para evaluacion academica: continuacion de prompts y calculo de perplejidad sobre corpus de dominio publico, con la ventaja de que el checkpoint es el final de una ejecucion de 100.000 millones de tokens.
- Ajuste fino supervisado como punto de partida: al ser un modelo base de 1.250 millones de parametros en FP32 (unos 5 GB), cabe en una GPU de 24 GB para fine-tuning con precision reducida o tecnicas de ahorro de memoria, y puede adaptarse a tareas concretas en ingles.
- Reproducibilidad de resultados: la publicacion de receta, manifiesto con checksums y utilidades de inferencia permite replicar exactamente el entorno de evaluacion del paper.
- Docencia sobre arquitecturas transformer: el codigo y la documentacion de E/S del modelo sirven para explicar recursividad, latentes compartidos y gestion de cache KV con un caso real y de tamano manejable.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes, dado que es un modelo base sin alineamiento, solo en ingles y sin herramientas de integracion estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 5 GB solo para pesos, mas el estado de activaciones y cache; en la practica, unos 6-8 GB en una GPU de 8 GB puede ser insuficiente segun el backend, por lo que se recomienda partir de 12-16 GB.
- GPU recomendadas: no hay datos oficiales; por tamano, una RTX 4090 (24 GB) o una A100/H100 ofrecen margen amplio. Una RTX 3060 de 12 GB o una RTX 4070 de 12 GB deberian ser suficientes para inferencia en FP32.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM en FP32; con 8 GB requeriria conversion a precision reducida, no documentada por el autor.
- Opciones de despliegue: cargador nativo TALA (`tala-complete`, backend "absorbed") instalado desde el repositorio de GitHub. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato no es directamente compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TALA 1.2B | 1.252.518.784 unicos, 26 capas x 4 recursiones | 4.096 | Apache 2.0 | Modelo base de investigacion, solo ingles, cargador propio |
| TinyLlama 1.1B | 1.100 millones | 2.048 | Apache 2.0 | Base y chat, ecosistema amplio (transformers, GGUF, Ollama) |
| Qwen2.5 1.5B | 1.540 millones | 32.768 | Apache 2.0 | Multilingue, versiones base e instruct, soporte amplio de herramientas |
| SmolLM2 1.7B | 1.700 millones | 8.192 | Apache 2.0 | Base e instruct, integrado en transformers y llama.cpp |

La comparacion de rendimiento con estos modelos no es posible por la ausencia de benchmarks publicados de TALA. Frente a ellos, TALA destaca por su propuesta arquitectonica y su receta reproducible, pero queda muy por detras en contexto, idiomas, alineamiento y compatibilidad de ecosistema.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni alineamiento: no sigue instrucciones de forma fiable y puede generar contenido inapropiado.
- Riesgo de alucinacion alto en tareas factuales, agravado por la ausencia de evaluacion publicada.
- Solo ingles; no hay soporte multilingue declarado.
- Contexto limitado a 4.096 tokens, muy por debajo de los modelos comparables actuales.
- Tokenizador GPT-2 (vocabulario de aproximadamente 50.000 tokens), menos eficiente que tokenizadores modernos.
- No es compatible de forma directa con transformers, vLLM, llama.cpp ni Ollama; requiere el cargador nativo del repositorio, lo que complica su integracion en produccion.
- El repositorio pesa 5 GB en FP32; no se ofrecen versiones cuantizadas, lo que limita el despliegue en hardware modesto.
- La licencia Apache 2.0 permite uso comercial, pero el corpus FineWeb-Edu esta sujeto a los terminos de Common Crawl y a la licencia ODC-By 1.0, que exigen atribucion.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay validacion de la comunidad ni informes independientes de calidad.
- El identificador arXiv 2611.39694 y las fechas de creacion (diciembre de 2026) deben verificarse antes de citar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zdh2026/TALA-1.2B-100B
- Revision de los pesos: https://huggingface.co/zdh2026/TALA-1.2B-100B/tree/741592cb8b69c2eaf8a0b3fb8dd71d3625a2cf17
- Paper: https://arxiv.org/abs/2611.39694
- Codigo: https://github.com/ddshif/TALA
- Proyecto: https://ddshif.github.io/TALA/
- Coleccion de modelos: https://huggingface.co/collections/zdh2026/tala-research-models
- Guia de entrada/salida del modelo: https://github.com/ddshif/TALA/blob/fcaad1ab85bebf65813068cb9c8ab4762e124794/docs/model_io.md
- Inferencia incremental: https://github.com/ddshif/TALA/blob/fcaad1ab85bebf65813068cb9c8ab4762e124794/docs/inference.md
- Receta de entrenamiento: https://github.com/ddshif/TALA/blob/fcaad1ab85bebf65813068cb9c8ab4762e124794/configs/paper/fixed_depth/resolved/tala_l26_100b.json
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
