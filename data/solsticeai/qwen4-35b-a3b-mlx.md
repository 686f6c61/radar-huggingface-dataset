# SolsticeAI/Qwen4-35B-A3B-MLX

## Resumen

Qwen4-35B-A3B-MLX es una colección de cuantizaciones en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y adaptado para Apple Silicon por SolsticeAI. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje, pensado para tareas de image-text-to-text, y esta ficha recoge exclusivamente las versiones cuantizadas publicadas por SolsticeAI.

El repositorio ofrece seis carpetas independientes con cuantizaciones afines de 3, 4, 5, 6 y 8 bits (group size 64) más tres variantes de precisión mixta oQe con la cabeza MTP preservada. Cada carpeta es un checkpoint autocontenido que incluye pesos, configuración, tokenizador, plantilla de chat y ficheros de procesador, lo que simplifica el despliegue en entornos MLX.

Su relevancia es doble: por un lado, permite ejecutar un modelo MoE multimodal de 35B parámetros totales en hardware Apple Silicon con huellas de peso que van de 25,2 GB (3 bits) a 62 GB (oQ8e); por otro, el autor documenta el proceso de construcción de las variantes oQe en Linux con CUDA, incluyendo un port del kernel de refinado a `mx.fast.cuda_kernel`, lo que resulta útil para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | affine 3/4/5/6/8-bit gs64; oQ3.5e, oQ5e, oQ6e, oQ8e (precisión mixta con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), múltiples shards por carpeta |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token, e incorpora una torre de visión para el procesamiento de imágenes dentro de un pipeline image-text-to-text. La model card de la cuantización menciona explícitamente la presencia de una tabla n-gram/engram cuantizada junto con los pesos del modelo de lenguaje, así como enrutadores y compuertas de expertos compartidos que `mlx-vlm` mantiene por defecto en 8 bits. La torre de visión permanece en BF16 en todas las carpetas.

Las cuantizaciones planas (3bit a 8bit) conservan los 3263 tensores del layout BF16 original, excluyendo los tensores MTP, y no incluyen drafter de decodificación especulativa. Las variantes oQe, en cambio, preservan la cabeza MTP (`preserve_mtp`) y emplean el esquema oQ de oMLX con redondeo ponderado por imatrix, refit de escalas por mínimos cuadrados ponderados y refinado de códigos por Hessiano; los bits se asignan según sensibilidad medida por capa y la tabla n-gram se cuantiza con su propia política (mínimo 4 bits). Estas variantes se construyeron en Linux con CUDA, portando el kernel de refinado de Metal a `mx.fast.cuda_kernel` y validándolo byte a byte contra una implementación de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal image-text-to-text mediante torre de visión en BF16.
- Generación de código, verificada en las pruebas de humo de las variantes oQe con fragmentos de Fibonacci correctos.
- Capacidad de respuesta a preguntas factuales sencillas (por ejemplo, capitales), comprobada en los smoke tests.
- Soporte de decodificación especulativa únicamente en las carpetas oQe, que conservan la cabeza MTP.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Inferencia local en Apple Silicon: las carpetas de 3 y 4 bits (25,2 GB y 32,1 GB) permiten ejecutar un MoE multimodal en equipos con memoria unificada de 32-64 GB usando `mlx-vlm`.
- Análisis de imágenes con descripción textual: la torre de visión en BF16 y el pipeline image-text-to-text permiten tareas de captioning o VQA en inglés y chino sin salir del ecosistema MLX.
- Prototipado de asistentes conversacionales: la plantilla de chat incluida en cada carpeta facilita integrar el modelo en aplicaciones de diálogo multi-turno mediante `mlx_vlm.generate`.
- Evaluación de cuantizaciones: las seis carpetas permiten comparar calidad frente a tamaño de pesos (de 25,2 GB a 62 GB) para decidir el compromiso adecuado en un despliegue concreto.
- Investigación en decodificación especulativa: las variantes oQe con cabeza MTP preservada sirven para experimentar con speculative decoding en MLX, aunque el soporte MTP está en pausa según el autor.
- Reproducibilidad de pipelines de cuantización: los scripts y logs en `reproduce/oq-linux-cuda/` permiten replicar la construcción de cuantizaciones oQe en Linux con CUDA.
- Despliegue en herramientas tipo oMLX: las carpetas oQe requieren Trust Remote Code y un runtime con soporte Qwen4, como oMLX, para cargar el tokenizador incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las carpetas planas 3bit-8bit no tienen resultados de calidad de generación ni KLD, y que las variantes oQe tienen el KLD frente a BF16 pendiente. Los únicos datos de validación son pruebas de humo cualitativas (respuestas correctas a capitales y fragmentos de Fibonacci correctos).

## Requisitos de hardware

- VRAM/memoria unificada estimada según tamaño de pesos: 25,2 GB (3bit), 32,1 GB (4bit), 39,1 GB (5bit), 46,0 GB (6bit), 59,9 GB (8bit), 31,83 GB (oQ3.5e), 41,86 GB (oQ5e), 48,72 GB (oQ6e) y 62,05 GB (oQ8e).
- Hardware objetivo: Apple Silicon con MLX; el autor no documenta GPU NVIDIA para inferencia, solo para la construcción de las variantes oQe.
- Encaje en GPU de consumo: no confirmado; el formato MLX está orientado a memoria unificada de Apple, no a VRAM discreta.
- Despliegue: `mlx-vlm` con soporte `qwen4_moe` (obligatorio; `mlx-lm` no soporta esta arquitectura). Las variantes oQe requieren un runtime con soporte Qwen4 y Trust Remote Code, como oMLX. LM Studio y oMLX no localizan pesos en subcarpetas del repo; hay que descargar la carpeta concreta y abrirla como directorio local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX (esta ficha) | 35B totales / 3B activos | no disponible | apache-2.0 | MLX safetensors, 3-8 bit y oQe | Cuantizaciones para Apple Silicon con visión |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors BF16 | Modelo original del equipo Qwen |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Mismo modelo en formato GGUF, citado en el banner del repo |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- No hay resultados de KLD ni de calidad de generación para las carpetas planas 3bit-8bit; el autor lo indica explícitamente.
- Las carpetas planas no incluyen drafter MTP, por lo que no habilitan decodificación especulativa; el soporte MTP en MLX está en pausa según el autor.
- Las variantes oQe requieren Trust Remote Code y un runtime específico (oMLX), lo que añade superficie de riesgo y dependencias.
- `mlx-lm` no soporta la arquitectura `qwen4_moe`; usar la herramienta equivocada impide la carga.
- Herramientas que cargan desde la raíz del repo (LM Studio, oMLX) no encuentran los pesos en subcarpetas; es necesario descargar la carpeta concreta.
- Riesgo de alucinación no cuantificado; los smoke tests muestran respuestas correctas pero no evalúan robustez.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio ocupa 387,3 GB en total; descargar solo la carpeta necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF del mismo autor: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Repositorio oMLX (oQ): https://github.com/jundot/omlx
- Scripts de reproducción oQe en Linux/CUDA: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX/tree/main/reproduce/oq-linux-cuda
- Banner del proyecto: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF/resolve/main/banner-16x9.jpg
