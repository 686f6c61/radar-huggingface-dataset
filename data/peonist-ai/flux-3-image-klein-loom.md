# peonist-ai/flux-3-image-klein-loom

## Resumen

FLUX.3 Image Klein es un modelo de generación de imágenes de Black Forest Labs que, en esta ficha, se distribuye como paquete Loom empaquetado por peonist-ai bajo el identificador `peonist-ai/flux-3-image-klein-loom`. El paquete permite ejecutar tanto generación texto-imagen (`POST /v1/images/generations`) como edición con múltiples referencias (`POST /v1/images/edits`) sin pasos de conversión manual, orientado específicamente a hardware AMD Strix Halo (gfx1151) mediante el servidor `halogen-flash-server` a partir de la versión 0.25.0.

El modelo base es un fine-tune de `black-forest-labs/flux-3-image-klein` y se distribuye en formato safetensors con pesos sin modificar respecto a la revisión upstream `3b767ff9b5261d71645e2ec49d87d298d955238d`, excepto los decodificadores y codificadores VAE, que se han transpuesto a un formato channels-last tap-major en FP32 con tablas de normalización por lotes precalculadas. La relevancia ahora reside en que es una de las primeras distribuciones que expone FLUX.3 Klein en un runtime optimizado para GPU integrada AMD, con tiempos medidos de ~24,1 s para 1024×1024 a 16 pasos en BF16.

El repositorio ocupa 20,3 GB e incluye pesos del transformer, text encoder en dos fragmentos y tokenizer. La licencia es la FLUX Kommunity License 1.0, con acceso condicionado (gated) y aceptación obligatoria de la política de uso aceptable de Black Forest Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión basada en transformer (FLUX.3 Image Klein); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 verificado en las mediciones publicadas; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | FLUX Kommunity License 1.0 (gated; AUP de Black Forest Labs); programa Loom Apache-2.0; ficheros `motif/` MIT (ROCm/hrx-loom-library) |
| Formato de pesos | safetensors (`model.safetensors`, `text_encoder/model-0000x-of-00002.safetensors`, `vae_*_cl.safetensors`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de FLUX.3 Image Klein de Black Forest Labs, diseñado para generación texto-imagen y edición multi-referencia. Esta distribución no modifica los pesos del transformer ni del text encoder respecto a la revisión upstream `3b767ff9b5261d71645e2ec49d87d298d955238d`. Sí se modifican `parameter/vae_decoder_cl.safetensors` y `parameter/vae_encoder_cl.safetensors`, derivados de `ae.safetensors` upstream: los pesos de convolución se transpuseron a un layout channels-last tap-major en FP32 con tablas de escala de normalización por lotes precalculadas, lo que optimiza el kernel en el backend halogen.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si el modelo base empleó RLHF, DPO u otro esquema de alineamiento. El pipeline declarado es `text-to-image` y las etiquetas incluyen `image-to-image` y `flux`. El runtime Loom añade un servidor compatible con los endpoints `/v1/images/generations` y `/v1/images/edits` (formato OpenAI-like) y requiere halogen-flash-server 0.25.0 o superior.

## Capacidades

- Generación de imágenes a partir de prompt de texto (text-to-image) a resoluciones como 512×512 y 1024×1024.
- Edición de imágenes con múltiples referencias (image-to-image con `image` y `prompt`).
- Control fino de generación mediante parámetros explícitos: `size`, `steps`, `seed` y `response_format` (`b64_json`).
- Compatibilidad con API estilo OpenAI en los endpoints `/v1/images/generations` y `/v1/images/edits`.
- Ejecución local en GPU integrada AMD Strix Halo (gfx1151).
- Despliegue sin pasos de conversión de PyTorch: descarga directa con `hf download` y arranque con `podman`.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio en la información disponible.

## Casos de uso

- Prototipado de arte conceptual en estaciones de trabajo con GPU integrada AMD: el modelo permite generar imágenes 512×512 en ~6,2-6,9 s (16 pasos) o 1024×1024 en ~24,1 s en BF16 sobre Strix Halo, sin requerir GPU dedicada.
- Edición iterativa de imágenes en local: el endpoint `/v1/images/edits` acepta una imagen de referencia y un prompt de reestilado ("Restyle in brushed copper under warm rim light"), permitiendo ciclos de refinado sin depender de servicios en la nube.
- Generación determinista de activos para pipelines de CI: la fijación de `seed` en las llamadas permite reproducibilidad, útil para servir catálogos de imágenes versionadas en entornos controlados.
- Despliegue on-premise con requisitos de confidencialidad: al ejecutarse completamente local con `podman` y sin salida a internet tras la descarga de pesos, es adecuado para organizaciones que no pueden enviar prompts a servicios externos.
- Aplicaciones de escritorio o demos interactivas en hardware AMD: los tiempos medidos a 8 pasos (~3,1-3,3 s a 512×512) son compatibles con interfaces interactivas que requieran latencia sub-10 s.
- Benchmarking y caracterización de backends: el rendimiento documentado frente a PyTorch ROCm BF16 (2,63× más rápido a 1024×1024) lo hace útil como caso de estudio para evaluar kernels alternativos en GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (ni MMLU, ni FID, ni CLIP score, ni comparaciones cuantitativas con otros modelos).

Se han publicado mediciones de rendimiento de inferencia en AMD Strix Halo (gfx1151, BF16):

| Tarea | Resolucion | Pasos | Tiempo medido |
|---|---|---|---|
| Text-to-image | 512×512 | 16 | ~6,2–6,9 s |
| Text-to-image | 512×512 | 8 | ~3,1–3,3 s |
| Text-to-image | 1024×1024 | 16 | ~24,1 s (2,63× más rápido que PyTorch ROCm BF16) |
| Image-to-image (edit) | 512×512 | 8 | ~5,7 s |
| Image-to-image (edit) | 512×512 | 16 | ~10,9 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 20,3 GB en disco y las mediciones son en BF16 sobre GPU integrada AMD Strix Halo.
- Hardware recomendado: AMD Strix Halo (gfx1151) es el único target documentado por el autor.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA (RTX 4090 y similares) ni para otras GPUs AMD con este paquete Loom; el runtime requerido es halogen-flash-server 0.25.0+.
- Opciones de despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` con `podman`, exponiendo el servidor en `127.0.0.1:8731`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: según las cifras medidas arriba en Strix Halo BF16 (por ejemplo, ~24,1 s a 1024×1024 en 16 pasos; ~5,7 s para edición 512×512 a 8 pasos).
- Flag de ejemplo indicado: `HALOGEN_CHECKPOINT=/models/package` con el directorio de pesos montado en `/models/package:ro`.

## Comparativa con modelos similares

| Modelo | Base | Licencia | Formato de despliegue | Target de hardware documentado | Tiempos documentados |
|---|---|---|---|---|---|
| `peonist-ai/flux-3-image-klein-loom` | black-forest-labs/flux-3-image-klein | FLUX Kommunity License 1.0 (gated) | halogen-flash-server (podman) | AMD Strix Halo (gfx1151) | 1024×1024 16 pasos: ~24,1 s |
| `black-forest-labs/flux-3-image-klein` (upstream) | — | FLUX Kommunity License 1.0 | no disponible en esta ficha | no disponible | no disponible |
| Alternativas de generación de imágenes open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no cubre otros modelos comparables de la misma categoría con datos verificables, por lo que no se realiza comparativa numérica con terceras opciones.

## Limitaciones y advertencias

- Acceso condicionado: el paquete es gated y exige aceptar la FLUX Kommunity License 1.0 y la política de uso aceptable de Black Forest Labs antes de la descarga.
- Licencia restrictiva para producción: la FLUX Kommunity License 1.0 impone condiciones de uso comercial que deben revisarse antes de distribuir el modelo o sus salidas; no es una licencia permisiva tipo Apache 2.0 para los pesos.
- Hardware restringido: el paquete Loom está optimizado y documentado solo para AMD Strix Halo (gfx1151); no se garantiza ejecución en otras GPUs sin trabajo adicional de port.
- Versión mínima de runtime: requiere halogen-flash-server 0.25.0 o superior; versiones anteriores pueden no funcionar.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Idiomas soportados: no se detallan; las capacidades multilingües del modelo base no están documentadas en esta ficha.
- Sin benchmarks de calidad de imagen (FID, CLIP score, elo de preferencia) publicados en esta distribución.
- El paquete modifica el VAE respecto al upstream; la salida puede no ser numéricamente idéntica a la del modelo base en idénticos prompts y seeds.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peonist-ai/flux-3-image-klein-loom
- Modelo base upstream: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Código del programa Loom (textiles): https://github.com/peonist-ai/textiles/tree/main/programs/wenis/flux-3-image-klein
- Imagen de runtime halogen-flash-server: `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`
