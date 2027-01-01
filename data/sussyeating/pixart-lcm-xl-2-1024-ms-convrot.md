# SUSSYEATING/PixArt-LCM-XL-2-1024-MS-ConvRot

## Resumen

PixArt-LCM-XL-2-1024-MS-ConvRot es un conjunto de checkpoints de difusion cuantizados en un unico archivo (single-file) derivados de PixArt-alpha/PixArt-LCM-XL-2-1024-MS, un modelo de generacion texto-a-imagen de tipo transformer (PixArt XL) con destilacion LCM para inferencia de pocos pasos. Lo publica el usuario SUSSYEATING bajo licencia openrail++ y esta pensado para usarse directamente en ComfyUI mediante los nodos nativos, sin nodos personalizados.

El aporte tecnico es la cuantizacion ConvRot aplicada a las 196 capas lineales del transformer en tres niveles estrictos de precision: INT8 (esquema int8_tensorwise), INT6 (w6a8_int8) e INT4 (asym_w4a8_int8), manteniendo embeddings, embedders de timestep/aspecto/tamano y la proyeccion de salida en BF16. El resultado son archivos de 630,91 MB (INT8), 519,46 MB (INT6) y 370,86 MB (INT4) frente a 1.223,7 MB en BF16, con ejecucion sobre kernels CUDA de comfy-kitchen.

La relevancia practica esta en la reduccion de huella de memoria (hasta 2,89 GB de VRAM pico en INT4 frente a 3,75 GB en BF16) y en la preservacion de la generacion en 4 y 8 pasos a 1024x1024, resoluciones multi-aspecto (1280x768 y 768x1280) y image-to-image, lo que permite desplegar PixArt LCM en GPU de consumo de 12 GB como la RTX 5070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (PixArt-alpha / PixArt XL) con destilacion LCM; cuantizacion ConvRot en capas lineales |
| Parametros totales | no disponible (repo de 1,5 GB; checkpoint BF16 de referencia de 1.223,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de prompt dependiente del encoder T5-XXL) |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8); 196/196 capas lineales |
| Idiomas soportados | no disponible (prompts en texto via T5-XXL) |
| Licencia | openrail++ |
| Formato de pesos | safetensors (diffusion-single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento

El modelo base es PixArt-LCM-XL-2-1024-MS, un transformer de difusion de la familia PixArt-alpha (PixArt XL) con destilacion Latent Consistency Model para generar imagenes de 1024x1024 en 4 u 8 pasos con CFG=1.0. Sobre ese checkpoint, esta version aplica cuantizacion ConvRot a las 196 capas lineales de los bloques transformer, con un unico ancho de bit por checkpoint (sin capas de precision mixta), mientras que embeddings, embedders de timestep, aspecto y tamano, y la proyeccion final permanecen en BF16.

Los pesos cuantizados se obtuvieron a partir de los pesos originales en FP32 y se empaquetan como safetensors de un solo archivo, ejecutables en los kernels CUDA de comfy-kitchen. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset ni si hubo RLHF/DPO), que corresponden al modelo base PixArt-alpha.

## Capacidades

- Generacion texto-a-imagen en 4 y 8 pasos con resolucion nativa de 1024x1024.
- Generacion multi-aspecto, con resoluciones como 1280x768 y 768x1280.
- Image-to-image con control de denoise (por ejemplo, denoise=0.65 en 6 pasos).
- Ejecucion directa en ComfyUI con nodos nativos UNETLoader y ModelSamplingDiscrete (sampling=lcm), sin nodos personalizados.
- Compatibilidad con T5-XXL como encoder de texto (Load CLIP con type=pixart) y VAE de SD 1.5 (stabilityai/sd-vae-ft-ema o el vae/ del modelo original).
- Muestreo LCM con CFG=1.0 y scheduler sgm_uniform.
- Tres niveles de cuantizacion intercambiables (INT8, INT6, INT4) en un unico archivo cada uno.

## Casos de uso

- Generacion rapida de imagenes en estacion de trabajo con ComfyUI: el checkpoint se carga con Load Diffusion Model y ModelSamplingDiscrete (lcm) y produce imagenes de 1024x1024 en 4 pasos, con 0,81 s por imagen en INT8 sobre RTX 5070 12 GB frente a 0,94 s en BF16.
- Despliegue en GPU de consumo con VRAM limitada: en INT4 el pico de VRAM medido es de 2,89 GB, lo que permite convivir con el encoder T5-XXL y el VAE de SD 1.5 en tarjetas de 12 GB o menos.
- Ilustracion multi-formato (banners, portadas, thumbnails): el modelo mantiene la generacion en 1280x768 y 768x1280 en 4 pasos, con metricas frente a BF16 de coseno 0,99608 / SSIM 0,9563 / PSNR 30,06 dB en INT8.
- Edicion y variacion de imagenes (image-to-image): con denoise=0.65 y 6 pasos, el nivel INT8 alcanza coseno 0,99976 / SSIM 0,9950 / PSNR 43,83 dB respecto al BF16, adecuado para retoques controlados.
- Prototipado y evaluacion de pipelines de difusion en local: los tres tiers permiten medir el compromiso calidad/velocidad/memoria (INT8: 0,81 s y 3,15 GB; INT6: 1,31 s y 3,04 GB; INT4: 1,28 s y 2,89 GB).
- Integracion en flujos existentes de PixArt LCM: al conservar el mismo contrato de entrada (T5-XXL + VAE SD 1.5 + sampler lcm) y las mismas resoluciones, se puede sustituir el checkpoint BF16 por uno cuantizado sin cambiar el grafo.
- Experimentacion con cuantizacion de modelos de difusion: los archivos permiten comparar visualmente INT8/INT6/INT4 frente a BF16 con las imágenes de comparacion publicadas en el repositorio.

## Benchmarks y rendimiento

Evaluacion sobre RTX 5070 de 12 GB con 16 casos no vistos en ComfyUI nativo (8 prompts T2I 1024x1024 a 4 pasos, 4 multi-aspecto a 4 pasos, 2 T2I 1024x1024 a 8 pasos y 2 image-to-image 1024x1024 con denoise=0,65), referencia BF16:

| Tier | Coseno medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo 1024x1024 4 pasos | Tiempo medio 16 casos | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 (referencia) | ref | ref | ref | ref | 0,94 s | 1,06 s | 3,75 GB |
| INT8 ConvRot | 0,99699 | 0,9661 | 32,91 dB | 0,0206 | 0,81 s (1,16x) | 0,90 s (1,18x) | 3,15 GB |
| INT6 ConvRot | 0,99469 | 0,9461 | 29,81 dB | 0,0342 | 1,31 s | 1,50 s | 3,04 GB |
| INT4 ConvRot | 0,96574 | 0,8280 | 22,63 dB | 0,1363 | 1,28 s | 1,46 s | 2,89 GB |

Desglose por capacidad (coseno / SSIM / PSNR / LPIPS):

| Tier | T2I 1024x1024 4 pasos (8 casos) | Multi-aspecto 4 pasos (4 casos) | T2I 1024x1024 8 pasos (2 casos) | I2I denoise=0,65 (2 casos) |
|---|---|---|---|---|
| INT8 ConvRot | 0,99672 / 0,9634 / 31,30 dB / 0,0229 | 0,99608 / 0,9563 / 30,06 dB / 0,0256 | 0,99710 / 0,9671 / 34,16 dB / 0,0190 | 0,99976 / 0,9950 / 43,83 dB / 0,0029 |
| INT6 ConvRot | 0,99406 / 0,9395 / 28,85 dB / 0,0388 | 0,99616 / 0,9445 / 29,38 dB / 0,0296 | 0,99119 / 0,9389 / 28,83 dB / 0,0410 | 0,99780 / 0,9828 / 35,48 dB / 0,0179 |
| INT4 ConvRot | 0,95925 / 0,8149 / 21,64 dB / 0,1500 | 0,96898 / 0,7980 / 21,69 dB / 0,1406 | 0,96269 / 0,8165 / 23,17 dB / 0,1305 | 0,98831 / 0,9517 / 27,93 dB / 0,0787 |

Tamano de los checkpoints frente a BF16 (1.223,7 MB) y FP32 (2.447,4 MB):

| Archivo | Tamano | Reduccion vs BF16 | Esquema |
|---|---|---|---|
| pixart-lcm-xl-2-1024-ms-int8-convrot.safetensors | 630,91 MB | -48,4% | int8_tensorwise (196/196) |
| pixart-lcm-xl-2-1024-ms-int6-convrot.safetensors | 519,46 MB | -57,6% | w6a8_int8 (196/196) |
| pixart-lcm-xl-2-1024-ms-int4-convrot.safetensors | 370,86 MB | -69,7% | asym_w4a8_int8 (196/196) |

## Requisitos de hardware

- VRAM pico medida: 3,15 GB (INT8), 3,04 GB (INT6) y 2,89 GB (INT4) en la evaluacion, y 3,75 GB para el BF16 de referencia; a esa cifra hay que sumar la memoria del encoder T5-XXL y del VAE de SD 1.5.
- GPU recomendadas: RTX 5070 de 12 GB es la plataforma donde se midio el rendimiento; no se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo de 12 GB con los tres niveles de cuantizacion; no se ha publicado el requisito minimo de VRAM en tarjetas de 8 GB o menos.
- Despliegue: ComfyUI >= v0.45.0 con nodos nativos UNETLoader (Load Diffusion Model) y ModelSamplingDiscrete (sampling=lcm), previa instalacion de comfy-kitchen con soporte CUDA; no requiere nodos personalizados.
- Throughput medido (RTX 5070, 12 GB): 0,81 s por imagen 1024x1024 a 4 pasos en INT8 (1,16x respecto a BF16), 1,31 s en INT6 y 1,28 s en INT4; tiempo medio sobre 16 casos de 0,90 s (INT8), 1,50 s (INT6) y 1,46 s (INT4).
- No hay datos publicados de despliegue con vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de checkpoint de difusion).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Resolucion / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixArt-LCM-XL-2-1024-MS ConvRot (este) | no disponible | INT8 / INT6 / INT4 ConvRot, checkpoints de 630,91 / 519,46 / 370,86 MB | 1024x1024 y multi-aspecto, 4 y 8 pasos, LCM | openrail++ | Hugging Face, single-file para ComfyUI |
| PixArt-alpha/PixArt-LCM-XL-2-1024-MS | no disponible | BF16 (1.223,7 MB) y FP32 (2.447,4 MB) | 1024x1024, 4 y 8 pasos, LCM | openrail++ | Hugging Face (modelo base) |
| Alternativas cuantizadas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los sesgos del modelo base PixArt-alpha no se documentan en la informacion disponible; no hay evaluacion de sesgo para esta version cuantizada.
- Riesgo de alucinacion visual: como todo modelo de difusion texto-a-imagen, puede generar contenidos incoherentes con el prompt o artefactos, especialmente en INT4, donde el LPIPS medio sube a 0,1363 y el PSNR baja a 22,63 dB.
- En INT4 la perdida de calidad es notable en texto-a-imagen (SSIM medio 0,8149) y menor en image-to-image (SSIM 0,9517); utilizable solo cuando la VRAM es critica.
- INT6 es mas lento que INT8 (1,31 s frente a 0,81 s en 1024x1024 a 4 pasos) y no ahorra apenas VRAM (3,04 GB frente a 3,15 GB), por lo que su ventaja practica es limitada.
- Requiere ComfyUI >= v0.45.0 con comfy-kitchen y una GPU compatible con CUDA; no se mencionan alternativas de ejecucion en CPU o en otros runtimes.
- El checkpoint no incluye el encoder de texto ni el VAE: hay que aportar T5-XXL y el VAE de SD 1.5 por separado, con el coste de memoria adicional correspondiente.
- Licencia openrail++: impone condiciones de uso (incluyendo restricciones especificas del modelo base); revisar los terminos completos antes de uso comercial.
- No se ha publicado informacion sobre idiomas soportados ni sobre el comportamiento del encoder T5-XXL con prompts fuera del ingles.
- El repositorio tiene 111 descargas y 0 likes, con ultima actualizacion el 31 de diciembre de 2026; se trata de una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/PixArt-LCM-XL-2-1024-MS-ConvRot
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-LCM-XL-2-1024-MS
- Checkpoints: ./pixart-lcm-xl-2-1024-ms-int8-convrot.safetensors, ./pixart-lcm-xl-2-1024-ms-int6-convrot.safetensors, ./pixart-lcm-xl-2-1024-ms-int4-convrot.safetensors
- Informe de metricas: ./metrics/pixart_lcm_xl_2_1024_ms_eval_summary.json
- Comparaciones visuales: ./comparisons/pixart_lcm_xl_2_1024_ms_t2i_4step_part1_4way.png, ./comparisons/pixart_lcm_xl_2_1024_ms_t2i_4step_part2_4way.png, ./comparisons/pixart_lcm_xl_2_1024_ms_multiaspect_4step_4way.png, ./comparisons/pixart_lcm_xl_2_1024_ms_8step_and_i2i_4way.png
- VAE de referencia: https://huggingface.co/stabilityai/sd-vae-ft-ema
