# royjiang/WeMM-Embedding-Omni-0.9B-GGUF-Metal

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF-Metal es un paquete de despliegue para ejecutar el modelo de embeddings omnimodal `tencent/WeMM-Embedding-Omni-0.9B-GGUF` de forma local en macOS sobre Apple Silicon. No contiene pesos propios: distribuye una configuración de servidor HTTP persistente (`wemm-omni-server`), un parche de compatibilidad con FFmpeg 8 y scripts de compilación y descarga que obtienen los ficheros GGUF y safetensors directamente del repositorio original de Tencent. El autor del empaquetado es royjiang.

El modelo subyacente resuelve un problema concreto: generar embeddings unificados para texto, imagen, audio y vídeo en un mismo espacio vectorial, con soporte de Matryoshka Representation Learning (MRL) para truncar la dimensionalidad de salida a 64, 128, 256, 512 o 1024. El runtime original de Tencent ofrece únicamente una CLI de un solo uso que recarga aproximadamente 1,9 GB de pesos en cada invocación; este empaquetado mantiene esos pesos residentes en memoria unificada y expone endpoints compatibles con la API de OpenAI.

La relevancia práctica está en el rendimiento medido sobre un Apple M5 Max: latencias en caliente de unos 12,55 ms para una consulta de texto a 256 dimensiones, 875,87 ms para una imagen 1080p, 412,85 ms para un clip de audio y 10,77 s para un vídeo 720p de 126 segundos con audio, con una huella residente de aproximadamente 2,24 GiB. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings omnimodal; runtime basado en llama.cpp con proyección multimodal y módulo de audio separados) |
| Parametros totales | 0,9B (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32768 tokens (configuración recomendada del servidor) |
| Tipos de cuantizacion | Q6_K para el modelo de lenguaje (`language-Q6_K.gguf`); `mmproj.gguf` y `audio.gguf` en formato GGUF; `frontend.safetensors` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (lenguaje, proyección multimodal y audio) y safetensors (frontend); los pesos no se duplican, se descargan del repositorio de Tencent |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base de Tencent ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la estructura del despliegue: un modelo de lenguaje en GGUF Q6_K, un proyector multimodal (`mmproj.gguf`) para imagen y vídeo, un módulo de audio (`audio.gguf`) y un frontend en safetensors, todos ellos gestionados por un runtime derivado de llama.cpp con offload completo a Metal (`--gpu-layers 99`).

La innovación técnica destacable de este empaquetado es el servidor HTTP persistente (`src/omni_server.cpp`), que evita la recarga de pesos en cada petición y expone endpoints compatibles con OpenAI: `/healthz`, `/v1/models`, `/v1/embeddings` y `/v1/omni/embeddings`. Este último acepta rutas locales o URIs `data:` en base64 para imagen, audio y vídeo, con soporte de `use_audio_in_video` y tratamiento de vídeo silencioso mediante `ffprobe`. El modelo emplea Matryoshka Representation Learning, lo que permite truncar la dimensionalidad del embedding sin reentrenar. El parche incluido sustituye `-vsync 0` por `-fps_mode passthrough` para compatibilidad con FFmpeg 8.x.

## Capacidades

- Generación de embeddings de texto con dimensionalidad configurable (64, 128, 256, 512 o 1024) mediante MRL.
- Embeddings de imagen, incluida resolución 1080p.
- Embeddings de audio a partir de clips.
- Embeddings de vídeo, con extracción opcional del audio de la pista de vídeo (`use_audio_in_video`).
- Embeddings multimodales en un espacio vectorial unificado (texto, imagen, audio y vídeo comparables entre sí).
- Procesamiento por lotes de cadenas de texto en una misma petición a `/v1/embeddings`.
- API compatible con OpenAI, lo que facilita sustituir servicios de embeddings existentes.
- Gestión de vídeo sin pista de audio mediante `ffprobe`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generación de texto libre: el pipeline es exclusivamente `feature-extraction`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica multimodal: indexar un catálogo de imágenes, vídeos y textos con embeddings en el mismo espacio y permitir consultas cruzadas (por ejemplo, buscar un vídeo a partir de una descripción textual) gracias al endpoint `/v1/omni/embeddings`.
- Deduplicación y clustering de contenido audiovisual: generar embeddings de vídeo y audio para agrupar clips similares en pipelines de moderación o curación de bibliotecas, con latencias de aproximadamente 10,77 s por vídeo de 126 s en M5 Max.
- Sistemas de recomendación: calcular embeddings de ítems (imagen de producto, audio de podcast, texto descriptivo) y alimentar un motor de similitud vectorial; la dimensionalidad truncable a 64 o 128 reduce el coste de almacenamiento en la base de datos vectorial.
- RAG sobre documentación con imágenes: indexar manuales que combinan texto y capturas, usando el modelo como encoder único y evitando mantener dos modelos separados para texto e imagen.
- Búsqueda por voz o audio: transcribir indirectamente mediante embeddings de audio para recuperar clips o fragmentos relacionados, útil en archivos de podcasts o grabaciones de reuniones.
- Prototipado local en macOS: desarrolladores que trabajan en Apple Silicon pueden levantar el servidor con `./scripts/build_metal.sh` y probar flujos multimodales sin depender de APIs externas, con una huella de 2,24 GiB de RAM unificada.
- Clasificación zero-shot de medios: comparar embeddings de contenido contra embeddings de etiquetas textuales para etiquetar imágenes o vídeos sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio sí aporta mediciones de latencia en caliente sobre un Apple M5 Max:

| Modalidad | Dimension de salida | Latencia en caliente |
|---|---:|---:|
| Consulta de texto | 256 | ~12,55 ms |
| Imagen 1080p | 1024 | ~875,87 ms |
| Clip de audio | 1024 | ~412,85 ms |
| Vídeo 720p de 126 s con audio | 1024 | ~10,77 s |

Huella residente del servicio: ~2,24 GiB RSS.

## Requisitos de hardware

- VRAM/RAM unificada: aproximadamente 2,24 GiB en residente con el modelo cargado en memoria unificada (M5 Max medido); el runtime original recarga unos 1,9 GB de pesos por invocación.
- GPU: Apple Silicon con soporte Metal; las mediciones se realizaron en un M5 Max. No se documentan requisitos para GPU NVIDIA o AMD en esta información.
- Cabe en equipos consumer Apple Silicon: el consumo de 2,24 GiB es asumible en la mayoría de configuraciones de memoria unificada de 16 GB o superiores.
- Opciones de despliegue: servidor propio `wemm-omni-server` compilado con `scripts/build_metal.sh` (clona WeMM-Embedding y una versión fijada de llama.cpp y aplica el parche); configuración recomendada `--gpu-layers 99 --threads 8 --context 32768 --batch 512`.
- Latencia y throughput: las latencias por modalidad figuran en la tabla de benchmarks; el throughput agregado no está disponible.
- Dependencias: FFmpeg 8.x con el parche incluido, CMake y las librerías dinámicas en `dist/bin` (`DYLD_LIBRARY_PATH`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Despliegue local |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B (este paquete) | 0,9B | 32768 | Texto, imagen, audio, vídeo | Apache 2.0 | Sí, Apple Silicon Metal |
| tencent/WeMM-Embedding-Omni-0.9B-GGUF (upstream) | 0,9B | no disponible | Texto, imagen, audio, vídeo | Apache 2.0 | Sí, CLI de un solo uso |
| Alternativas de embeddings multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de embeddings omnimodales en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: si el repositorio upstream de Tencent cambia o se retira, el script `download_gguf.sh` puede fallar.
- El pipeline es exclusivamente de extracción de características; no genera texto ni responde a instrucciones.
- Solo se documenta soporte para Apple Silicon con Metal; no hay indicaciones de funcionamiento en otras plataformas.
- Los idiomas soportados no están documentados, por lo que no puede garantizarse cobertura multilingüe.
- No se han publicado evaluaciones de sesgo, alucinación o robustez del modelo base.
- El rendimiento medido corresponde a un único hardware (M5 Max); en equipos con menos núcleos GPU las latencias pueden ser notablemente superiores.
- La compatibilidad con FFmpeg 8 depende del parche incluido; sin él, el procesamiento de vídeo falla con `-vsync 0`.
- El contexto de 32768 tokens es una configuración del servidor, no necesariamente el máximo arquitectónico del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Tencent por si añade restricciones adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/royjiang/WeMM-Embedding-Omni-0.9B-GGUF-Metal
- Modelo base en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Código fuente y parches: https://github.com/roy-jiang/wemm-embedding-omni-metal
- Runtime upstream de Tencent: https://github.com/Tencent/WeMM-Embedding
