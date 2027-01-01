# SUSSYEATING/LongCat-Image-Dev-ConvRot

## Resumen

LongCat-Image-Dev-ConvRot es un conjunto de checkpoints de difusion de un solo archivo cuantizados con el metodo ConvRot, derivados del modelo base meituan-longcat/LongCat-Image-Dev (un DiT bilingue EN/ZH de 6.2B de parametros entrenado en fase de mid-training). Lo publica el usuario SUSSYEATING en Hugging Face como archivos nativos de ComfyUI listos para colocar en `ComfyUI/models/diffusion_models/` y ejecutar directamente sobre los kernels CUDA de `comfy-kitchen`, sin nodos personalizados.

El modelo resuelve el problema del coste de VRAM y de tiempo de inferencia de los modelos de difusion grandes: ofrece tres niveles de cuantizacion estricta y uniforme por bit-width (INT8, INT6 e INT4) sobre las 160 capas lineales de los bloques transformer, con un `groupsize` de 256 y sin capas mixtas de reserva. Se mantienen en BF16 los embedders de entrada, texto y tiempo, la proyeccion final, las normalizaciones y los sesgos.

Es relevante ahora porque reduce el peso del checkpoint desde los 12.54 GB del BF16 hasta 6.32 GB (INT8), 5.15 GB (INT6) y 3.59 GB (INT4), con picos de VRAM en inferencia de 8.89, 7.71 y 6.14 GB respectivamente en una NVIDIA L4 de 24 GB, conservando el renderizado bilingue de texto en ingles y chino, el fotorrealismo, la generacion multi-aspecto (1024x1024, 1344x768, 768x1344) y las capacidades de image-to-image. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con arquitectura LongCat-Image-Dev del modelo base |
| Parametros totales | 6.2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | BM16 (referencia del modelo base), INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); `convrot_groupsize=256`, 160/160 capas lineales cuantizadas |
| Idiomas soportados | en, zh (T2I bilingue con renderizado de texto en ambos idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors de un solo archivo para ComfyUI (`diffusion-single-file`) |

## Arquitectura y entrenamiento

LongCat-Image-Dev-ConvRot no es un modelo entrenado desde cero, sino una cuantizacion del checkpoint `longcat_image_dev_bf16.safetensors` (12.54 GB), un DiT bilingue EN/ZH de 6.2B de parametros de meituan-longcat/LongCat-Image-Dev en su fase de mid-training. La cuantizacion transforma las 160 capas lineales de los bloques transformer a un ancho de bit estricto (INT8, INT6 o INT4) de forma uniforme, sin capas mixtas de reserva; los embedders de entrada, texto y tiempo, la proyeccion final, las normalizaciones y los sesgos permanecen en BF16. El metodo se denomina ConvRot y emplea un `groupsize` de 256.

No se han publicado en la informacion disponible datos de composicion del dataset de entrenamiento, numero de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones adicionales como decodificacion especulativa o attention linear. El unico detalle tecnico de ejecucion documentado es la dependencia de los kernels CUDA de `comfy-kitchen` en ComfyUI (version mayor o igual a v0.48.0).

## Capacidades

- Generacion text-to-image (T2I) en resoluciones 1024x1024, 1344x768 y 768x1344.
- Generacion image-to-image (I2I), documentada con `denoise=0.65` sobre 1024x1024.
- Renderizado de tipografia a nivel de caracter en ingles (entre comillas `"..."` o `'...'`) y en chino (con comillas `“...”` o `‘...’`).
- Capacidad bilingue EN/ZH: el modelo reconoce y renderiza texto en ambos idiomas dentro de la imagen.
- Fotorrealismo, evaluado en casos como retratos, paisajes, escenas urbanas y bodegones.
- Generacion multi-aspecto (rectangulo ancho y poster vertical).
- Ejecucion nativa en ComfyUI con `Load Diffusion Model`, `Load CLIP` (encoder `qwen_2.5_vl_7b_fp8_scaled.safetensors`), `Load VAE` (`ae.safetensors`) y `CFGNorm` (`strength=1.0`).
- Sin soporte de tool calling, function calling, agentes ni capacidades multilingues mas alla de EN/ZH, al ser un modelo generativo de imagenes.
- Configuracion recomendada de muestreo: 30-50 pasos, `CFG=4.0`, `CFGNorm=1.0`, sampler `euler` y scheduler `simple`.

## Casos de uso

- Generacion de carteles y material grafico con tipografia controlada: el modelo renderiza texto entre comillas a nivel de caracter tanto en ingles como en chino, lo que permite incrustar titulares, nombres de local o llamadas a la accion directos en la imagen sin postproceso.
- Prototipado rapido de imagenes para diseno de producto: con resoluciones multi-aspecto (1024x1024, 1344x768 y 768x1344) se pueden generar formatos cuadrados, horizontales y verticales con el mismo checkpoint.
- Edicion de imagenes existentes con image-to-image: con `denoise=0.65` se transforma una imagen base (por ejemplo, convertir una foto en ilustracion de acuarela) conservando la composicion.
- Cuentas de contenido bilingue: para publicaciones que combinan texto en ingles y chino en la misma pieza, la cuantizacion INT8 mantiene una similitud estructural media de 0.9094 (SSIM) y un coseno medio de 0.99234 frente al BF16 de referencia.
- Despliegue en equipos con VRAM limitada: con el tier INT4 el pico de VRAM en inferencia es de 6.14 GB en una NVIDIA L4, lo que permite ejecutar generacion de imagenes en tarjetas de consumo con 8 GB o mas.
- Flujos automatizados de generacion por lotes en ComfyUI: los checkpoints son drop-in nativos y no requieren nodos personalizados, facilitando pipelines batch con `comfy-kitchen` en servidores CUDA.
- Comparativas de calidad/coste entre niveles de cuantizacion: el autor publica metricas (SSIM, PSNR, LPIPS, coseno, tiempo caliente, VRAM pico) sobre 10 casos no vistos bilingues (7 T2I cuadrados, 2 multi-aspecto y 1 I2I), utiles para decidir el tier segun requisitos.

## Benchmarks y rendimiento

Evaluacion del autor en NVIDIA L4 de 24 GB sobre 10 casos bilingues no vistos de T2I e I2I (7 prompts T2I 1024x1024 EN y ZH, 2 prompts multi-aspecto 1344x768 y 768x1344, y 1 prompt I2I 1024x1024 con `denoise=0.65`), a 30 pasos, `CFG=4.0`, `CFGNorm=1.0` y scheduler `euler`/`simple`, comparado contra el BF16 sin cuantizar:

| Tier | Coseno medio / min | SSIM medio / min | PSNR medio / I2I | LPIPS medio / I2I | Tiempo caliente medio | VRAM pico |
|---|---|---|---|---|---|---|
| BF16 (referencia) | ref | ref | ref | ref | 51.14 s | 15.02 GB |
| INT8 ConvRot | 0.99234 / 0.9612 | 0.9094 / 0.8095 | 27.32 dB / 40.12 dB | 0.0744 / 0.0031 | 35.25 s (-31%) | 8.89 GB |
| INT6 ConvRot | 0.99084 / 0.9763 | 0.8679 / 0.7512 | 24.52 dB / 33.97 dB | 0.1132 / 0.0092 | 36.48 s (-29%) | 7.71 GB |
| INT4 ConvRot | 0.97948 / 0.9247 | 0.7764 / 0.5292 | 21.74 dB / 31.04 dB | 0.1953 / 0.0222 | 36.34 s (-29%) | 6.14 GB |

Nota del autor: en el caso `e1_en_neon` (semilla 42), INT4 coloca el texto `"JAZZ CLUB OPEN LATE"` en una sola linea de neon limpia con una entrada de local debajo; en los otros 9 casos, INT4 promedia 0.98556 de coseno, 0.8039 de SSIM, 22.33 dB de PSNR y 0.1720 de LPIPS.

## Requisitos de hardware

- Tamanos de archivo por tier frente a los 12.54 GB del BF16: INT8 6.32 GB (-49.6%), INT6 5.15 GB (-58.9%), INT4 3.59 GB (-71.3%).
- VRAM pico medida sobre 10 casos: 8.89 GB (INT8), 7.71 GB (INT6), 6.14 GB (INT4); el BF16 sin cuantizar llega a 15.02 GB.
- GPU de referencia de la evaluacion: NVIDIA L4 con 24 GB. El autor no publica recomendaciones especificas de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: los tiers INT8 (8.89 GB), INT6 (7.71 GB) e INT4 (6.14 GB) caben en tarjetas con 8 GB o mas de VRAM segun los picos medidos, siempre con una GPU CUDA compatible con `comfy-kitchen`.
- Opciones de despliegue: ComfyUI version mayor o igual a v0.48.0 con kernel CUDA `comfy-kitchen`; sin nodos personalizados. Requiere encoder de texto `qwen_2.5_vl_7b_fp8_scaled.safetensors` (tipo `longcat_image`), VAE `ae.safetensors` y nodo `CFGNorm` (`strength=1.0`).
- Latencia medida en L4: 35.25 s (INT8), 36.48 s (INT6), 36.34 s (INT4) frente a 51.14 s del BF16, con 30 pasos y `CFG=4.0`.
- No se publican datos de throughput ni latencia en otras GPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de difusion similares. No obstante, la comparativa interna entre los tiers de cuantizacion del propio modelo es la siguiente:

| Version | Tamano del archivo | VRAM pico | SSIM medio | PSNR medio | LPIPS medio | Licencia |
|---|---|---|---|---|---|---|
| BF16 (base) | 12.54 GB | 15.02 GB | referencia | referencia | referencia | Apache 2.0 |
| INT8 ConvRot | 6.32 GB | 8.89 GB | 0.9094 | 27.32 dB | 0.0744 | Apache 2.0 |
| INT6 ConvRot | 5.15 GB | 7.71 GB | 0.8679 | 24.52 dB | 0.1132 | Apache 2.0 |
| INT4 ConvRot | 3.59 GB | 6.14 GB | 0.7764 | 21.74 dB | 0.1953 | Apache 2.0 |

## Limitaciones y advertencias

- No se publican datos sobre sesgos conocidos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion no documentado; en modelos de difusion el riesgo equivalente es la deriva tipografica, especialmente acusada en INT4 segun la caida de SSIM (0.7764 medio y 0.5292 minimo) y LPIPS (0.1953 medio) frente a INT8.
- Limitacion de idioma: solo en y zh; no hay evidencia de soporte de otros idiomas en el renderizado de texto.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribucion y avisos correspondientes.
- Requiere ComfyUI version mayor o igual a v0.48.0 y GPU CUDA con soporte de `comfy-kitchen`; no hay indicios de soporte de otros entornos (vLLM, llama.cpp, TGI no aplican a un modelo de difusion pero no se documentan alternativas).
- El modelo es version Dev (fase mid-training) del base, por lo que su calidad puede variar frente a versiones finales del modelo de Meituan.
- La cuantizacion es estricta y uniforme (160/160 capas) con `convrot_groupsize=256`; una reduccion adicional a INT4 degrada de forma notable la fidelidad estructural y el LPIPS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2027-01-01, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/LongCat-Image-Dev-ConvRot
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-Image-Dev
- Checkpoints cuantizados: `longcat-image-dev-int8-convrot.safetensors`, `longcat-image-dev-int6-convrot.safetensors`, `longcat-image-dev-int4-convrot.safetensors`
- Informe de metricas: `metrics/longcat-image-dev_eval_summary.json`
- Flujo de trabajo T2I: `workflows/longcat_image_dev_t2i.json` / `workflows/longcat_image_dev_t2i.png`
- Flujo de trabajo I2I: `workflows/longcat_image_dev_i2i.json` / `workflows/longcat_image_dev_i2i.png`
