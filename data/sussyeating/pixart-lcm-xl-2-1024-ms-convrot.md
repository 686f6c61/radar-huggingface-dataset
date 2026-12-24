# SUSSYEATING/PixArt-LCM-XL-2-1024-MS-ConvRot

## Resumen

PixArt-LCM-XL-2-1024-MS-ConvRot es un conjunto de checkpoints de difusion cuantizados en un unico archivo (single-file) derivados de PixArt-alpha/PixArt-LCM-XL-2-1024-MS, publicados por el usuario SUSSYEATING el 24 de diciembre de 2026. Utiliza el metodo de cuantizacion ConvRot para comprimir los 196 bloques lineales del transformer de 0,6 a 1,2 GB de peso, ofreciendo tres niveles: INT8 (630,91 MB), INT6 (519,46 MB) e INT4 (370,86 MB). El objetivo es reducir el uso de memoria y, en algunos casos, acelerar la inferencia sin perder las capacidades nativas de generacion de imagen 1024x1024 en 4 u 8 pasos.

El modelo esta disenado para ComfyUI: cada archivo sustituye directamente al modelo original en la carpeta `ComfyUI/models/diffusion_models/` y se ejecuta mediante los kernels CUDA de `comfy-kitchen`, sin necesidad de nodos personalizados. Esta pensado para equipos con GPU de gama media, como la RTX 5070 de 12 GB con la que el autor realizo las evaluaciones, donde la cuantizacion reduce el pico de VRAM de 3,75 GB (BF16) a 2,89-3,15 GB segun el nivel de cuantizacion.

La propuesta es relevante porque permite desplegar PixArt-LCM en entornos de consumo con una degradacion de calidad controlada: INT8 mantiene una similitud estructural (SSIM) de 0,966 y un PSNR de 32,91 dB frente al BF16, con un tiempo por imagen de 0,81 s (1,16x mas rapido) en el caso 1024x1024 a 4 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (PixArt-alpha / PixArt-LCM), con cuantizacion ConvRot en 196/196 capas lineales |
| Parametros totales | No disponible (tamano del repo: 1,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | No disponibles (prompts de texto en ingles por herencia de T5-XXL) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base PixArt-LCM-XL-2-1024-MS es un transformer de difusion de PixArt-alpha entrenado con destilacion Latent Consistency Model (LCM) para generar imagenes de forma rapida con pocos pasos (4 u 8) sin classifier-free guidance (CFG=1,0). El checkpoint aqui presentado no es un reentrenamiento, sino una cuantizacion post-entrenamiento de los pesos FP32 del modelo original. ConvRot aplica una rotacion de peso seguida de cuantizacion uniforme tensorial: las 196/196 capas lineales de los bloques transformer se cuantizan a un unico ancho de bit, mientras que los embeddings, los embedders de timestep, aspecto y tamano, y la proyeccion de salida final se mantienen en BF16.

El autor no detalla la composicion del dataset de entrenamiento original (perecedera a PixArt-alpha) ni procesos de RLHF/DPO, que no aplican a un modelo de texto-a-imagen. La innovacion tecnica de este repo es la ausencia de capas mixtas: cada checkpoint tiene un ancho de bit homogeneo, lo que simplifica el despliegue y evita fallbacks a BF16 en capas problematicas. Las imagenes de comparacion (4 y 8 pasos, CFG=1,0, sampler `lcm`, scheduler `sgm_uniform`) se incluyen en el repositorio junto con un JSON de metricas por caso.

## Capacidades

- Generacion de texto a imagen a 1024x1024 en 4 pasos (y 8 pasos para mayor detalle).
- Generacion multi-aspecto: 1280x768 y 768x1280 (y otras resoluciones compatibles con PixArt).
- Imagen a imagen (I2I) con `denoise=0.65` en 6 pasos.
- Compatible con el sampler `lcm` y el scheduler `sgm_uniform` con CFG=1,0.
- Ejecucion nativa en ComfyUI (UNETLoader / Load Diffusion Model) con kernels CUDA de `comfy-kitchen`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente (es un modelo de difusion de imagenes).
- No dispone de modo de "thinking", vision ni audio.

## Casos de uso

- **Generacion de imagenes en equipos con GPU de 8-12 GB**: los checkpoints INT8/INT6/INT4 reducen el pico de VRAM a 3,15/3,04/2,89 GB (frente a 3,75 GB del BF16), lo que permite ejecutar PixArt-LCM en tarjetas como la RTX 5070 de 12 GB evaluada por el autor sin necesidad de comprimir el modelo a mano.
- **Prototipado rapido con 4 pasos y CFG=1,0**: la generacion 1024x1024 en 0,81 s (INT8) o 1,31 s (INT6) a 4 pasos hace viable la iteracion interactiva de prompts en herramientas internas de diseno grafico.
- **Pipelines de ComfyUI sin nodos personalizados**: al cargarse con `UNETLoader` y `ModelSamplingDiscrete` (sampling=lcm), el modelo se integra en flujos de ComfyUI existentes (T5-XXL + SD 1.5 VAE) sin instalar complementos adicionales.
- **Generacion multi-aspecto para redes sociales y banners**: soporta 1280x768 y 768x1280 a 4 pasos, util para producir variantes horizontales y verticales de una misma escena con una sola carga del modelo.
- **Edicion por imagen a imagen**: con `denoise=0.65` y 6 pasos, se puede reestilizar o retocar una imagen existente; el checkpoint INT8 obtiene SSIM 0,995 y PSNR 43,83 dB frente al BF16 en los casos I2I evaluados.
- **Despliegue con restricciones de disco o red**: el checkpoint INT4 ocupa solo 370,86 MB (frente a 1.223,7 MB en BF16), lo que reduce drásticamente el almacenamiento y el tiempo de descarga en entornos con limites de ancho de banda.
- **Benchmarking y evaluacion de cuantizacion**: el repositorio incluye metricas por caso (coseno, SSIM, PSNR, LPIPS, tiempos y VRAM) que se pueden reutilizar como base para comparar nuevas tecnicas de cuantizacion sobre PixArt.

## Benchmarks y rendimiento

Evaluacion del autor sobre RTX 5070 12 GB, 16 casos nativos de ComfyUI no vistos (8 prompts 1024x1024 a 4 pasos, 4 multi-aspecto a 4 pasos, 2 a 8 pasos y 2 I2I), frente al BF16 sin cuantizar (PixArt-alpha/PixArt-LCM-XL-2-1024-MS), sampler `lcm`, scheduler `sgm_uniform`, CFG=1,0, `ModelSamplingDiscrete` sampling=lcm, `UNETLoader` + T5-XXL + SD 1.5 VAE:

| Nivel | Coseno medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo 1024x1024 4 pasos | Tiempo medio (16 casos) | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 (referencia) | ref | ref | ref | ref | 0,94 s | 1,06 s | 3,75 GB |
| INT8 ConvRot | 0,99699 | 0,9661 | 32,91 dB | 0,0206 | 0,81 s (1,16x) | 0,90 s (1,18x) | 3,15 GB |
| INT6 ConvRot | 0,99469 | 0,9461 | 29,81 dB | 0,0342 | 1,31 s | 1,50 s | 3,04 GB |
| INT4 ConvRot | 0,96574 | 0,8280 | 22,63 dB | 0,1363 | 1,28 s | 1,46 s | 2,89 GB |

Desglose por capacidad:

| Nivel | 1024x1024 4 pasos T2I (8 casos) | Multi-aspecto 4 pasos (4 casos) | 1024x1024 8 pasos T2I (2 casos) | I2I denoise=0,65 (2 casos) |
|---|---|---|---|---|
| INT8 | Cos 0,99672 / SSIM 0,9634 / 31,30 dB / LPIPS 0,0229 | Cos 0,99608 / SSIM 0,9563 / 30,06 dB / LPIPS 0,0256 | Cos 0,99710 / SSIM 0,9671 / 34,16 dB / LPIPS 0,0190 | Cos 0,99976 / SSIM 0,9950 / 43,83 dB / LPIPS 0,0029 |
| INT6 | Cos 0,99406 / SSIM 0,9395 / 28,85 dB / LPIPS 0,0388 | Cos 0,99616 / SSIM 0,9445 / 29,38 dB / LPIPS 0,0296 | Cos 0,99119 / SSIM 0,9389 / 28,83 dB / LPIPS 0,0410 | Cos 0,99780 / SSIM 0,9828 / 35,48 dB / LPIPS 0,0179 |
| INT4 | Cos 0,95925 / SSIM 0,8149 / 21,64 dB / LPIPS 0,1500 | Cos 0,96898 / SSIM 0,7980 / 21,69 dB / LPIPS 0,1406 | Cos 0,96269 / SSIM 0,8165 / 23,17 dB / LPIPS 0,1305 | Cos 0,98831 / SSIM 0,9517 / 27,93 dB / LPIPS 0,0787 |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible; las metricas anteriores son comparaciones directas contra el BF16 de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: pico 3,15 GB (INT8), 3,04 GB (INT6) y 2,89 GB (INT4), segun medicion del autor en RTX 5070 12 GB; el BF16 de referencia alcanza 3,75 GB. Debe anadirse el consumo del T5-XXL y del VAE SD 1.5, que no se detalla por separado.
- GPU recomendadas: el autor solo documenta una RTX 5070 de 12 GB; se requiere una GPU CUDA con soporte de los kernels `comfy-kitchen`. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, los tres niveles caben en tarjetas con 4 GB o mas de VRAM disponible una vez descontado el texto codificador (los datos exactos del T5-XXL no se proporcionan).
- Opciones de despliegue: ComfyUI >= v0.45.0 con `UNETLoader` (Load Diffusion Model) y `ModelSamplingDiscrete` (sampling=lcm); soporte de `comfy-kitchen` CUDA obligatorio. No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: 0,81 s por imagen 1024x1024 a 4 pasos con INT8 (1,16x frente a BF16), 1,31 s con INT6 y 1,28 s con INT4; promedio sobre 16 casos: 0,90 s, 1,50 s y 1,46 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixArt-LCM-XL-2-1024-MS-ConvRot (este) | No disponible (1,5 GB en repo; pesos 370-631 MB segun nivel) | No aplica (imagen) | SSIM 0,966 (INT8) / 0,946 (INT6) / 0,828 (INT4) frente a BF16; 0,81-1,31 s a 4 pasos | OpenRAIL++ | Hugging Face, descargas 0, likes 0, creado 2026-12-24 |
| PixArt-alpha/PixArt-LCM-XL-2-1024-MS (base) | No disponible (1.223,7 MB en BF16, 2.447,4 MB en FP32) | No aplica (imagen) | Referencia (BF16); 0,94 s a 4 pasos, 3,75 GB de VRAM | OpenRAIL++ | Hugging Face, modelo base oficial |
| PixArt-alpha/PixArt-alpha | No disponible | No aplica (imagen) | No disponible en esta ficha | OpenRAIL++ | No disponible en esta ficha |

No se dispone de datos de benchmarks ni especificaciones de otros modelos comparables (SD 1.5, SDXL, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada de forma notable la fidelidad: SSIM medio 0,8280 y LPIPS 0,1363, frente a 0,9661 y 0,0206 en INT8; no es recomendable para produccion con calidad grafica exigente.
- Incluso INT6 pierde calidad perceptible (SSIM 0,9461, LPIPS 0,0342) y es mas lento que INT8 y BF16 en los 1024x1024 a 4 pasos (1,31 s frente a 0,81 s y 0,94 s).
- La ganancia de velocidad de INT8 es modesta (1,16x en 1024x1024 a 4 pasos, 1,18x de media); la ventaja principal es la reduccion de VRAM y disco, no el throughput.
- Requiere ComfyUI >= v0.45.0 y kernels CUDA de `comfy-kitchen`; no funciona en CPU ni en backends que no implementen esos kernels.
- La ventana de evaluacion es pequena (16 casos no vistos en una sola GPU); los metricos pueden no generalizar a otros prompts, resoluciones o hardware.
- El modelo hereda los sesgos y limitaciones de PixArt-alpha y del codificador T5-XXL; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion visual: el modelo puede generar contenido incoherente o no solicitado, especialmente en INT4, y no incorpora mecanismos de seguridad adicionales documentados.
- Licencia OpenRAIL++: restringe usos prohibidos por el propio texto de la licencia (no se detalla el listado en la informacion proporcionada); revisar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion de la comunidad.
- No se dispone de informacion sobre idiomas soportados ni sobre el comportamiento con prompts en castellano.
