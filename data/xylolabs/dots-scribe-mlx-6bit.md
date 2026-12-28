# Xylolabs/dots.scribe-MLX-6bit

## Resumen

dots.scribe es un modelo de reconocimiento automatico del habla (ASR) y diarizacion de hablantes desarrollado por dots Studio (dots-studio), disenado especificamente para resolver el problema de la "fiesta cocktail": transcribir audio con multiples hablantes que se solapan en el tiempo. Su arquitectura combina un codificador de audio de 32 capas con un modelo de lenguaje de tipo Mixture of Experts (MoE, qwen3_omni_moe) que procesa la salida del codificador, permitiendo no solo transcribir sino tambien etiquetar quien habla en cada segmento.

La ficha que nos ocupa, `Xylolabs/dots.scribe-MLX-6bit`, es una cuantizacion de 6 bits en formato MLX (grupo de 64) del checkpoint BF16 `dots-studio/dots.scribe` (revision `bb1f044bdc`), publicada por Xylolabs para ejecucion en Apple Silicon. El autor reporta 27,185 GB de pesos, un KL medio de 0,008701 frente al BF16 y un acuerdo top-1 del 95,75 %, con el codificador de audio y el codificador de vision mantenidos en BF16.

Es relevante ahora porque el modelo base declara un 5,4 % de DER (Diarization Error Rate) y un 91,9 % de recall sostenido en solapamientos sobre el benchmark ciego CHiME-8 NOTSOFAR-1, cifras que lo sitúan como alternativa para transcripcion de reuniones y audio con multiples hablantes, y porque esta variante permite desplegarlo localmente en equipos con Silicon de Apple sin depender de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador de audio de 32 capas + modelo de lenguaje MoE (`qwen3_omni_moe`), segun los tags del repositorio; incluye tambien codificador de vision |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afines con `group_size=64` en formato MLX; routers en 8 bits; codificadores de audio y vision, normalizaciones y tensores 1D en BF16 |
| Idiomas soportados | No disponibles en la ficha (la model card del modelo base esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

Datos adicionales: tamano del repositorio 27,2 GB; pipeline `automatic-speech-recognition`; descargas registradas 99; creado el 2026-12-22 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo base `dots.scribe` emplea una arquitectura multimodal de tipo omni: un codificador de audio de 32 capas que extrae representaciones de la senal, un codificador de vision y un modelo de lenguaje de tipo Mixture of Experts (`qwen3_omni_moe`) que genera la transcripcion y las etiquetas de hablante. La model card del modelo base hace referencia a un mecanismo propio denominado TM2S ("How TM2S Works"), pero no detalla su formulacion en la informacion disponible, por lo que no se describe aqui. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La variante `MLX-6bit` es una cuantizacion post-entrenamiento realizada por Xylolabs: las proyecciones del modelo de lenguaje, los expertos MoE, los embeddings y la `lm_head` se cuantizan a 6 bits, las puertas del router se mantienen a 8 bits, y el codificador de audio, el codificador de vision, las normalizaciones y los tensores unidimensionales permanecen en BF16. Segun la card, la evaluacion de fidelidad se midio en una NVIDIA H200 con PyTorch frente al modelo BF16 sobre WikiText-2, chat y texto reservado, con TF32 desactivado.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio en bruto.
- Diarizacion de hablantes: atribucion de cada segmento de transcripcion a un hablante.
- Deteccion de habla solapada de alta recall (el modelo base declara un 91,9 % de recall sostenido en solapamientos).
- Generacion de transcripciones en multiples formatos de salida: JSON, RTTM, SRT y VTT (segun los distintivos de la model card del modelo base).
- Procesamiento de entrada de audio y de entrada visual (codificador de vision presente en el repositorio).
- Cuantizacion en MLX de 6 bits optimizada para Apple Silicon.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento explicito ni otros idiomas distintos del ingles.

## Casos de uso

- Transcripcion y actas de reuniones con varios participantes: el modelo produce texto con etiquetas de hablante en un solo pase, lo que evita encadenar un ASR generico con un diarizador externo y reduce errores de asociacion en turnos solapados.
- Subtitulado de videos y podcasts: la salida en SRT o VTT y las marcas de hablante permiten generar subtitulos listos para publicacion; la cuantizacion de 6 bits facilita procesar lotes en un Mac con Apple Silicon.
- Analisis de llamadas de atencion al cliente: la diarizacion permite separar al agente del cliente y calcular tiempos de habla, interrupciones y solapamientos a partir de la salida RTTM.
- Investigacion en diarizacion y ASR sobre conjuntos como CHiME-8 NOTSOFAR-1: el checkpoint cuantizado sirve para reproducir experimentos en local antes de escalar a GPU, dado que el autor publica KL y acuerdo top-1 frente al BF16.
- Sistemas de transcripcion de sala (conferencias, juzgados, sesiones clinicas) donde varias personas hablan a la vez: el sesgo del modelo base hacia la deteccion de solapamientos es el principal motivo para elegirlo.
- Prototipado en portatiles Apple: el formato MLX y el comando de ejemplo con `mlx-vlm` permiten validar un flujo de transcripcion y diarizacion sin infraestructura GPU.
- Archivado de audio historico con separacion de voces: generar transcripcion JSON y RTTM para busqueda posterior sobre el contenido y sobre quien hablo en cada momento.

## Benchmarks y rendimiento

Datos declarados para el modelo base `dots.scribe` sobre CHiME-8 NOTSOFAR-1 (conjunto ciego):

| Metrica | Valor |
|---|---|
| DER (Diarization Error Rate) | 5,4 % |
| Recall sostenido en solapamientos | 91,9 % |

Fidelidad de la cuantizacion MLX frente al BF16, medida en una NVIDIA H200 con PyTorch (8 bits en FP16, resto en BF16, TF32 desactivado):

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 34,815 GB | 0,005419 | 0,003567 | 0,003540 | 0,004175 | 96,95 % |
| MLX 6-bit | 27,185 GB | 0,011045 | 0,007710 | 0,007347 | 0,008701 | 95,75 % |

No se han publicado resultados de benchmarks de ASR (WER) ni de DER para la variante cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria estimado: el repositorio ocupa 27,2 GB; en MLX la ejecucion requiere memoria unificada del orden del tamano de los pesos mas el overhead de activaciones, por lo que se recomienda un equipo con al menos 32 GB de memoria unificada, y 64 GB para margen comodo.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (familias M-series Pro, Max y Ultra); no es una build de CUDA. La card indica que la medicion de precision se hizo en una NVIDIA H200, pero la ejecucion de este checkpoint es con MLX.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada. No esta pensado para GPU de consumo NVIDIA con esa cantidad de VRAM.
- Opciones de despliegue: `mlx-vlm` (libreria indicada por la card); el modelo base menciona soporte de vLLM v0.32.0 y Python 3.10-3.14, pero esa ruta aplica al formato original, no necesariamente a esta cuantizacion MLX. Existe tambien una variante para Tenstorrent Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|---|
| Xylolabs/dots.scribe-MLX-6bit | MLX 6-bit | 27,185 GB | No disponible | Apache 2.0 | Hugging Face | KL medio 0,008701, top-1 95,75 % frente a BF16 |
| Xylolabs/dots.scribe-MLX-8bit | MLX 8-bit | 34,815 GB | No disponible | Apache 2.0 | Hugging Face | Mas fiel (KL 0,004175, top-1 96,95 %), exige mas memoria |
| dots-studio/dots.scribe (BF16) | BF16 | No disponible | No disponible | Apache 2.0 | Hugging Face | Referencia de precision; 5,4 % DER y 91,9 % de recall en solapamientos sobre NOTSOFAR-1 |
| dots-studio/dots.scribe-fp8 | FP8 | No disponible | No disponible | Apache 2.0 | Hugging Face | Checkpoint FP8 del mismo modelo base |
| Xylolabs/dots.scribe-Tenstorrent-Tensix | Tenstorrent | No disponible | No disponible | Apache 2.0 | Hugging Face | Formato para aceleradores Tensix |

No se dispone en la informacion proporcionada de datos de modelos de terceros (por ejemplo, sistemas ASCP o de diarizacion de Whiper/NeMo) para una comparacion cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de lenguaje que genera la transcripcion, puede insertar texto no presente en el audio; no hay evaluacion publicada de WER para esta variante cuantizada.
- Cuantizacion: la variante de 6 bits introduce una degradacion medible frente al BF16 (KL medio 0,008701 y acuerdo top-1 del 95,75 %); para entornos donde la fidelidad sea critica, la variante de 8 bits es mas adecuada.
- Idiomas: la ficha no declara idiomas soportados y la documentacion del modelo base esta en ingles; el comportamiento multilingue no esta verificado.
- Hardware: el formato MLX esta restringido a Apple Silicon; no se ejecuta directamente en GPU NVIDIA con las herramientas habituales de PyTorch/CUDA.
- Licencia: Apache 2.0 permite uso comercial, pero al tratarse de una obra modificada conviene conservar los ficheros LICENSE y NOTICE del repositorio.
- Alcance del recuento de parametros sin verificar: no se deben inferir parametros totales ni requisitos de VRAM a partir de los metadatos del repositorio.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Pestana de estado: el repositorio es reciente (creado el 2026-12-22) y con menos de 100 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Revision upstream `bb1f044bdc`: https://huggingface.co/dots-studio/dots.scribe/tree/bb1f044bdc562e2738e748abdb571dc9ceb57008
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Variante FP8 del modelo base: https://huggingface.co/dots-studio/dots.scribe-fp8
- Coleccion dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio `mlx-vlm`: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio `dots.scribe`: https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/dots.scribe-mlx-6bit/
- Web de dots Studio: https://studio.dots.ai/
- Detalles de benchmarks: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit/blob/main/accuracy-by-size.csv
- Manifiesto: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit/blob/main/LICENSE
- Informe tecnico del modelo base: anunciado como "coming soon", sin enlace disponible
