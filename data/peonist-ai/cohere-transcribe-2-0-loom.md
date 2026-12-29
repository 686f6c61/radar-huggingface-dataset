# peonist-ai/cohere-transcribe-2-0-loom

## Resumen
`peonist-ai/cohere-transcribe-2-0-loom` es un paquete de inferencia de Loom (runtime "halogen") que empaqueta el modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de Cohere Labs, adaptado para ejecutarse en GPUs AMD Strix Halo (arquitectura gfx1151). No es un modelo entrenado desde cero: los pesos derivan del checkpoint upstream de CohereLabs y solo se han transformado para eliminar dependencias de PyTorch y acelerar la carga. El modelo resuelve transcripción de audio en 14 idiomas con dos modos de salida (`verbatim` y `clean`).

La relevancia de este paquete es operativa: permite servir ASR en hardware AMD de consumo/estación de trabajo sin conversión previa, con pesos ya preparados en BF16 y una latencia declarada de unos 95 ms para clips de 10 s (~105x tiempo real). El repo pesa 4,3 GB y se distribuye bajo Apache-2.0.

La información pública disponible (repo de Hugging Face y model card) no detalla arquitectura interna, número de parámetros ni benchmarks comparativos; a continuación se documenta únicamente lo verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint ASR upstream de CohereLabs/cohere-transcribe-2.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio; clips medidos de 10,02 s y 35,00 s) |
| Tipos de cuantizacion | BF16 sin pérdida (lossless) en `parameter/cohere_asr2_bf16.safetensors`; no se mencionan otros formatos |
| Idiomas soportados | 14 idiomas (lista no detallada en la información disponible) |
| Licencia | Apache-2.0 (los archivos bajo `motif/` son MIT, procedentes de ROCm/hrx-loom-library) |
| Formato de pesos | safetensors (`cohere_asr2_bf16.safetensors`) y `tokenizer.json` |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Modelo base | CohereLabs/cohere-transcribe-2.0 (revisión `e7a14c47621a0b2f905fe22e42f601ac0e218201`) |
| Pipeline | automatic-speech-recognition |
| Tamaño del repo | 4,3 GB |
| Hardware objetivo | AMD Strix Halo (gfx1151) |
| Runtime requerido | halogen-flash-server 0.25.0 o superior |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura del modelo base: no se indica si es un encoder-decoder transformer, ni el número de parámetros, ni los datos de entrenamiento, tokens, composición del dataset o si hubo ajuste con RLHF/DPO. Lo único documentado es la naturaleza del paquete: los pesos son el checkpoint upstream de Cohere Transcribe 2.0 con modificaciones de formato.

Las modificaciones aplicadas por el autor del paquete son concretas y verificables en la model card: se ha plegado analíticamente la capa `BatchNorm1d` del encoder en las convoluciones depthwise, realizando el cálculo en FP64 y almacenando el resultado en BF16; los pesos de convolución 1x1 se han comprimido a 2D; y se han incrustado las tablas log-mel de tipo Slaney y Hann en FP32. El `tokenizer.json` no se ha modificado respecto al upstream. El objetivo de estas transformaciones es permitir la ejecución directa en el servidor halogen sin PyTorch ni paso de conversión.

## Capacidades
- Reconocimiento automático del habla (ASR) sobre audio en 14 idiomas.
- Dos modos de transcripción: `verbatim` y `clean`.
- Inferencia sin PyTorch ni conversión de pesos, mediante el runtime halogen-flash-server.
- API compatible con el endpoint `/v1/audio/transcriptions` (multipart con archivo de audio, campo `model` y campo `language`).
- Ejecución en GPU AMD Strix Halo (gfx1151) vía dispositivos `/dev/kfd` y `/dev/dri`.
- No se documentan capacidades de tool calling, agentes, visión, traducción, diarización ni marcas de tiempo.

## Casos de uso
- Transcripción de reuniones en local: el paquete permite procesar audio de decenas de segundos en unos 290 ms en Strix Halo, lo que hace viable transcribir grabaciones largas troceadas en un portátil con GPU AMD sin depender de la nube.
- Subtitulado de vídeo: la relación de ~105x tiempo real sobre clips de 10 s permite generar transcripciones para vídeos de contenido hablado en un flujo por lotes con un solo nodo.
- Dictado y entrada de voz en aplicaciones de escritorio: el endpoint HTTP local en `127.0.0.1:8731` sirve para integrar transcripción de fragmentos cortos con baja latencia sin salida a red.
- Procesamiento por lotes de archivos de audio en entornos sin PyTorch: al no requerir conversión ni framework Python, encaja en contenedores mínimos con Podman y volumen de solo lectura para los pesos.
- Servicio de transcripción multiidioma interno: con 14 idiomas y selección explícita de `language` por petición, se puede exponer un servicio único para equipos que trabajan con audio en varios idiomas.
- Archivado y búsqueda de actas: la transcripción resultante se puede indexar en sistemas de búsqueda textual; el modo `clean` reduce artefactos de habla para documentos finales y `verbatim` conserva la literalidad para registros.
- Evaluación de pipelines ASR sobre hardware AMD: útil como referencia de rendimiento de BF16 sin pérdida frente a la implementación PyTorch ROCm, que según la model card es 3,4 veces más lenta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible. Sí hay mediciones de rendimiento del paquete en AMD Strix Halo (gfx1151, BF16 sin pérdida):

| Medicion | Valor |
|---|---|
| Clip de 10,02 s (en caliente) | ~95 ms (~105x tiempo real) |
| Clip de 35,00 s (en caliente) | ~290 ms (~121x tiempo real) |
| Velocidad de decodificacion | 539-635 tok/s en BF16 sin pérdida |
| Comparacion con PyTorch ROCm BF16 | 3,4x más rápido |

## Requisitos de hardware
- GPU objetivo: AMD Strix Halo, arquitectura gfx1151 (APU con memoria unificada). No se documenta soporte para NVIDIA ni para otras GPUs AMD.
- VRAM estimada: no disponible. El repo ocupa 4,3 GB en disco en BF16.
- Compatibilidad con GPU de consumo: el único hardware soportado declarado es Strix Halo; no consta soporte en RTX 4090 ni en otras tarjetas consumer.
- Entorno de ejecución: imagen `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` o superior, lanzada con Podman y acceso a `/dev/kfd` y `/dev/dri`, con `--security-opt seccomp=unconfined` y los pesos montados en solo lectura.
- Opciones de despliegue: halogen-flash-server expone una API HTTP en el puerto 8731. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~95 ms para 10,02 s de audio y ~290 ms para 35,00 s en caliente; 539-635 tok/s de decodificación.
- Descarga: `hf download peonist-ai/cohere-transcribe-2-0-loom --local-dir "$HOME/models/cohere-transcribe"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peonist-ai/cohere-transcribe-2-0-loom | no disponible | no disponible (audio) | ~105-121x tiempo real en Strix Halo BF16 | Apache-2.0 (motif/ MIT) | Hugging Face, 0 descargas, 0 likes |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible (audio) | 3,4x más lento que el paquete Loom en PyTorch ROCm BF16 | no disponible en la información | Upstream en Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos ASR en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias
- El paquete solo funciona en AMD Strix Halo (gfx1151) con halogen-flash-server 0.25.0 o superior; no hay soporte declarado para CUDA ni para otras GPUs.
- Riesgo de alucinación en ASR: no se aportan tasas de error (WER) ni idiomas concretos evaluados, por lo que la fiabilidad por idioma es desconocida.
- La lista de los 14 idiomas no se detalla en la información disponible.
- Licencia Apache-2.0 en los pesos; los archivos de `motif/` proceden de ROCm/hrx-loom-library y son MIT, con archivo `ROCM-LOOM-LICENSE` independiente.
- El repo tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-28): es un artefacto recién publicado, sin validación comunitaria.
- Las mediciones de rendimiento las publica el propio autor del paquete, sin metodología detallada ni tests de calidad.
- El despliegue de ejemplo requiere `--security-opt seccomp=unconfined`, lo que reduce el aislamiento del contenedor; conviene revisarlo en producción.
- No se documentan capacidades de puntuación, diarización, marcas de tiempo ni control de duración máxima de audio.

## Enlaces
- Repo del paquete: https://huggingface.co/peonist-ai/cohere-transcribe-2-0-loom
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Código del programa: https://github.com/peonist-ai/textiles/tree/main/programs/wenis/cohere-transcribe-2-0
- Imagen del servidor: ghcr.io/peonist-ai/halogen-flash-server:0.25.0 (no se proporciona URL web)
- ROCm/hrx-loom-library: no se proporciona enlace directo en la información disponible
