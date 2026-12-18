# OrientLuna/MiniMini-H3-Ref2VA

## Resumen

MiniMini-H3-Ref2VA es una versión cuantizada y compactada del modelo MiniMax-H3 Ref2VA de MiniMaxAI, orientada a la generación multimodal de vídeo y audio a partir de referencias (reference-to-video-and-audio). Lo desarrolla el usuario OrientLuna como derivado comunitario del modelo base, y su propósito es hacer viable la inferencia de un modelo de generación de vídeo con audio sincronizado en GPUs de consumo de 16 GB, e incluso en configuraciones de 12 GB mediante un codificador de texto ligero alternativo.

El checkpoint ocupa 9,29 GiB en formato safetensors con cuantización SVDQuant de precisión mixta W3A8/W4A8 y ancho FFN completo de 14336 en los 50 bloques, lo que elimina los desajustes de forma que impedían aplicar LoRAs de la comunidad. Genera clips de 1024×576 píxeles con 124 fotogramas y audio estéreo a 32 kHz, e incluye compatibilidad con adaptadores de 4 pasos pi-H3 y flujos de trabajo de ComfyUI.

Su relevancia actual radica en que demuestra que la generación de vídeo con audio de alta fidelidad puede ejecutarse fuera de clústeres de datacenter, con un pipeline end-to-end que cabe en 12 GB de VRAM si se sustituye el codificador de texto de 32B por una alternativa ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de MiniMax-H3; DiT con UNET, VAE de vídeo y VAE de audio) |
| Parametros totales | no disponible (checkpoint cuantizado de 9,29 GiB; ancho FFN 14336 en 50 bloques) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (salida de 124 fotogramas a 1024×576) |
| Tipos de cuantizacion | SVDQuant con precisión mixta W3A8/W4A8 (formato full-width) |
| Idiomas soportados | no disponible (el prompt de ejemplo usa inglés; se menciona mandarín en las notas) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (`minimini-h3-ref2va-fullwidth-svdq-v1.1.safetensors`, 9,29 GiB) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de MiniMax-H3 Ref2VA, un sistema de generación de vídeo y audio condicionado por referencias multimodales (imágenes, vídeo y audio). La arquitectura subyacente combina un UNET/DiT de difusión con un VAE de vídeo y un VAE de audio, más un codificador de texto Qwen3-VL de 32B en la configuración por defecto. MiniMini-H3-Ref2VA aplica cuantización SVDQuant de precisión mixta W3A8/W4A8 manteniendo el ancho FFN completo de 14336 en los 50 bloques, lo que según la model card elimina los desajustes de forma FFN y permite aplicar LoRAs de la comunidad sin capas omitidas (`zero_skipped_lora: true`).

La versión v1.1 corrige la versión v1.0 podada (8,8 GiB, anchos [8960, 14336]) y reporta una reducción del 27,0 % en la deriva relativa L2 del audio frente a la base pre-destilación. El modelo es compatible con adaptadores de destilación de 4 pasos pi-H3 de Lakonik y con flujos de trabajo de ComfyUI mediante la extensión OrbitX2V. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generación de vídeo condicionada por referencias de imagen, vídeo y audio (reference-to-video-and-audio).
- Generación de audio sincronizado con el vídeo, incluyendo diálogo hablado con sincronización labial y paisajes sonoros ambientales.
- Salida de 1024×576 píxeles con 124 fotogramas y audio estéreo a 32 kHz.
- Soporte de múltiples referencias simultáneas: varias imágenes (`<Picture i>`), vídeo (`<Video k>`) y audio (`<Audio j>`) en un mismo prompt.
- Modo vídeo-a-vídeo con referencia (`--ref-video`) y audio de referencia (`--ref-audio`), con alineación a rejilla de fotogramas (17k+5), normalización de rotación y sincronización exacta de duración de audio.
- Compatibilidad con adaptadores LoRA de la comunidad y con destilación de 4 pasos pi-H3.
- Control de diálogo mediante comillas en el prompt para activar condicionamiento de habla; omisión del diálogo para generar solo ambiente sonoro.
- Capacidad multilingüe: el prompt de ejemplo está en inglés; las notas mencionan que el codificador de 32B es preferible para habla en mandarín nítida.

## Casos de uso

- Generación de vídeo publicitario con personajes consistentes: usando varias imágenes de referencia (`<Picture 1>`, `<Picture 2>`), el modelo mantiene la identidad del personaje y la escena entre planos, algo útil para campañas donde se necesita coherencia visual sin rodaje.
- Creación de clips con diálogo y sincronización labial: el modelo genera habla con lip sync a partir de una línea entrecomillada en el prompt, adecuado para prototipos de escenas dramatizadas o vídeos explicativos.
- Vídeo-a-vídeo con transferencia de estilo o reanclaje de referencia: la opción `--ref-video` permite reescribir un vídeo existente manteniendo la estructura de movimiento, útil para postproducción y edición asistida.
- Generación de paisajes sonoros y efectos para vídeo: omitiendo el diálogo y describiendo el ambiente, se obtiene audio ambiental sincronizado con la imagen, aplicable a contenido de stock o fondos para redes sociales.
- Prototipado rápido en ComfyUI: los flujos `workflow_comfyui_16g.json` y `workflow_comfyui_12g_platos_key.json` permiten a estudios pequeños iterar sobre ideas visuales en GPUs de consumo sin infraestructura de datacenter.
- Investigación en generación multimodal condicionada: el checkpoint sirve como banco de pruebas reproducible para estudiar cuantización SVDQuant, destilación de pasos y compatibilidad de LoRAs en modelos de difusión de vídeo.
- Automatización de contenido para e-commerce: a partir de imágenes de producto y una descripción de escena, se generan clips cortos con audio de presentación, reduciendo el coste de producción de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta métricas internas de fidelidad: reducción del 27,0 % en la deriva relativa L2 del audio frente a la base pre-destilación, `zero_skipped_lora: true` y 0 capas omitidas en LoRAs de la comunidad y pi-H3.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB para el pipeline completo con el codificador de texto de 32B; 12 GB si se sustituye por el codificador ligero Plato's Key (`Alissonerdx/TE-PK-Minimax-H3` con Qwen3.5-9B INT8 o 2B).
- GPU recomendadas: NVIDIA con soporte CUDA; el checkpoint está pensado para GPUs de consumo de 16 GB (por ejemplo, RTX 4080/4090/5080) y, con el flujo de 12 GB, para GPUs de 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070).
- Cabe en GPU de consumo: sí, en 16 GB de forma nativa y en 12 GB con el codificador ligero y al menos 24 GB de RAM de sistema.
- Opciones de despliegue: ComfyUI con la extensión `OrientLuna/ComfyUI-OrbitX2V` (>= 0.5.2, recomendado >= 0.5.5), CLI `orbit-x2v` (>= 0.5.2), y `comfy-kitchen >= 0.2.42`. No es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.
- Latencia y throughput estimados: no disponible. La model card menciona compatibilidad con destilación de 4 pasos pi-H3, que reduce el número de pasos de muestreo, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Ref2VA v1.1 | no disponible (9,29 GiB) | 124 fotogramas a 1024×576, audio 32 kHz | SVDQuant W3A8/W4A8 | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| MiniMax-H3 Ref2VA (base) | no disponible | no disponible | no disponible | minimax-h3-community-license-agreement | MiniMaxAI/MiniMax-H3 |
| MiniMini-H3-Ref2VA v1.0 (podado) | no disponible (8,8 GiB) | 124 fotogramas a 1024×576 | SVDQuant, anchos [8960, 14336] | minimax-h3-community-license-agreement | Versión anterior del mismo repo |

No se dispone de datos de benchmarks ni de otros modelos comparables de generación de vídeo con audio en la información proporcionada.

## Limitaciones y advertencias

- Requiere un runtime específico: no funciona con el nodo estándar `Load Diffusion Model` de ComfyUI; es obligatorio usar `OrientLuna/ComfyUI-OrbitX2V` o `OrientLuna/OrbitX2V` en versión >= 0.5.2 (recomendado >= 0.5.5).
- Dependencia de `comfy-kitchen >= 0.2.42` y de una versión reciente de ComfyUI con soporte `w3a8_int8`.
- La licencia `minimax-h3-community-license-agreement` es de tipo "other" y no es una licencia open source estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- El modo de 12 GB requiere sustituir el codificador de texto de 32B por Plato's Key, lo que según la model card es adecuado para visuales, efectos de sonido e inglés, pero se recomienda el codificador de 32B para habla en mandarín nítida.
- El modo de 12 GB exige al menos 24 GB de RAM de sistema.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles de forma explícita; el prompt de ejemplo está en inglés y se menciona mandarín.
- Los flujos de trabajo y el formato de pesos son específicos de la versión v1.1; mezclar checkpoints de v1.0 y v1.1 puede provocar desajustes de forma.
- La fecha de creación del repositorio (2026-12-04) y la actualización (2026-12-15) indican un proyecto muy reciente, con 8 likes y 1555 descargas en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Ref2VA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Extensión ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Motor OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Codificador ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelos complementarios: https://huggingface.co/Comfy-Org/MiniMax-H3
- Notas de versión: RELEASE_NOTES.md (en el repositorio de Hugging Face)
- README en chino: README_zh.md (en el repositorio de Hugging Face)
