# seanlab007/Kandinsky-6.0-Lite-5s-Diffusers

## Resumen

Kandinsky 6.0 Video es una familia de modelos de difusión para generación conjunta y sincronizada de vídeo y audio, desarrollada por KandinskyLab. La familia se compone de dos variantes: Lite (3B parámetros) y Pro (29B parámetros); este repositorio aloja el checkpoint Lite de 3B en formato diffusers. Ambos modelos generan clips de 5 segundos con audio sincronizado a 44 kHz (incluyendo lip-sync) en dos modos: texto-a-audio-vídeo (T2AV) e imagen-a-audio-vídeo (TI2AV). Un modelo de superresolución independiente eleva la salida hasta Full-HD (1920×1080).

La relevancia de esta versión estriba en la unificación de vídeo y audio en un único pipeline de difusión con conditioning multimodal, integrándose ya en el ecosistema Diffusers mediante la clase `Kandinsky6TI2VAPipeline` y con soporte anunciado en vLLM-Omni, SGLang, FastVideo y ComfyUI. La variante Lite de 3B reduce sustancialmente los requisitos de hardware respecto a la Pro de 29B, lo que permite inferencia en GPUs de consumo elevado o en entornos con offload de modelo a CPU.

El modelo se distribuye bajo licencia MIT, con pesos en safetensors orientados a la librería diffusers. El repositorio tiene un tamaño aproximado de 27,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo y audio sincronizados (variante Lite de la familia Kandinsky 6.0); arquitectura interna no detallada en la información disponible |
| Parametros totales | 3B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo generativo de difusión); duración de generación: 5 segundos, 121 frames a 24 fps |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, dtype recomendado bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

Kandinsky 6.0 Video es una familia de modelos de difusión de tipo foundation para generación de texto-a-audio-vídeo (T2AV) e imagen-a-audio-vídeo (TI2AV). Según la model card, el pipeline emplea un encoder de texto Qwen2.5-VL, con una opción `expand_prompts` que permite reescribir prompts cortos en descripciones detalladas antes de la codificación (añade latencia sin requerir pesos adicionales). La superresolución se realiza mediante `Kandinsky6SRPipeline` con difusión por tiles en el espacio latente K-VAE (factores ×2, ×2.25 y ×4, con mezcla de tiles solapados mediante ventanas de Hann).

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se especifica en la información disponible la arquitectura interna (transformer, DiT, hybrid, etc.), el método de muestreo ni innovaciones técnicas concretas más allá del uso de K-VAE para superresolución y el encoder Qwen2.5-VL para expansión de prompt.

## Capacidades

- Generación de vídeo de 5 segundos (121 frames a 24 fps) a partir de texto (T2AV).
- Generación de vídeo a partir de imagen de referencia (TI2AV): la imagen condiciona el primer frame y el modelo genera la continuación descrita en el prompt.
- Generación de audio sincronizado a 44 kHz junto con el vídeo, con soporte declarado de lip-sync.
- Modo solo vídeo mediante `sample_audio=False`.
- Expansión de prompts mediante Qwen2.5-VL (`expand_prompts=True`).
- Superresolución posterior hasta ×4 con `Kandinsky6SRPipeline` para alcanzar Full-HD (1920×1080).
- Soporte integrado en Diffusers (`Kandinsky6TI2VAPipeline`, `Kandinsky6SRPipeline`) y anunciado en vLLM-Omni, SGLang, FastVideo y ComfyUI.

## Casos de uso

- Generación de cortos publicitarios: crear spots de 5 segundos con audio sincronizado a partir de un prompt descriptivo, útil para prototipado rápido de campañas y storyboards.
- Previsualización de escenas cinematográficas: usar T2AV para generar planos con iluminación y atmósfera descritas textualmente antes de rodar, reduciendo costes de preproducción.
- Animación de imágenes fijas: emplear TI2AV para dar movimiento y audio a fotografías o ilustraciones (por ejemplo, un personaje que reacciona lentamente) como base para contenido en redes sociales.
- Creación de contenido para vídeo social: clips de 5 segundos con audio listos para stories y reels; la disponibilidad del modelo Lite en un entorno de 3B permite desplegarlo en la propia infraestructura.
- Prototipado en ComfyUI para estudios creativos: la integración con ComfyUI permite experimentar con prompts y variantes de audio sin escribir código, útil para artistas técnicos.
- Superresolución de clips existentes: aplicar `Kandinsky6SRPipeline` a material generado o grabado para elevarlo a Full-HD con factores ×2 a ×4, integrable en pipelines de postproducción.
- Generación de audio incidental y ambiente: la salida de audio sincronizado es adecuada para añadir atmósferas, efectos y música a clips en entornos donde no se dispone de un pipeline de audio independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 27,8 GB en disco; el peso de 3B en bfloat16 ronda aproximadamente 6 GB en memoria, pero la VRAM real de inferencia depende de los componentes auxiliares (VAE, encoder de texto Qwen2.5-VL, etapas de decodificación de vídeo y audio), no detallados.
- GPU recomendadas: no disponible. La model card del ejemplo usa `enable_model_cpu_offload()`, lo que permite ejecutar con offload a CPU en GPUs con VRAM limitada.
- Cabe en consumer GPU: no se especifica; la combinación de 3B parámetros y uso de offload sugiere viabilidad en GPUs de consumo de gama alta, pero no hay confirmación en la información disponible.
- Opciones de despliegue: Diffusers (pipeline oficial), vLLM-Omni, SGLang, FastVideo y ComfyUI.
- Latencia y throughput estimados: no disponibles. La model card indica que `expand_prompts=True` añade latencia sin requerir pesos adicionales; la superresolución con el checkpoint flow-matching ejecuta 4 steps por tile.

## Comparativa con modelos similares

| Modelo | Parametros | Modo | Audio sincronizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky 6.0 Video Lite (este modelo) | 3B | T2AV y TI2AV | Sí, 44 kHz | MIT | Hugging Face, Diffusers |
| Kandinsky 6.0 Video Pro | 29B | T2AV y TI2AV | Sí, 44 kHz | No disponible | Referenciado por la model card |
| Otros modelos de vídeo texto-a-vídeo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: aplicable en cuanto a que el modelo puede generar contenido visual y audio no solicitado; no hay evaluación publicada en la información disponible.
- Contexto o idioma: no se especifican idiomas soportados; el encoder de texto Qwen2.5-VL se menciona pero no se detalla su cobertura idiomática en este repositorio.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial en la información disponible; el autor original del modelo es KandinskyLab y el repositorio publicado es un espejo bajo autor `seanlab007` con 0 descargas y 0 likes en el momento de la consulta.
- Caveat de producción: la model card recomienda `num_inference_steps=50`, `guidance_scale=5.0`, `height=480`, `width=864`, `num_frames=121` a 24 fps. Para superresolución se indica configurar `torch._inductor.config.max_autotune = True` como requisito.
- Este repositorio es una réplica no oficial del modelo original (autor distinto al de la model card); conviene contrastar pesos y licencia con el repositorio oficial antes de uso en producción.

## Enlaces

- Hugging Face (repositorio citado): https://huggingface.co/seanlab007/Kandinsky-6.0-Lite-5s-Diffusers
- Repositorio oficial referenciado en la model card: https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers
- Informe técnico: https://arxiv.org/pdf/2610.05608
- Página del modelo en KandinskyLab: https://kandinskylab.ai/models/video/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-Pro-distill-5s
- Documentación de Diffusers: https://huggingface.co/docs/diffusers/main/en/api/pipelines/kandinsky6
- Documentación de vLLM-OMNI: https://docs.vllm.ai/projects/vllm-omni/en/latest/api/vllm_omni/diffusion/models/kandinsky6/
- Documentación de SGLang: https://docs.sglang.io/cookbook/diffusion/Kandinsky/Kandinsky6
- FastVideo: https://haoailab.com/FastVideo/inference/kandinsky6/
- ComfyUI: https://registry.comfy.org/nodes/kandinsky6
