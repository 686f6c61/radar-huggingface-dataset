# SUSSYEATING/LTX-Video-0.9.5-ConvRot

## Resumen

LTX-Video 0.9.5 ConvRot es un conjunto de checkpoints cuantizados del modelo de generación de vídeo LTX-Video 2B v0.9.5 de Lightricks, publicados por el usuario SUSSYEATING en un formato single-file compatible de forma nativa con ComfyUI. El modelo base es un DiT (Diffusion Transformer) de 2 000 millones de parámetros para text-to-video, image-to-video e interpolación de keyframes, con un VAE 3D de vídeo independiente.

La relevancia de esta variante reside en la cuantización ConvRot, que reduce el peso de los ficheros de los 6,34 GB del BF16 original a 4,46 GB (INT8), 4,11 GB (INT6) y 3,64 GB (INT4), con una pérdida de calidad medida por SSIM, PSNR y LPIPS frente al baseline BF16. Las tres variantes mantienen un ancho de bit único en las 280 capas lineales de los bloques transformer del DiT (`convrot_groupsize=256`), sin capas de fallback de precisión mixta, y se ejecutan mediante los kernels CUDA de `comfy-kitchen` sin nodos personalizados.

Cada checkpoint empaqueta el DiT cuantizado junto al VAE 3D de vídeo en BF16 original, de modo que puede cargarse con `Load Checkpoint` en ComfyUI (versión v0.45.0 o superior) usando el codificador de texto `t5xxl` existente con tipo `ltxv`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para vídeo + VAE 3D de vídeo separado |
| Parametros totales | 2B (modelo base `LTX-Video 2B v0.9.5`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), ConvRot con `groupsize=256` |
| Idiomas soportados | no disponible |
| Licencia | LTX Video 2B 0.9.5 Open RAIL-M (`ltx-video-open-rail-m`) |
| Formato de pesos | safetensors single-file (diffusion-single-file) |

Tamaños de fichero frente al BF16 de 6,34 GB:

| Nivel | Fichero | Tamano | Reduccion |
|---|---|---|---|
| INT8 ConvRot | `ltx-video-2b-v0.9.5-int8-convrot.safetensors` | 4,46 GB | -29,6 % |
| INT6 ConvRot | `ltx-video-2b-v0.9.5-int6-convrot.safetensors` | 4,11 GB | -35,1 % |
| INT4 ConvRot | `ltx-video-2b-v0.9.5-int4-convrot.safetensors` | 3,64 GB | -42,5 % |

## Arquitectura y entrenamiento

El modelo base es LTX-Video 2B v0.9.5 de Lightricks, un difusión transformer con un bloque de atención espaciotemporal y un VAE 3D de vídeo. Esta variante no reentrena el modelo: aplica cuantización ConvRot a las 280 capas lineales de los bloques transformer del DiT, con un tamaño de grupo de 256, y mantiene el VAE 3D en BF16 original. Cada nivel (INT8, INT6, INT4) es estrictamente de un único ancho de bit en las 280 capas, sin capas mixtas de respaldo.

Los pesos se han empaquetado como ficheros single-file que ejecutan de forma nativa sobre los kernels CUDA de `comfy-kitchen`, sin requerir nodos personalizados en ComfyUI. El pipeline declarado es `image-to-video`, aunque la model card documenta también text-to-video e interpolación de keyframes inicio+fin.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento del modelo base original, el número de tokens, la composición de los datos ni el uso de RLHF/DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo (T2V) en resoluciones de paisaje 768×512 y retrato 512×768.
- Generación de vídeo imagen-a-vídeo (I2V).
- Interpolación de keyframes de inicio y fin para generar transiciones entre dos imágenes.
- Cuantización nativa en INT8, INT6 e INT4 sin nodos personalizados en ComfyUI.
- Uso directo con el flujo estándar de LTX-Video en ComfyUI mediante `Load Checkpoint` y el codificador `t5xxl` con tipo `ltxv`.
- Ejecución sobre kernels CUDA de `comfy-kitchen` en ComfyUI v0.45.0 o superior.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento ampliado (thinking mode); se trata de un modelo de difusión de vídeo.

## Casos de uso

- Generación de vídeo publicitario para redes en orientación vertical: T2V a 512×768 con 49 fotogramas (unos 2 segundos a 24 fps) partiendo de un prompt describiendo el producto y la atmósfera, útil para prototipado de piezas a bajo coste de cómputo con el checkpoint INT6 (4,11 GB).
- Animación de fotografías de producto para catálogo de comercio electrónico: I2V a partir de una imagen fija de producto para producir un clip corto de rotación o movimiento de cámara, adecuado porque el checkpoint INT8 mantiene SSIM medio de 0,983 frente al BF16.
- Transiciones entre planos en montaje: interpolación de keyframes de inicio y fin para generar el movimiento intermedio entre dos fotogramas vecinos, útil en previsualización de ediciones antes de renderizado final.
- Storyboarding y previsualización de anuncios: generación rápida de escenas a 30 pasos de muestreo con latencia por vídeo de 14,30 s en INT8 y 13,34 s en INT4 sobre NVIDIA L4 de 24 GB, que permite iterar prompts en minutos.
- Tests automatizados de pipelines de generación de vídeo en CI: el checkpoint INT8 sirve para comparar SSIM/PSNR/LPIPS frente a referencias y detectar regresiones en kernels o versiones de ComfyUI con VRAM pico de 8,99 GB.
- Despliegue en GPUs de consumo o en portátil con GPU de 12 GB: la variante INT6 (8,64 GB de VRAM pico en el benchmark) cabe en RTX 3060 12 GB o RTX 4070, reduciendo el coste frente a servidores de clase A100/H100.
- Generación de fundidos y transiciones para edición de vídeo en local en equipos con RTX 4090: los tres checkpoints caben en 16 GB o más y permiten T2V o I2V a 768×512 sin superar 11 GB de VRAM según el benchmark del autor.

## Benchmarks y rendimiento

Evaluación publicada por el autor en una NVIDIA L4 de 24 GB, sobre 5 vídeos de 49 fotogramas no vistos (65 fotogramas puntuados: 3 T2V entre paisaje y retrato, 1 I2V y 1 de interpolación de keyframes inicio+fin), frente al baseline BF16 (`ltx-video-2b-v0.9.5.safetensors`):

| Nivel | Cosine medio / min | SSIM medio / min | PSNR medio / min | LPIPS medio / max | Tiempo medio/vídeo | VRAM pico |
|---|---|---|---|---|---|---|
| BF16 baseline | ref. | ref. | ref. | ref. | 18,92 s | 10,96 GB |
| INT8 ConvRot | 0,99918 / 0,99468 | 0,98339 / 0,93036 | 37,66 / 25,47 dB | 0,0156 / 0,1065 | 14,30 s (-24 %) | 8,99 GB |
| INT6 ConvRot | 0,99824 / 0,99135 | 0,96962 / 0,84786 | 34,43 / 23,85 dB | 0,0274 / 0,1574 | 14,09 s (-26 %) | 8,64 GB |
| INT4 ConvRot | 0,98494 / 0,95758 | 0,81975 / 0,46842 | 23,45 / 18,15 dB | 0,1423 / 0,3915 | 13,34 s (-29 %) | 8,16 GB |

No se han publicado resultados de benchmarks de calidad de vídeo (VBench, FVD, etc.) ni métricas del modelo base original en la información disponible.

## Requisitos de hardware

- VRAM pico medida por el autor sobre NVIDIA L4 de 24 GB: 8,99 GB en INT8, 8,64 GB en INT6 y 8,16 GB en INT4, para 49 fotogramas a 768×512 y 30 pasos de muestreo.
- GPUs recomendadas por rango: NVIDIA L4 o RTX 4070/4070 Ti (12-16 GB) para INT8 e INT6; RTX 3060 12 GB o RTX 4060 Ti 16 GB para INT4 con margen.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4070 Ti y RTX 4090, siempre que se disponga del codificador `t5xxl` cargado (no se especifica su VRAM adicional en la información disponible).
- Despliegue: ComfyUI >= v0.45.0 con kernels CUDA de `comfy-kitchen`; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, ya que es un modelo de difusión de vídeo y no un LLM.
- Latencia: 14,30 s/vídeo en INT8, 14,09 s en INT6 y 13,34 s en INT4, frente a 18,92 s en BF16, sobre NVIDIA L4 24 GB con 49 fotogramas y 30 pasos.
- Memoria en disco: 3,64 GB (INT4), 4,11 GB (INT6) o 4,46 GB (INT8) por checkpoint, más el codificador de texto `t5xxl` que no se cuantiza aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Formato | Cuantizacion |
|---|---|---|---|---|---|
| LTX-Video 0.9.5 ConvRot (este) | 2B DiT | 49 fotogramas evaluados | LTX Video Open RAIL-M | single-file safetensors | INT8 / INT6 / INT4 |
| Lightricks/LTX-Video 2B v0.9.5 (base) | 2B DiT | 49 fotogramas evaluados | LTX Video Open RAIL-M | safetensors | BF16 |
| Otros modelos de vídeo abiertos (Wan 2.x, HunyuanVideo, CogVideoX) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

Nota: en la información disponible solo se documenta el modelo base de Lightricks como referencia directa. Las comparativas frente a otros modelos de generación de vídeo abiertos (Wan, HunyuanVideo, CogVideoX, Mochi) no figuran en la ficha del autor, por lo que se indican como no disponibles.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible; en INT4 el SSIM mínimo baja a 0,46842 y el LPIPS máximo sube a 0,3915 frente al BF16, por lo que INT4 puede mostrar artefactos visibles en escenas con movimiento rápido o texturas detalladas.
- No hay métricas de fidelidad lingüística ni de seguimiento de prompt (CLIP score, VBench) publicadas en la información disponible; el Cosine, SSIM, PSNR y LPIPS del autor miden únicamente la fidelidad al baseline BF16, no la calidad absoluta del vídeo generado.
- La evaluación se hizo con una única GPU (NVIDIA L4), 5 vídeos y 65 fotogramas, y con un único conjunto de parámetros de muestreo (49 fotogramas, 30 pasos); el comportamiento en otros resoluciones, pasos o longitudes no está documentado.
- Licencia Open RAIL-M con Restricciones de Uso (Attachment A): el uso comercial está permitido con condiciones, pero el usuario debe revisar las restricciones de uso y reenviar `LICENSE.md` y `NOTICE` en cualquier redistribución.
- El modelo base procede de Lightricks; cualquier uso o redistribución de estos checkpoints arrastra las obligaciones del upstream `Lightricks/LTX-Video` (atribución y notas de modificación en `NOTICE`).
- Los checkpoints están pensados para ComfyUI v0.45.0 o superior con kernels CUDA de `comfy-kitchen`; no se garantiza su funcionamiento en otras interfaces o versiones anteriores.
- Los idiomas soportados no están documentados en la información disponible, por lo que el comportamiento multilingüe de los prompts no puede evaluarse a partir de la ficha.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos del modelo base en la información disponible; como modelo generativo de vídeo, existe el riesgo inherente de generar contenido no fiel al prompt o físicamente inconsistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/LTX-Video-0.9.5-ConvRot
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia (en el repositorio): `LICENSE.md` y `NOTICE`
- Como informes auxiliares: `metrics/ltx_095_eval_summary.json`, `comparisons/`, y `workflows/` (JSON y PNG de flujos T2V e I2V)
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
