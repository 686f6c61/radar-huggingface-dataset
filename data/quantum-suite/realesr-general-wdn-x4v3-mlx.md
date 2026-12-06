# quantum-suite/RealESR-general-wdn-x4v3-MLX

## Resumen

RealESR-general-wdn-x4v3-MLX es una conversión a formato MLX del checkpoint `realesr-general-wdn-x4v3.pth` de Real-ESRGAN, un modelo de superresolución ciega (blind super-resolution) desarrollado originalmente por Xintao Wang et al. y publicado en ICCVW 2021. Esta versión concreta la mantiene el usuario quantum-suite y está pensada para ejecutarse en Apple Silicon mediante la librería MLX, empaquetada dentro del ecosistema Quantum Suite (aplicaciones de la suite como Quantum Video Upscaler).

El modelo resuelve el problema de aumentar la resolución de imágenes y fotogramas de vídeo con un factor de 4×, aplicando un denoising reforzado respecto a la variante estándar `realesr-general-x4v3`. La arquitectura es SRVGGNetCompact, una red convolucional compacta de 32 convoluciones, 64 canales de features y activación PReLU, con solo 1,2 millones de parámetros. No es un transformer ni un modelo generativo: es una red de restauración de imagen específica para upscaling.

Es relevante ahora porque ofrece una vía práctica de ejecutar superresolución de calidad en Macs con chip Apple Silicon sin depender de PyTorch/CUDA, con un consumo de memoria muy bajo (pico medido de aproximadamente 1,4 GB para una salida de 1024×1024) y pesos en float16 de apenas 2,4 MB. No es una release oficial de los autores de Real-ESRGAN, sino una conversión determinista del asset oficial de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (32 convoluciones, 64 features, PReLU) |
| Parametros totales | 1,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no cuantizado; pesos en float16 (variante única `native`) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD 3-Clause (Copyright 2021 Xintao Wang) |
| Formato de pesos | safetensors, layout MLX `[out, kH, kW, in]` (101 tensores, 2.434.656 bytes) |

## Arquitectura y entrenamiento

La arquitectura es SRVGGNetCompact, una red neuronal convolucional compacta diseñada para superresolución eficiente. Consta de 32 capas convolucionales con 64 canales de features y activación PReLU, totalizando 1,2 millones de parámetros. El modelo realiza un upscaling de 4× sobre imágenes de entrada de cualquier resolución. La variante `wdn` incorpora un entrenamiento orientado a un denoising más agresivo respecto a la variante base `general-x4v3`.

El entrenamiento original de Real-ESRGAN se basa en datos sintéticos puros para simular degradaciones del mundo real (blur, ruido, compresión JPEG, etc.), lo que permite un comportamiento "ciego" ante degradaciones desconocidas. Esta conversión concreta no implica reentrenamiento, fine-tuning ni merging: se trata de una transformación determinista del state dict oficial float32 (clave `params`) a safetensors float16, con tensores ordenados por nombre, nombres sin cambios y pesos de convolución 4-D transpuestos de PyTorch `[out, in, kH, kW]` a MLX `[out, kH, kW, in]` sin alterar los valores. No se dispone de información sobre el número exacto de tokens o composición del dataset de entrenamiento original en la información proporcionada.

## Capacidades

- Superresolución de imágenes con factor de escalado 4× (entrada arbitraria, salida 4× mayor).
- Denoising reforzado integrado en el proceso de upscaling (variante `wdn`).
- Procesamiento de fotogramas de vídeo (pipeline image-to-image, apto para vídeo por frame).
- Restauración de imágenes con degradaciones del mundo real (blind super-resolution).
- Ejecución en Apple Silicon mediante MLX, con memoria unificada.
- Integración dentro del ecosistema Quantum Suite (etapa Hone de Quantum Video Upscaler, combinada con `realesr-general-x4v3`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Restauración de fotografía antigua o de baja resolución: aplicar un upscaling 4× con denoising sobre escaneos o fotos comprimidas para recuperar detalle visible, aprovechando el pico de memoria de ~1,4 GB para salidas de 1024×1024.
- Mejora de fotogramas de vídeo en pipelines de postproducción: procesar cada frame de forma independiente (pipeline image-to-image) para aumentar la resolución de material de archivo o grabaciones de baja calidad.
- Preprocesado para otros modelos de visión: aumentar la resolución de imágenes antes de pasarlas a detectores, segmentadores u OCR, mejorando la calidad de la entrada.
- Aplicaciones de escritorio en Mac: integrar el modelo en apps nativas de Apple Silicon vía MLX, sin dependencia de CUDA ni de PyTorch, con un consumo de memoria muy contenido.
- Mejora de miniaturas y assets web: upscaling de imágenes pequeñas para su uso en interfaces de alta densidad de píxeles (retina), con un coste computacional mínimo.
- Restauración de capturas de pantalla o imágenes comprimidas: el denoising reforzado de la variante `wdn` ayuda a reducir artefactos de compresión JPEG antes del escalado.
- Procesamiento por lotes en local: al ser un modelo de 1,2 M de parámetros y 2,4 MB de pesos, es viable ejecutar lotes grandes en un Mac sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente una validación funcional: un recorte de foto de 256×256 se escaló 4× a través del motor de la app Quantum (salida 1024×1024, finita y distinta de un resize bicúbico). No se publica ninguna evaluación de calidad (PSNR, SSIM, LPIPS) en este repositorio.

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB; pico medido de aproximadamente 1,4 GB para una salida de 1024×1024.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA/AMD ni para CPU x86 con PyTorch en este formato.
- Cabe holgadamente en cualquier Mac con chip de la serie M (M1 en adelante), dado el reducido tamaño del modelo (2,4 MB de pesos).
- Despliegue: librería MLX; integrado en las apps de Quantum Suite a través de su model store compartido. Para PyTorch se deben usar los pesos originales de las releases de Real-ESRGAN.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Factor | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESR-general-wdn-x4v3-MLX (este) | 1,2 M | 4× | SRVGGNetCompact, denoising reforzado, MLX | BSD 3-Clause | Hugging Face (conversión de terceros) |
| realesr-general-x4v3 (original) | 1,2 M | 4× | SRVGGNetCompact, variante base | BSD 3-Clause | GitHub releases de Real-ESRGAN |
| RealESRGAN_x4plus | no disponible en la informacion | 4× | RRDBNet (generativa) | BSD 3-Clause | GitHub releases de Real-ESRGAN |

La comparativa se limita a variantes del mismo proyecto; no se dispone de datos de rendimiento comparativo (PSNR/SSIM) en la información proporcionada para establecer diferencias cuantitativas entre ellas.

## Limitaciones y advertencias

- No es una release oficial de los autores de Real-ESRGAN; es una conversión de terceros (quantum-suite). La procedencia y los hashes SHA-256 están documentados en la model card.
- Los pesos están en layout MLX y float16; no son directamente utilizables en PyTorch sin reconversión. Para PyTorch deben usarse los pesos originales.
- No se publica evaluación de calidad objetiva; solo una validación funcional de que la salida es finita y distinta de un resize bicúbico.
- El modelo está especializado en superresolución 4×; no realiza otras tareas de visión ni procesamiento de lenguaje.
- Riesgo de artefactos o alucinación de detalle en imágenes con degradaciones muy severas o contenido fuera de la distribución de entrenamiento (comportamiento inherente a la superresolución generativa).
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin endosar derivados con el nombre de los autores; conviene revisar el archivo NOTICE incluido.
- Dependencia del ecosistema MLX y Apple Silicon; no hay soporte documentado para otras plataformas en este repositorio.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/RealESR-general-wdn-x4v3-MLX
- Repositorio oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release upstream v0.2.5.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Asset original `realesr-general-wdn-x4v3.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-wdn-x4v3.pth
- Paper (ICCVW 2021): Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data (Wang, Xie, Dong, Shan)
