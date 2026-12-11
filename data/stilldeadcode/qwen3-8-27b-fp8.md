# StillDeadcode/qwen3.8-27b-fp8

## Resumen

StillDeadcode/qwen3.8-27b-fp8 es un contenedor de inferencia en formato `.rad` para el motor radiance, orientado a GPUs AMD de arquitectura RDNA4 con ROCm. Empaqueta el checkpoint Qwen/Qwen3.8-27B-FP8 (un modelo multimodal de 27.000 millones de parametros en FP8) junto con su torre de vision y el drafter de decodificacion especulativa z-lab/Qwen3.8-27B-DFlash2, todo en un unico fichero de 28,67 GiB.

El modelo resuelve un problema practico: desplegar un LLM multimodal grande con decodificacion especulativa en hardware AMD consumer y profesional (RDNA4) sin necesidad de convertir pesos ni montar varias piezas por separado. El motor radiance carga el contenedor, aplica las recetas de cuantizacion ya horneadas y sirve una API compatible con OpenAI con soporte de imagenes y video.

Es relevante ahora porque el ecosistema de inferencia para RDNA4 es mucho mas joven que el de CUDA, y este tipo de contenedores "todo en uno" reduce la friccion de adopcion. El autor reporta 141 tok/s en un solo stream y 314 tok/s agregados con cuatro streams sobre 2x Radeon AI PRO R9700, con contexto entrenado de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM Qwen3.8 + torre de vision de 27 bloques), con drafter de difusion por bloques DFlash2 para decodificacion especulativa |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B); parametros del drafter no disponibles |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens entrenados; 200.000 probados |
| Tipos de cuantizacion | Pesos FP8 E4M3 con escala por bloque 128x128; lm_head en FP8 por bloques; drafter con lineales OCP-MXFP4 y cabeza de vocabulario en 2 bits con rescoring de los 32 candidatos superiores; torre de vision en bf16; KV cache en FP8 |
| Idiomas soportados | no disponible (la model card menciona una prueba en aleman, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (motor radiance); el modelo base subyacente es FP8 en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B en su variante FP8, un transformer multimodal con una torre de vision de 27 bloques en bf16 que procesa imagenes y video dentro de peticiones de chat. Los pesos se publican en E4M3 con una escala por cada bloque de 128x128, y la receta del contenedor convierte ademas el `lm_head` a FP8 por bloques.

Sobre ese checkpoint se injerta el drafter DFlash2 de z-lab, un especulador de difusion por bloques cuyas lineales se cuantizan a OCP-MXFP4 (grupo 32, escala e8m0) y cuya cabeza de vocabulario se comprime a codigos de 2 bits; el motor re-puntua los 32 candidatos superiores contra la cabeza FP8 del modelo principal antes de aceptar tokens. La profundidad del drafter se elige automaticamente y puede fijarse con `--num-speculative-tokens N` o desactivarse con `0`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, incluyendo prompts con modo de razonamiento (etiquetas think) segun las pruebas del autor.
- Generacion de codigo en varios lenguajes (se reportan pruebas en Rust y code).
- Entrada multimodal de imagenes en formatos PNG, JPEG, WebP, GIF, BMP, TIFF y AVIF.
- Entrada de video en MP4, WebM, MKV, MPEG-TS y AVI con codecs H.264, HEVC, VP8, VP9 y AV1.
- Tool calling y salida estructurada a traves de la API compatible con OpenAI del servidor radiance.
- Decodificacion especulativa integrada con el drafter DFlash2 para acelerar la generacion.
- Capacidad multilingue: la model card menciona una prueba en aleman, pero no se declara cobertura de idiomas.
- Servido mediante endpoints `/v1/chat/completions` y `/v1/completions`.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o fotos adjuntas gracias a sus 262.144 tokens de contexto entrenado y a la entrada de imagenes en multiples formatos.
- Analisis de documentos escaneados: extraer datos de facturas, formularios o tickets en imagen y devolver JSON estructurado mediante la salida estructurada del servidor.
- Generacion de codigo en produccion: integrar el endpoint compatible con OpenAI en pipelines de CI/CD para revision automatica de parches, con tool calling para consultar repositorios o ejecutar linters.
- Transcripcion y resumen de video: procesar clips MP4 o WebM directamente en la peticion de chat para generar descripciones, resumenes o subtitulos.
- Asistentes agenticos multi-paso: usar tool calling y contexto largo para tareas que requieren varias llamadas a herramientas manteniendo el estado de la conversacion.
- Despliegue soberano en hardware AMD: servir el modelo en estaciones con GPUs RDNA4 (por ejemplo, Radeon AI PRO R9700) sin depender de CUDA, util en entornos con requisitos de proveedor.
- Procesamiento por lotes de alto rendimiento: aprovechar los 314 tok/s agregados con cuatro streams para tareas de generacion masiva en un solo nodo de dos GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de velocidad medidas en 2x Radeon AI PRO R9700 (gfx1201) con `--tp 2`, generacion greedy de 768 tokens sobre ocho prompts, profundidad 7, `--max-num-seqs 8 --max-model-len 200000 --kv-cache-dtype fp8`:

| Escenario | tok/s |
|---|---|
| Un stream, los ocho prompts | 141 |
| Un stream, prosa | 93 |
| Un stream, codigo | 184 |
| Cuatro streams, total | 314 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 28,67 GiB; con KV cache FP8 y contexto de hasta 200.000 tokens se necesita margen adicional, por lo que en la practica no cabe en una GPU consumer de 24 GB a contexto completo.
- GPU recomendadas: 2x Radeon AI PRO R9700 (gfx1201, RDNA4) es la configuracion probada por el autor con tensor parallelism `--tp 2`.
- Cabe en consumer GPU: no hay datos de ejecucion en GPUs consumer; el contenedor esta construido y probado en RDNA4 profesional y requiere radiance 1.2.3 o superior.
- Opciones de despliegue: exclusivamente el motor radiance; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 141 tok/s en un stream (93 en prosa, 184 en codigo) y 314 tok/s agregados con cuatro streams en la configuracion de dos R9700.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada que permitan contrastar este contenedor con alternativas. Como referencia estructural, el modelo base es Qwen/Qwen3.8-27B-FP8 (Apache 2.0, FP8) y el drafter es z-lab/Qwen3.8-27B-DFlash2; ambos son los componentes directos con los que se compararia, pero no se aportan cifras de rendimiento relativas.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| StillDeadcode/qwen3.8-27b-fp8 | 27B | 262.144 entrenados / 200.000 probados | `.rad` (radiance) | Apache 2.0 |
| Qwen/Qwen3.8-27B-FP8 | 27B | no disponible | safetensors FP8 | Apache 2.0 |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible (drafter) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia estricta del motor radiance 1.2.3 o superior; versiones anteriores rechazan el fichero.
- Solo probado en GPUs AMD RDNA4 (gfx1201) con ROCm; no hay evidencia de funcionamiento en otras arquitecturas.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- No se declara la lista de idiomas soportados; la cobertura multilingue no esta verificada mas alla de una prueba anecdótica en aleman.
- El contexto probado (200.000 tokens) es inferior al entrenado (262.144); el rendimiento mas alla de 200K no esta validado.
- El drafter en 2 bits y MXFP4 puede introducir perdida de calidad en la especulacion; el rescoring de 32 candidatos mitiga pero no elimina ese riesgo.
- El repositorio no registra descargas y tiene pocos likes, por lo que la validacion comunitaria es practicamente inexistente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter por separado.

## Enlaces

- Hugging Face: https://huggingface.co/StillDeadcode/qwen3.8-27b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Drafter: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
