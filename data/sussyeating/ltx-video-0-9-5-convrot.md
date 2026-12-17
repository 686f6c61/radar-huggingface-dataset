# SUSSYEATING/LTX-Video-0.9.5-ConvRot

## Resumen

LTX-Video 0.9.5 ConvRot es una familia de checkpoints cuantizados en un solo archivo (single-file) del modelo de difusion LTX-Video 2B v0.9.5 de Lightricks, publicados por el usuario SUSSYEATING. El modelo base es un transformer de difusion (DiT) de 2.000 millones de parametros para generacion de video a partir de texto (text-to-video), a partir de imagen (image-to-video) e interpolacion de fotogramas clave (keyframe interpolation). Esta variante aplica cuantizacion ConvRot en tres niveles: INT8, INT6 e INT4.

La relevancia de esta publicacion radica en que reduce el peso del checkpoint de 6,34 GB (BF16) a 4,46 GB (INT8), 4,11 GB (INT6) o 3,64 GB (INT4), es decir, entre un 29,6 % y un 42,5 % menos, manteniendo el VAE 3D de video en BF16 original. Los checkpoints estan disenados como drop-in nativo para ComfyUI, ejecutandose sobre los kernels CUDA de `comfy-kitchen` sin nodos personalizados, lo que facilita su despliegue en GPUs de consumo y profesionales con VRAM limitada.

El modelo esta orientado a desarrolladores y creadores que generan video con ComfyUI y necesitan un equilibrio entre calidad visual, velocidad de inferencia y huella de memoria. La cuantizacion INT8 e INT6 conservan alta fidelidad respecto al BF16, mientras que INT4 introduce degradacion notable (SSIM medio de 0,82 frente a 0,98 en INT8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) 2B con VAE 3D de video; cuantizacion ConvRot en 280/280 capas lineales de bloques transformer |
| Parametros totales | 2.000 millones (modelo base LTX-Video 2B v0.9.5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); `convrot_groupsize=256` |
| Idiomas soportados | no disponible |
| Licencia | LTX Video 2B 0.9.5 Open RAIL-M (derivado, con restricciones de uso en Attachment A) |
| Formato de pesos | safetensors single-file para ComfyUI (`ComfyUI/models/checkpoints/`) |
| Tamano del checkpoint | 4,46 GB (INT8), 4,11 GB (INT6), 3,64 GB (INT4) frente a 6,34 GB BF16 |
| Repositorio | 12,2 GB (incluye los tres tiers y comparativas) |
| Modelo base | Lightricks/LTX-Video (`ltx-video-2b-v0.9.5.safetensors`) |
| Fecha de publicacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo base LTX-Video 2B v0.9.5 es un transformer de difusion (DiT) de 2.000 millones de parametros que genera video mediante un proceso de denoising iterativo, acompanado de un VAE 3D de video que codifica y decodifica fotogramas. La variante ConvRot no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre las 280 capas lineales de los bloques transformer del DiT, manteniendo el VAE 3D en BF16 original para preservar la calidad de reconstruccion visual.

La cuantizacion ConvRot emplea un tamano de grupo de 256 (`convrot_groupsize=256`) y garantiza un unico ancho de bit estricto en las 280/280 capas lineales, sin capas de fallback de precision mixta. Los kernels de ejecucion son los de `comfy-kitchen` en CUDA, lo que permite ejecucion nativa dentro de ComfyUI sin nodos personalizados. No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo tecnicas de RLHF o DPO, ya que esa informacion no esta incluida en la model card proporcionada.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en orientacion horizontal (768x512) y vertical (512x768).
- Generacion de video a partir de una imagen (image-to-video).
- Interpolacion de fotogramas clave de inicio y fin (start+end keyframe interpolation).
- Ejecucion nativa en ComfyUI con el flujo estandar de LTX-Video, usando el nodo `Load Checkpoint` (ComfyUI >= v0.45.0) y un codificador de texto `t5xxl` cargado con `Load CLIP` tipo `ltxv`.
- Tres niveles de cuantizacion seleccionables segun el compromiso calidad/VRAM deseado (INT8, INT6, INT4).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento, al tratarse de un modelo de generacion de video y no de un LLM.

## Casos de uso

- Generacion de clips de video para redes sociales en formato vertical: el modelo produce videos de 49 fotogramas a 512x768 a partir de un prompt de texto, adecuado para contenido de formato movil sin necesidad de pipelines adicionales.
- Prototipado rapido de storyboards: con image-to-video, un equipo de produccion puede convertir ilustraciones o fotogramas clave en clips animados para validar secuencias antes de la produccion final.
- Interpolacion de transiciones entre fotogramas clave: la capacidad de keyframe interpolation permite generar el movimiento intermedio entre una imagen inicial y una final, util para animaciones de producto o transiciones en edicion.
- Despliegue en GPUs de consumo con VRAM limitada: los tiers INT6 (8,64 GB de pico) e INT4 (8,16 GB de pico) permiten ejecutar el modelo en tarjetas de 12-16 GB, ampliando el acceso frente al BF16 (10,96 GB de pico).
- Integracion en flujos de trabajo de ComfyUI existentes: al ser un single-file drop-in con `Load Checkpoint`, se sustituye el checkpoint BF16 por el cuantizado sin modificar el grafo, lo que simplifica la adopcion en estudios con pipelines ya montados.
- Generacion de video en entornos con restricciones de almacenamiento o ancho de banda: el tier INT4 reduce el peso a 3,64 GB, util para distribuir el modelo en equipos con disco limitado o para descargas mas rapidas.
- Evaluacion comparativa de calidad de cuantizacion: los tres tiers publicados junto con las metricas permiten a investigadores medir el impacto de la cuantizacion ConvRot en tareas de generacion de video.

## Benchmarks y rendimiento

Evaluacion realizada en NVIDIA L4 24 GB sobre 5 videos no vistos de 49 fotogramas (65 fotogramas puntuados): 3 T2V (horizontal y vertical), 1 I2V y 1 interpolacion de fotogramas clave. Referencia: BF16 sin cuantizar (`ltx-video-2b-v0.9.5.safetensors`).

| Tier | Cosine medio / min | SSIM medio / min | PSNR medio / min (dB) | LPIPS medio / max | Tiempo medio/video | VRAM pico |
|---|---|---|---|---|---|---|
| BF16 baseline | referencia | referencia | referencia | referencia | 18,92 s | 10,96 GB |
| INT8 ConvRot | 0,99918 / 0,99468 | 0,98339 / 0,93036 | 37,66 / 25,47 | 0,0156 / 0,1065 | 14,30 s (-24 %) | 8,99 GB |
| INT6 ConvRot | 0,99824 / 0,99135 | 0,96962 / 0,84786 | 34,43 / 23,85 | 0,0274 / 0,1574 | 14,09 s (-26 %) | 8,64 GB |
| INT4 ConvRot | 0,98494 / 0,95758 | 0,81975 / 0,46842 | 23,45 / 18,15 | 0,1423 / 0,3915 | 13,34 s (-29 %) | 8,16 GB |

Los datos muestran que INT8 e INT6 mantienen alta fidelidad (SSIM medio de 0,983 y 0,970) con reducciones de tiempo del 24-26 % y de VRAM pico de aproximadamente 2 GB. INT4 reduce mas el peso y el tiempo (-29 %) pero degrada notablemente la similitud estructural (SSIM minimo de 0,468) y la distancia perceptual (LPIPS medio de 0,1423).

## Requisitos de hardware

- VRAM pico medida en NVIDIA L4 24 GB: 10,96 GB (BF16), 8,99 GB (INT8), 8,64 GB (INT6), 8,16 GB (INT4).
- GPU recomendadas: NVIDIA L4 24 GB (entorno de la evaluacion), A100, H100 para produccion; RTX 4090 (24 GB) cabe con holgura en los tres tiers.
- GPUs de consumo: los tiers INT6 e INT4 (8,2-8,6 GB de pico) caben en tarjetas de 12 GB o superiores; INT8 requiere al menos 10-12 GB reales considerando overhead del sistema.
- Opciones de despliegue: ComfyUI >= v0.45.0 con CUDA y `comfy-kitchen` (requisito para los kernels ConvRot); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: tiempo medio por video de 49 fotogramas a 30 pasos en L4: 18,92 s (BF16), 14,30 s (INT8), 14,09 s (INT6), 13,34 s (INT4).
- Codificador de texto: se requiere `t5xxl` externo (no incluido en el checkpoint).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LTX-Video 2B v0.9.5 BF16 (base) | 2B | 768x512 / 512x768, 49 fotogramas | safetensors | LTX Video Open RAIL-M | Referencia de calidad; 6,34 GB; 10,96 GB VRAM pico |
| LTX-Video 0.9.5 ConvRot INT8 | 2B | igual que base | safetensors single-file | LTX Video Open RAIL-M (derivado) | 4,46 GB; SSIM 0,983; -24 % tiempo |
| LTX-Video 0.9.5 ConvRot INT6 | 2B | igual que base | safetensors single-file | LTX Video Open RAIL-M (derivado) | 4,11 GB; SSIM 0,970; -26 % tiempo |
| LTX-Video 0.9.5 ConvRot INT4 | 2B | igual que base | safetensors single-file | LTX Video Open RAIL-M (derivado) | 3,64 GB; SSIM 0,820; -29 % tiempo |

No se dispone en la informacion proporcionada de datos sobre otros modelos de generacion de video comparables (por ejemplo, de otros autores o familias) con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada significativamente la calidad visual: SSIM minimo de 0,468 y LPIPS maximo de 0,3915, con PSNR minimo de 18,15 dB; no es recomendable para produccion donde la fidelidad visual sea critica.
- La cuantizacion es post-entrenamiento; no se ha reentrenado ni ajustado el modelo, por lo que los sesgos del modelo base LTX-Video persisten.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion de video, no cuantificados en la model card.
- La licencia es Open RAIL-M con restricciones de uso definidas en el Attachment A de `LICENSE.md`; cualquier redistribucion debe acompanar `LICENSE.md` y `NOTICE`, y los usuarios quedan obligados por las restricciones de uso.
- El modelo requiere ComfyUI >= v0.45.0 con CUDA y `comfy-kitchen`; no funciona en entornos sin esos kernels.
- Requiere un codificador de texto `t5xxl` externo no incluido en el repositorio.
- No se documentan idiomas soportados ni longitud de contexto, al no aplicar en el sentido habitual de un LLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en 2026-12-17; se trata de una publicacion muy reciente sin validacion comunitaria extensa.
- El autor es un usuario individual (SUSSYEATING), no el desarrollador original (Lightricks); conviene verificar la integridad de los archivos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/LTX-Video-0.9.5-ConvRot
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia (en el repo): `LICENSE.md`
- Atribucion y modificaciones (en el repo): `NOTICE`
- Informe de metricas (en el repo): `metrics/ltx_095_eval_summary.json`
- Comparativas visuales (en el repo): `comparisons/ltx095_eval_t2v_coastal_filmstrip.png`, `comparisons/ltx095_eval_t2v_neon_filmstrip.png`, `comparisons/ltx095_eval_t2v_portrait_lanterns_filmstrip.png`, `comparisons/ltx095_eval_i2v_lighthouse_filmstrip.png`, `comparisons/ltx095_eval_keyframe_balloon_filmstrip.png`
- Checkpoints: `ltx-video-2b-v0.9.5-int8-convrot.safetensors`, `ltx-video-2b-v0.9.5-int6-convrot.safetensors`, `ltx-video-2b-v0.9.5-int4-convrot.safetensors`
