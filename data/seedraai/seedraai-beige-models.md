# SEEDRAAI/SEEDRAAI-Beige-Models

## Resumen

SEEDRAAI/SEEDRAAI-Beige-Models no es un modelo individual, sino un repositorio agregador de ficheros de modelos para el paquete de workflows de ComfyUI denominado SEEDRAAI Beige. El autor, SEEDRAAI, recopila en un único lugar los pesos necesarios para sus flujos de generación de imagen y vídeo (modelos de difusión, text encoders, VAE, LoRAs, CLIP vision y modelos de interpolación de fotogramas), renombra algunos ficheros y los organiza en las carpetas exactas que ComfyUI espera. El propio autor declara que no reclama la autoría de los modelos: cada fichero conserva su licencia original y procede de terceros acreditados.

El repositorio tiene un tamaño de 183,0 GB y está etiquetado con `comfyui`, `image-generation`, `video-generation`, `lora` y `seedraai`. La licencia se declara como "mixed" (otra), dado que conviven pesos con licencias distintas. No se publican parámetros totales, longitud de contexto ni idiomas soportados, porque el contenido son pesos de modelos de difusión y sus componentes auxiliares, no un modelo de lenguaje con una ficha técnica unificada.

Su relevancia es práctica: agrupa en un solo sitio los ficheros que exigen más de una docena de workflows (Lumen, Nocturne, Verdigris, Palimpsest, Visage, Drape, Selvedge, Parallax, Afterdark, Silvergrain, Axiom/Cadence/Contour/Filament/Kinetic/Volute, Chimera, Metamorph y Counterpart), evitando que el usuario tenga que perseguir veinte enlaces distintos. El repositorio se creó el 12 de noviembre de 2026 y se actualizó el 10 de diciembre de 2026, con 0 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agregado de modelos de difusion, text encoders, VAE y LoRAs para ComfyUI) |
| Parametros totales | no disponible (depende de cada fichero incluido) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (scaled, e4m3fn), int8 (convrot), int8 GPTQ, w4a8, nvfp4 AWQ, bf16, fp16, fp32 |
| Idiomas soportados | no disponible |
| Licencia | mixed (other); cada fichero mantiene su licencia original |
| Formato de pesos | safetensors (mayoria); tambien ficheros .pth de terceros referenciados fuera del repo |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura propia ni un proceso de entrenamiento. Lo que contiene es un conjunto de artefactos de inferencia para ComfyUI, organizados por tipo: `diffusion_models/` (modelos de difusión como `krea2_turbo_fp8_scaled.safetensors`, `moss_image_base_int8_convrot.safetensors`, `seedvr2_ema_3b_fp8_e4m3fn.safetensors` y `Minimax-h3_Singularity_ref2va_v2_int8.safetensors`), `text_encoders/` (por ejemplo `qwen3vl_4b_fp8_scaled.safetensors`, `qwen3.5_9b_w4a8_gptq.safetensors` y `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`), `vae/` (`qwen_image_vae.safetensors`, `flux2-vae_small.safetensors`, `wan_2.1_vae.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `ema_vae_fp16.safetensors`), `loras/` (adaptadores propios renombrados como `seedraai_snapshot_v2.safetensors`, `seedraai_dermis.safetensors`, `seedraai_vérité.safetensors`, `seedraai_muse.safetensors`, `seedraai_facesync_q2.safetensors`, `seedraai_facesync_k2.safetensors`, `seedraai_raw_v2.safetensors`) y `frame_interpolation/` (`rife_v4.26.safetensors`).

No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de ajuste como RLHF o DPO. Las únicas innovaciones técnicas observables son de despliegue: el uso de cuantizaciones mixtas (fp8 escalado, int8 con rotación de convolución, GPTQ w4a8, nvfp4 AWQ) para reducir huella de memoria en GPUs de consumo, y el empleo de LoRAs apilados sobre un modelo base para especializar estilos y tareas (edición de foto, intercambio de cabeza, try-on virtual, vistas de prenda, carrusel de poses, intercambio de personaje en vídeo).

## Capacidades

- Generación de imagen texto-a-imagen mediante los workflows Lumen, Nocturne (18+) y Verdigris, con modelos de difusión y LoRAs de estilo.
- Edición de fotografía (workflow Palimpsest) apoyada en LoRAs de edición e identidad.
- Intercambio de cabeza (Visage) y sustitución de personaje en vídeo (Metamorph, Counterpart).
- Try-on virtual de prendas (Drape) y generación de vistas de prenda (Selvedge).
- Carrusel de poses (Parallax, Afterdark 18+).
- Escalado y mejora de imagen (Silvergrain) con SeedVR2 y VAE EMA.
- Generación de vídeo referencia-a-vídeo (Chimera) con modelo Minimax H3, VAE de vídeo y de audio, e interpolación de fotogramas RIFE v4.26.
- Creación de datasets de personaje (Axiom, Cadence, Contour, Filament, Kinetic, Volute) con LoRAs de raw, facesync y dermis.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling ni agentes: el repositorio no contiene un modelo de lenguaje conversacional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de ilustraciones para producción editorial: el workflow Lumen combina `krea2_turbo_fp8_scaled` con el text encoder `qwen3vl_4b_fp8_scaled` y el LoRA `seedraai_snapshot_v2` para producir imágenes consistentes en estilo; el uso de fp8 escalado reduce la VRAM necesaria frente al modelo en bf16.
- Edición fotográfica profesional: Palimpsest aplica `seedraai_vérité` sobre el mismo modelo base para retoques que preservan identidad; al reutilizar el mismo backbone que Lumen, permite alternar entre generación y edición sin recargar pesos.
- Comercio electrónico y moda virtual: Drape y Selvedge permiten probar prendas sobre modelos y generar vistas adicionales de la prenda; el repositorio aporta los LoRAs de estilo y el VAE de Wan 2.1 para coherencia de detalle.
- Creación de personajes consistentes para narrativa visual: los workflows Axiom, Cadence, Contour, Filament, Kinetic y Volute usan `seedraai_raw_v2` y `seedraai_facesync_k2` para construir datasets de personaje reutilizables en otras generaciones.
- Producción de vídeo con referencia: Chimera emplea `Minimax-h3_Singularity_ref2va_v2_int8`, el text encoder `qwen3vl_32b_minimax_h3_nvfp4_awq` y RIFE v4.26 para generar clips a partir de una imagen de referencia, con VAE de audio y vídeo separados.
- Sustitución de personaje en material audiovisual: Metamorph aplica `h3_character_swap_v1.5` sobre el mismo modelo base de vídeo para reemplazar la identidad del sujeto manteniendo movimiento y escena.
- Restauración y reescalado de archivo fotográfico: Silvergrain usa `seedvr2_ema_3b_fp8_e4m3fn` y `ema_vae_fp16` para ampliar imágenes con detalle fino.
- Prototipado de carruseles de pose para redes sociales: Parallax y Afterdark generan variaciones de pose a partir de una sola referencia usando `krea2_identity_edit_v2_r128` y los LoRAs de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. El repositorio pesa 183,0 GB, pero cada workflow carga solo un subconjunto. Los ficheros en fp8 o int8 reducen la huella frente a bf16; el text encoder `qwen3vl_32b_minimax_h3_nvfp4_awq` y el modelo de vídeo Minimax H3 int8 son los componentes más exigentes y, por su tamaño, apuntan a GPUs de 24 GB o superiores en configuraciones cuantizadas.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tipo de cuantizaciones (fp8 escalado, int8 convrot, nvfp4 AWQ) el conjunto está pensado para GPUs con soporte de fp8 e int8, como las series RTX 40/50, A100, H100 y L40S.
- Cabe en GPU de consumo: los workflows de imagen con `krea2_turbo_fp8_scaled` y `qwen3vl_4b_fp8_scaled` son los candidatos más ligeros; los de vídeo con Minimax H3 y text encoder de 32B requieren GPUs de gama alta o cuantización agresiva.
- Opciones de despliegue: ComfyUI (requisito del autor); los ficheros se colocan en `ComfyUI/models/` respetando la estructura de carpetas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | SEEDRAAI Beige Models | Repositorio oficial de ComfyUI (Comfy-Org) | Repositorio de un modelo base individual (p. ej. Krea2) |
|---|---|---|---|
| Tipo | Agregador de pesos para workflows | Agregador de pesos oficiales | Pesos de un único modelo |
| Tamano | 183,0 GB | no disponible | no disponible |
| Contenido | Difusión, text encoders, VAE, LoRAs, CLIP vision, interpolación | Difusión, text encoders, VAE | Un modelo y sus variantes |
| Licencia | mixed (other) | según fichero | según modelo |
| Mantenimiento | Autor comunitario (SEEDRAAI) | Organización oficial | Autor original del modelo |
| Disponibilidad | Hugging Face, 0 descargas | Hugging Face | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros comparables para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por SEEDRAAI: el autor declara explícitamente que no reclama autoría y que cada fichero conserva su licencia original. La licencia "mixed" obliga a revisar fichero por fichero antes de uso comercial.
- Varios workflows están marcados como 18+ (Nocturne, Afterdark), lo que implica restricciones de uso y de distribución según jurisdicción.
- Algunos ficheros necesarios para los workflows no están en el repositorio y se referencian fuera (por ejemplo `4x_foolhardy_Remacri.pth`, `krea2_general_edit_v2_r128.safetensors`, `qwen_image_2.1_*`, `Krea2_TextFusion_Refusal_Reduction.safetensors`), por lo que la instalación no es autocontenida.
- Los nombres de fichero han sido renombrados por el autor para sus workflows; esto puede dificultar la trazabilidad hacia el modelo original y la verificación de licencias.
- No hay información sobre sesgos, alucinación, idiomas ni contexto, al no tratarse de un modelo de lenguaje.
- El tamaño total de 183,0 GB exige espacio en disco considerable y descargas selectivas por workflow.
- No se documentan requisitos mínimos de hardware ni tiempos de inferencia, lo que complica la planificación en producción.
- La fecha de creación (noviembre de 2026) y la ausencia de descargas en el momento de la consulta indican un repositorio reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SEEDRAAI/SEEDRAAI-Beige-Models
- Workflows y nodos: https://seedraai.com/atlas/
- Comunidad y ayuda (Discord): https://discord.gg/Wg8TpZSBeZ
