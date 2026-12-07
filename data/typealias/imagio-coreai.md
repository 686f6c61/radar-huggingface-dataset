# typealias/Imagio-CoreAI

## Resumen

Imagio-CoreAI es una coleccion de ports optimizados para Apple Core AI (`.aimodel`) de dos modelos de vision de codigo abierto: BEN3 (segmentacion y matting de primer plano basado en DINOv3 ViT-B/16 + DPT) y Kandinsky ImageSR 2.0 (superresolucion de imagenes con un DiT 3D de 50 bloques y 4.000 millones de parametros, acompanado del VAE de FLUX.1-schnell). Lo desarrolla el autor `typealias` y se distribuye bajo licencia Apache-2.0.

El objetivo del proyecto no es entrenar nuevos modelos, sino reempaquetar pesos de precision completa en artefactos `.aimodel` ejecutables sobre Apple Silicon (macOS e iOS/iPhone) mediante el toolchain Core AI de Apple (`coreai-torch`, `coreai-opt`, `coreai-build`, `coreai.runtime`). Para ello aplica una cuantizacion offline de bloques con ordenacion por energia y curvatura (Block-LDLQ), inspirada en los trabajos XOR-Trellis (arXiv:2610.00432) y CurveTQ (arXiv:2610.09212), con el fin de preservar la calidad perceptiva.

La relevancia actual radica en que demuestra que es posible ejecutar modelos generativos de vision de varios miles de millones de parametros en un iPhone 16 Plus (8 GB de RAM) y en Macs con chip M4 Pro, con latencias de tile del orden de 7-10 segundos y precisiones de reconstruccion superiores a 42 dB de PSNR. El repositorio ocupa 9,9 GB e incluye varios artefactos por modelo segun el compromiso entre tamano, latencia y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEN3: DINOv3 ViT-B/16 + DPT (matting multi-hipotesis). Kandinsky ImageSR 2.0: DiT 3D de 50 bloques + AutoencoderKL (VAE de FLUX.1-schnell) |
| Parametros totales | BEN3: no disponible (ViT-B/16, aprox. 86 M en el encoder). Kandinsky DiT: 4.000 M; VAE: 84 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision; tiles de 1024x1024) |
| Tipos de cuantizacion | FP16, INT8 (LDLQ), mixta (INT8 top-40 + resto), INT4 (LDLQ) |
| Idiomas soportados | no disponible (modelos de imagen, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI), optimizado para macOS e iOS |

## Arquitectura y entrenamiento

BEN3 combina un encoder DINOv3 ViT-B/16 con un cabezal DPT que produce matting multi-hipotesis a 1024x1024. En el port se eliminaron capas muertas (`encoder.layer.11`, `encoder.norm`, `mask_token`, `refinenet4.resConfUnit1`), se plegaron 16 capas BatchNorm2d en sus Conv2d precedentes en FP64 (equivalencia FP32 de 120,00 dB), se fusionaron las proyecciones Q/K/V y se agruparon las tres ramas de mascara en dos operaciones Conv2d agrupadas. La atencion se bajo a FlashAttention nativo de Core AI y se precalcularon buffers 2D RoPE. Un ajuste critico fue ejecutar solo la SDPA de la capa 0 del encoder en FP32 para evitar un desbordamiento FP16 (activaciones de hasta 1,34x10^5 frente al maximo de 65.504), lo que elevo el PSNR de 4,56 dB (NaN) a 70,73 dB con coincidencia de hipotesis en 45 de 45 imagenes.

Kandinsky ImageSR 2.0 emplea un DiT 3D de 50 bloques con 4.000 millones de parametros y un AutoencoderKL de 84 M (VAE de FLUX.1-schnell). El VAE se optimizo podando los 16 canales `logvar` no usados del encoder, plegando el factor de escala 0,3611 en `encoder.conv_out` y su inverso en `decoder.conv_in`, y sustituyendo el upsampling nearest por `repeat_interleave(2)`. Tambien se aislo un desbordamiento FP16 en `mid_block.attentions.0` del decoder (activaciones qkv de hasta 2.015) ejecutando solo esa SDPA en FP32, lo que llevo el PSNR del decoder a 79,30 dB y el roundtrip a 63,59 dB. La cuantizacion LDLQ se valido sobre 45 fotografias reales de 10 dominios visuales, con particion estratificada de 15 para calibracion y 30 para test.

## Capacidades

- Eliminacion de fondo y matting de primer plano de alta precision (BEN3), con IoU de 0,99979 en FP16 y 0,99873 en INT8.
- Superresolucion de imagen con factores x1, x2 y x4 sobre tiles de 1024x1024 (Kandinsky ImageSR 2.0).
- Reconstruccion de detalle de alta frecuencia (metrica Sobel HF de 0,9947 en INT4 y 0,9960 en mixta).
- Inferencia en dispositivo en macOS e iOS mediante artefactos `.aimodel` compilados AOT (objetivos `macOS h16s` e `iOS h17p`).
- Ejecucion en iPhone 16 Plus con 8 GB de RAM (stack INT4 de 2,31 GiB).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades conversacionales.
- No soporta audio ni video; el alcance es exclusivamente imagen.

## Casos de uso

- Eliminacion de fondo en apps de fotografia para iOS: BEN3 en INT8 (112,1 MiB, 446 ms en M4 Pro) permite recortar sujetos en el propio dispositivo sin enviar imagenes a la nube, con IoU de 0,99873.
- Edicion de retrato en tiempo real en macOS: el artefacto FP16 de BEN3 (206,7 MiB, 437,6 ms, 2,3 FPS) ofrece matting sin perdida perceptible y es adecuado para previsualizaciones interactivas.
- Reescalado de imagenes de producto para e-commerce: Kandinsky ImageSR 2.0 con factor x2 o x4 sobre tiles de 1024x1024 genera versiones de alta resolucion a partir de originales de baja calidad, con PSNR de 42,63 dB en el stack INT4 de iPhone.
- Restauracion de fotografia antigua o de baja resolucion en Mac: el stack Mac Zero-Loss (3,98 GiB, 8,31 s/tile, 54,19 dB PSNR) prioriza fidelidad sobre velocidad para archivos y patrimonio digital.
- Procesamiento por lotes en Mac con M4 Pro o superior: el stack Mac Fast mixto (2,47 GiB, 7,91 s/tile, 43,65 dB PSNR) equilibra memoria y calidad para pipelines de conversion masiva.
- Integracion en apps de mensajeria o redes sociales en iPhone: el stack completo de Kandinsky en INT4 (2,31 GiB, 9,99 s/tile) cabe en 8 GB de RAM y permite superresolucion local antes de compartir una imagen.
- Preprocesado para modelos de vision posteriores: BEN3 puede aislar el sujeto y Kandinsky reescalarlo antes de pasarlo a un clasificador o detector, todo en el mismo dispositivo.

## Benchmarks y rendimiento

| Artefacto | Hardware | Tamano disco | RSS pico | Latencia M4 Pro | Aceleracion vs PyTorch MPS | Calidad |
|---|---|---|---|---|---|---|
| ben3_gpu_fp16 | Mac e iPhone | 206,7 MiB | 0,75 GiB | 437,6 ms (2,3 FPS) | 1,89x | 70,73 dB PSNR, 0,99979 IoU, 0,9966 BIoU, 45/45 hipotesis |
| ben3_gpu_int8_ldlq | iPhone compacto / Mac | 112,1 MiB | 0,80 GiB | 446,0 ms (2,2 FPS) | 1,86x | 59,42 dB PSNR, 0,99873 IoU, 0,9830 BIoU, 0,00042 MAE |
| ben3_gpu_mixed_ldlq | Movil ultracompacto | 100,4 MiB | no disponible | 441,3 ms (2,3 FPS) | 1,87x | 43,01 dB PSNR, 0,99520 IoU, 0,9975 SSIM |
| flux_vae_encoder_fp16 | Mac e iPhone | 65,3 MiB | 0,17 GiB | 785,4 ms | 1,61x | z_MAE 0,00836 vs FP32 |
| flux_vae_decoder_fp16 | Mac e iPhone | 94,6 MiB | 0,23 GiB | 1.541,9 ms | 1,59x | 63,59 dB roundtrip PSNR (min 54,13 dB), 0,99990 SSIM |
| kandinsky_dit_ios_int4_ldlq | iPhone 16 Plus (8 GB) | 2,15 GiB | 4,35 GiB | 7,66 s/tile | 1,34x | 42,63 dB PSNR (42,76 dB held-out), 0,9925 SSIM, 0,9947 Sobel HF |
| kandinsky_dit_mac_mixed_ldlq | Mac Fast (top-40 INT8) | 2,47 GiB | 4,99 GiB | 7,91 s/tile | 1,30x | 43,65 dB PSNR (43,80 dB held-out), 0,9938 SSIM, 0,9960 Sobel HF |
| kandinsky_dit_mac_int8 | Mac Zero-Loss (16+ GB) | 3,98 GiB | 8,01 GiB | 8,31 s/tile | 1,24x | 54,19 dB PSNR (min 45,23 dB), 0,99923 SSIM, 0,00112 MAE |

Latencia extremo a extremo por tile de 1024x1024 en M4 Pro: PyTorch MPS BF16 + VAE FP16 (7,58 GiB) tarda 14,00 s/tile; el stack Core AI de iPhone 16 Plus (2,31 GiB, 3,28x mas pequeno) tarda 9,99 s/tile (1,40x mas rapido); el stack Mac Zero-Loss (4,14 GiB, 1,83x mas pequeno) tarda 10,64 s/tile (1,32x mas rapido, 54,19 dB PSNR).

## Requisitos de hardware

- BEN3: entre 100,4 y 206,7 MiB en disco y 0,75-0,80 GiB de RSS pico; cabe holgadamente en cualquier Mac con Apple Silicon y en iPhone recientes.
- Kandinsky DiT INT4 (iOS): 2,15 GiB en disco y 4,35 GiB de RSS pico; requiere iPhone 16 Plus o superior con 8 GB de RAM.
- Kandinsky DiT mixto (Mac Fast): 2,47 GiB en disco y 4,99 GiB de RSS pico; recomendado para Mac con 8 GB o mas de memoria unificada.
- Kandinsky DiT INT8 (Mac Zero-Loss): 3,98 GiB en disco y 8,01 GiB de RSS pico; requiere Mac con 16 GB o mas.
- Stack completo de superresolucion: entre 2,31 GiB (iPhone) y 4,14 GiB (Mac Zero-Loss) incluyendo VAE.
- GPU recomendadas: Apple M4 Pro o superior para Mac; iPhone 16 Plus o superior para iOS. No se mencionan GPUs NVIDIA ni CUDA.
- Despliegue: exclusivamente mediante el runtime Core AI de Apple (`coreai.runtime`) con artefactos `.aimodel` compilados AOT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: BEN3 a 2,2-2,3 FPS en M4 Pro; Kandinsky a 7,66-8,31 s por tile de 1024x1024 segun el artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imagio-CoreAI (BEN3) | no disponible (ViT-B/16) | 1024x1024 | 70,73 dB PSNR, 0,99979 IoU (FP16) | Apache-2.0 | Hugging Face, formato `.aimodel` |
| Imagio-CoreAI (Kandinsky ImageSR 2.0) | 4.000 M DiT + 84 M VAE | tiles 1024x1024, x1/x2/x4 | 42,63-54,19 dB PSNR segun artefacto | Apache-2.0 | Hugging Face, formato `.aimodel` |
| BEN3 original (PramaLLC/BEN3) | no disponible | 1024x1024 | referencia de precision completa | no disponible en la informacion | Hugging Face (pesos PyTorch) |
| Kandinsky ImageSR 2.0 original | 4.000 M DiT + 84 M VAE | tiles 1024x1024 | referencia de precision completa | no disponible en la informacion | Hugging Face (pesos PyTorch) |

No se dispone de datos de benchmarks frente a alternativas de otros fabricantes (por ejemplo, modelos de matting o superresolucion de NVIDIA, Google o Meta) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelos exclusivamente de vision: no procesan texto, audio ni video, y no ofrecen razonamiento ni tool calling.
- Dependencia total del ecosistema Apple: los artefactos `.aimodel` solo se ejecutan con el runtime Core AI en macOS e iOS; no hay versiones para CUDA, ROCm ni CPU generica.
- La cuantizacion INT4 reduce el PSNR a 42,63 dB (frente a 54,19 dB en INT8), con perdida de detalle fino en texturas de alta frecuencia.
- El stack Mac Zero-Loss requiere 8,01 GiB de RSS pico, lo que excluye Macs con 8 GB de memoria unificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- La model card no documenta sesgos demograficos ni de otro tipo; al ser modelos de imagen, el riesgo de sesgo proviene de los datos de entrenamiento originales de BEN3 y Kandinsky, no caracterizados aqui.
- Riesgo de artefactos y alucinacion visual en superresolucion: el modelo puede inventar texturas plausibles en zonas con informacion insuficiente, especialmente con factores x4.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los modelos originales (BEN3 y Kandinsky ImageSR 2.0) y del VAE de FLUX.1-schnell antes de un despliegue en produccion.
- No se documentan idiomas soportados porque no hay componente linguistico; cualquier metadato textual asociado a las imagenes queda fuera del alcance del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/Imagio-CoreAI
- Paper XOR-Trellis: https://arxiv.org/abs/2610.00432
- Paper CurveTQ: https://arxiv.org/abs/2610.09212
- Modelo BEN3 original: https://huggingface.co/PramaLLC/BEN3
- Modelo Kandinsky ImageSR 2.0 original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
