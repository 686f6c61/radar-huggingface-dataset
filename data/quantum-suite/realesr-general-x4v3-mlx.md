# quantum-suite/RealESR-general-x4v3-MLX

## Resumen

RealESR-general-x4v3-MLX es una conversión a formato MLX del checkpoint `realesr-general-x4v3.pth` del proyecto Real-ESRGAN, publicado por el usuario quantum-suite. Real-ESRGAN es un modelo de superresolución ciega (blind super-resolution) desarrollado por Xintao Wang et al. que reconstruye imágenes y fotogramas de vídeo degradados por ruido, desenfoque y compresión, sin conocer de antemano la naturaleza de la degradación. Este repositorio concreto no entrena ni modifica el modelo original: solo adapta los pesos a float16 y al layout de MLX para su ejecución nativa en Apple Silicon.

El modelo emplea la arquitectura SRVGGNetCompact, una red convolucional compacta de 32 convoluciones, 64 canales de características y activación PReLU, con tan solo 1,2 millones de parámetros. El checkpoint original en PyTorch ocupa 4,9 MB en float32; la versión MLX lo reduce a 2,4 MB en float16. Está pensado para el escalado ×4 de imágenes generales y se utiliza dentro de la aplicación Quantum Video Upscaler, combinado con su variante gemela de denoising (`realesr-general-wdn-x4v3`).

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión, no de un modelo nuevo. Resulta útil para desarrolladores que quieran ejecutar Real-ESRGAN en Macs con chip Apple Silicon mediante MLX sin pasar por PyTorch, y como ejemplo de empaquetado reproducible (manifiesto con SHA-256, procedencia fijada a un tag concreto del repositorio upstream). No es una release oficial de los autores de Real-ESRGAN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (32 convoluciones, 64 features, PReLU) |
| Parametros totales | 1,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float16 sin cuantizar |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD 3-Clause (Copyright 2021 Xintao Wang) |
| Formato de pesos | safetensors, float16, layout MLX (101 tensores) |
| Pipeline | image-to-image |
| Libreria | MLX |
| Tamano del repo | 2,4 MB (modelo) / 0,0 GB reportado por el Hub |
| Memoria unificada recomendada | 4 GB (pico medido ≈ 1,4 GB para salida 1024×1024) |

## Arquitectura y entrenamiento

La arquitectura es SRVGGNetCompact, una VGG compacta con 32 capas convolucionales, 64 canales de características y activación PReLU, que suma 1,2 M de parámetros. Es una red de superresolución puramente convolucional, sin mecanismos de atención ni componentes generativos. El modelo original se entrenó con datos sintéticos puros (degradaciones de segundo orden simuladas) para lograr superresolución ciega sobre imágenes del mundo real, según el paper de Wang et al. (ICCVW 2021).

Esta conversión concreta no incluye reentrenamiento, fine-tuning ni merging. El proceso documentado consiste en: ordenar los tensores por nombre, mantener los nombres originales, convertir de float32 a float16, y transponer los pesos de convolución 4-D del layout PyTorch `[out, in, kH, kW]` al layout MLX `[out, kH, kW, in]` sin alterar los valores. La conversión es determinista y produce 101 tensores. El checkpoint de origen es el asset `realesr-general-x4v3.pth` del tag `v0.2.5.0` del repositorio xinntao/Real-ESRGAN.

## Capacidades

- Superresolución ciega ×4 de imágenes generales y fotogramas de vídeo.
- Reconstrucción de detalle en imágenes degradadas por ruido, desenfoque y compresión JPEG.
- Procesamiento de imágenes de entrada de tamaño arbitrario (validado con un recorte de 256×256 que produce salida de 1024×1024).
- Ejecución nativa en Apple Silicon mediante MLX con memoria unificada.
- Integración en la etapa "Hone" de Quantum Video Upscaler, combinada con la variante de denoising.
- No soporta tool calling, agentes, razonamiento multilingüe ni generación de texto: es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo escala ×4 imágenes generales reconstruyendo detalle perdido por compresión o ruido, adecuado para digitalizaciones domésticas.
- Mejora de fotogramas de vídeo en pipelines de posproducción: se aplica frame a frame dentro de Quantum Video Upscaler, combinado con la variante de denoising para reducir artefactos.
- Preparación de material gráfico para impresión: escalar imágenes de origen pequeño a resoluciones mayores antes de maquetar, con un consumo de memoria de aproximadamente 1,4 GB por salida de 1024×1024.
- Prototipado en Mac con Apple Silicon: desarrolladores que quieran integrar superresolución en apps macOS sin depender de CUDA ni de PyTorch, usando MLX directamente.
- Limpieza de capturas de pantalla o imágenes de documentación: el escalado ×4 mejora la legibilidad de texto e iconos en capturas de baja resolución.
- Preprocesado para otros modelos de visión: aumentar la resolución de imágenes de entrada antes de pasarlas a detectores o clasificadores que se beneficien de más detalle.
- Referencia de empaquetado reproducible: sirve como ejemplo de conversión determinista con manifiesto de hashes y procedencia fijada, útil para equipos que auditan artefactos de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validación funcional: un recorte de 256×256 escalado ×4 produce una salida de 1024×1024 finita y distinta de un redimensionado bicúbico. No se publica ninguna evaluación de calidad (PSNR, SSIM, LPIPS).

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB; pico medido de aproximadamente 1,4 GB para una salida de 1024×1024.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y posteriores) con soporte de MLX.
- No está pensado para GPU NVIDIA/AMD: para CUDA se deben usar los pesos originales en PyTorch del repositorio de Real-ESRGAN.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos de gama base con 8 GB de memoria unificada.
- Despliegue: mediante la librería MLX y el motor de la app Quantum Suite; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RealESR-general-x4v3-MLX (este) | 1,2 M | ×4 | BSD 3-Clause | Hugging Face (conversión de terceros) | Float16, layout MLX, solo Apple Silicon |
| Real-ESRGAN realesr-general-x4v3 (original) | 1,2 M | ×4 | BSD 3-Clause | GitHub release v0.2.5.0 | PyTorch float32, multiplataforma con CUDA |
| Real-ESRGAN RealESRGAN_x4plus | no disponible en la información | ×4 | BSD 3-Clause | GitHub release | Modelo más pesado orientado a calidad, no convertido aquí |
| RealESR-general-wdn-x4v3 | 1,2 M | ×4 | BSD 3-Clause | GitHub release | Variante gemela de denoising, usada junto a este modelo |

## Limitaciones y advertencias

- No es una release oficial de los autores de Real-ESRGAN; es una conversión de terceros publicada por quantum-suite.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU sin reconvertir los pesos.
- Los pesos están en float16, lo que puede introducir diferencias numéricas mínimas frente al original en float32.
- No se ha publicado ninguna evaluación de calidad de imagen; la validación se limita a comprobar que la salida es finita y distinta de un bicúbico.
- Riesgo de artefactos propios de la superresolución: sobreenfoque, halos o texturas inventadas en zonas con poca información, especialmente en caras y texto.
- El modelo está entrenado para imágenes generales; no está especializado en dominios como rostros, anime o ilustración, donde pueden existir variantes más adecuadas.
- No hay datos de sesgo documentados, pero al ser un modelo de imagen puede amplificar patrones presentes en los datos de entrenamiento originales.
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin endosar derivados con el nombre de los autores; conviene revisar el archivo NOTICE incluido.
- El repositorio reporta 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/RealESR-general-x4v3-MLX
- Repositorio upstream de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release del checkpoint original (v0.2.5.0): https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Asset original `realesr-general-x4v3.pth`: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth
- Paper de Real-ESRGAN (ICCVW 2021): https://arxiv.org/abs/2107.10833
- Documentación de MLX: https://ml-explore.github.io/mlx/
