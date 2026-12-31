# renxiaojiang2008/MiniMax-H3-MaoPaJia

## Resumen

MaoPaJia-H3 es un checkpoint de generación de vídeo con audio sincronizado construido sobre la arquitectura MiniMax-H3 en su variante híbrida Ref2VA / FL2VA. Lo publica el usuario renxiaojiang2008 en Hugging Face y combina la fidelidad visual y la estética cinematográfica de la variante comunitaria Singularity V3 con una reconstrucción específica para la preservación de audio, orientada a claridad de voz nativa en chino e inglés, sincronización labial precisa y consistencia de voz entre múltiples referencias.

El modelo mantiene el condicionamiento multimodal nativo de MiniMax-H3: referencias de múltiples imágenes, vídeo de referencia para movimiento y encuadre, audio de referencia de voz y control de primer y último fotograma. Se distribuye en dos precisiones dentro de un único archivo safetensors: BF16 a plena precisión (40,23 GB, recomendado para 24 GB o más de VRAM) e INT8 ConvRot (20,97 GB, para 8-16 GB de VRAM), con VAEs de vídeo y audio separados y un LoRA opcional de aceleración para ComfyUI.

Es relevante ahora porque cubre un hueco poco atendido en la generación abierta de vídeo: la producción conjunta de plano, voz y ambiente sincronizados con control fino de referencias, algo que la mayoría de los modelos texto-a-vídeo no abordan de forma nativa. El repositorio completo ocupa 61,2 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMax-H3, variante híbrida Ref2VA / FL2VA (generación de vídeo con audio sincronizado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (plena precisión, 40,23 GB) e INT8 ConvRot (20,97 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint único) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura oficial MiniMax-H3 en configuración Ref2VA / FL2VA, que combina condicionamiento por referencias visuales (Ref2VA) con control de primer y último fotograma (FL2VA). Sobre esa base, MaoPaJia-H3 incorpora las características de calidad visual de Singularity V3 y añade una reconstrucción independiente para la preservación de audio, con el objetivo de mantener claridad de voz nativa, sincronización labial y fidelidad de voz entre referencias múltiples. También añade soporte de cuantización INT8 ConvRot, lo que permite ejecutar el modelo en GPUs de 8 GB.

El pipeline completo incluye un codificador de texto Qwen3-VL de 32B, un VAE de vídeo (en variantes FP16 e INT8 ConvRot), un VAE de audio en FP32, un LoRA opcional de aceleración (pika_h3_flex_ref2va_comfy_bf16) para inferencia en pocos pasos y un upscaler latente 3D opcional de 2x. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) y a partir de imagen (image-to-video).
- Generación conjunta de vídeo y audio sincronizado, con voz nativa en chino e inglés, efectos de sonido y ambiente.
- Sincronización labial precisa y consistencia de voz entre múltiples referencias de audio.
- Condicionamiento multimodal: múltiples imágenes de referencia, vídeo de referencia para movimiento y encuadre, audio de referencia de voz y control de primer y último fotograma.
- Salida a 24 fps con resolución base de 960x544 en 16:9 (1920x1088 tras upscale 2x) y 544x960 en 9:16.
- Aceleración mediante LoRA de pocos pasos (sampler lcm o pika_6, 6-8 pasos) y upscale latente 3D nativo de 2x.
- Integración con ComfyUI mediante carpetas de modelos y ajustes de presupuesto de VRAM documentados.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo de generación audiovisual.

## Casos de uso

- Producción de diálogos cinematográficos con audio nativo: el modelo genera plano y voz sincronizada en una sola pasada, con control de primer y último fotograma, adecuado para escenas de dos o tres personajes en chino o inglés.
- Doblaje y localización de voz: usando audio de referencia de voz y el control multi-referencia, se puede mantener una identidad de voz consistente entre tomas para doblar contenido en en o zh.
- Previsualización rápida de escenas: con el LoRA de aceleración y 6 pasos en sampler pika_6 o lcm, se obtienen previews a 24 fps en GPUs de 8-16 GB antes de lanzar la generación final en BF16.
- Creación de contenido para redes en formato vertical: la resolución base 544x960 en 9:16 con upscale 2x a 1088x1920 encaja en flujos de producción para plataformas de vídeo corto.
- Animación de imágenes fijas con movimiento de referencia: combinando image-to-video con vídeo de referencia para movimiento y encuadre, se animan ilustraciones o renders manteniendo la composición deseada.
- Efectos visuales y escenas de acción: el demo destacado de duelo de espadas xianxia a 2,5K y 15 s con VFX de tormenta muestra la estabilidad de movimiento y la estética cinematográfica en planos complejos.
- Integración en pipelines de ComfyUI para estudios pequeños: el despliegue documentado con carpetas de modelos, VAEs separados y presupuestos de VRAM (auto, 12gb, 6gb/8gb) permite montar un flujo local en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB o más para el checkpoint BF16 (40,23 GB en disco); 8-16 GB para el checkpoint INT8 ConvRot (20,97 GB en disco).
- GPU recomendadas: no se especifican modelos concretos; el autor indica únicamente rangos de VRAM (24 GB+, 16 GB, 8 GB).
- Cabe en GPU de consumo: sí, con el checkpoint INT8 ConvRot y el VAE de vídeo INT8 ConvRot en GPUs de 8-16 GB.
- Opciones de despliegue: ComfyUI, con estructura de carpetas documentada (diffusion_models, text_encoders, vae, loras, latent_upscale_models). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de presupuesto de VRAM documentados: auto para 24 GB+, 12gb para 16 GB, 6gb u 8gb para 8 GB.
- Latencia y throughput: no disponibles. Se documentan 8 pasos totales con sampler lcm y scheduler simple para calidad alta, y 6 pasos con pika_6 o lcm para preview rápida, pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaoPaJia-H3 | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face y ModelScope |
| MiniMax-H3 (base Ref2VA / FL2VA) | no disponible | no disponible | no disponible | no disponible | arquitectura oficial citada como base |
| Singularity V3 | no disponible | no disponible | no disponible | no disponible | variante comunitaria citada como fuente de calidad visual |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento cuantitativo frente a otros modelos de generación de vídeo no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación comunitaria amplia del checkpoint.
- Los idiomas soportados se limitan a inglés y chino; no se documenta soporte para otros idiomas en voz o texto.
- El modelo depende de un codificador de texto Qwen3-VL de 32B y de VAEs separados de vídeo y audio, lo que incrementa el espacio en disco y la complejidad del despliegue más allá del checkpoint principal.
- La generación de audio sincronizado y voz puede presentar artefactos o desincronización en escenas con múltiples hablantes o audio de referencia ambiguo; no se documentan métricas de calidad de audio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se construye sobre MiniMax-H3 y componentes comunitarios cuyos términos no se detallan en la información disponible; conviene verificar las condiciones de la arquitectura base antes de producción.
- Los ajustes de VRAM son orientativos y el propio autor advierte de bajar un nivel si se produce out-of-memory.
- No se documentan sesgos conocidos ni tasas de alucinación; en generación de vídeo el riesgo equivalente es la deriva de identidad o coherencia temporal en planos largos, no cuantificada aquí.

## Enlaces

- Hugging Face: https://huggingface.co/renxiaojiang2008/MiniMax-H3-MaoPaJia
- ModelScope (espejo para China): https://modelscope.cn/models/renxiaojiang2008/MaoPaJia-H3
- Demos incluidos en el repositorio: demos/06_xianxia_duel.mp4, demos/01_modern_business.mp4, demos/02_ancient_court.mp4, demos/03_ancient_daily.mp4, demos/04_republican_noir.mp4, demos/05_youth_healing.mp4
- Verificación de integridad: SHA256SUMS.txt en el repositorio
