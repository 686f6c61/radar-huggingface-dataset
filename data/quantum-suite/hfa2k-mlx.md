# quantum-suite/HFA2k-MLX

## Resumen

HFA2k-MLX es un repositorio de conversión que empaqueta dos modelos de superresolución para anime en formato MLX, pensados para ejecutarse en Apple Silicon. No es un modelo nuevo ni un reentrenamiento: son dos checkpoints de Phhofm (entrenados sobre el dataset HFA2k de musl) convertidos de PyTorch a safetensors en fp16 con disposición de pesos MLX. El paquete lo publica quantum-suite como parte de su suite Quantum Upscaler, que los carga a través de su almacén compartido de modelos con el identificador de catálogo `hfa2k`.

Los dos modelos cubren escalas distintas: `2xHFA2kCompact` es un SRVGGNetCompact de 600.652 parámetros que duplica la resolución, orientado a vídeo por su bajo coste computacional; `4xHFA2k` es un RRDBNet de 16.697.987 parámetros que cuadruplica la resolución, pensado para imágenes sueltas. Ambos son redes convolucionales puras de superresolución, no transformers, por lo que no manejan contexto textual ni instrucciones: reciben una imagen y devuelven una imagen ampliada.

La relevancia de este paquete es práctica: permite usar en Mac con chip Apple estos upscalers de anime sin depender de PyTorch ni de CUDA, a través de MLX. La conversión solo cambia el layout de los tensores y redondea a fp16; los valores difieren del original únicamente por ese redondeo, con errores relativos medidos del orden de 1e-6 en fp32 y desviaciones absolutas máximas de 0,003 y 0,011 en fp16 sobre imágenes normalizadas 0-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos convolucionales: SRVGGNetCompact (2x) y RRDBNet (4x) |
| Parametros totales | 600.652 (2xHFA2kCompact) y 16.697.987 (4xHFA2k) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; solo se distribuye fp16 sin cuantizar |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors en layout MLX, fp16 |

## Arquitectura y entrenamiento

`2xHFA2kCompact` usa la familia SRVGGNetCompact, una red de convoluciones apiladas con activación y conexiones residuales simples, optimizada para inferencia rápida. Su checkpoint original tiene 53 tensores bajo la clave `params_ema` y 600.652 parámetros. `4xHFA2k` usa RRDBNet, la arquitectura de ESRGAN basada en bloques residuales densos, con 702 tensores y 16.697.987 parámetros; según la model card, se afinó a partir de RealESRGAN_x4plus (BSD-3-Clause, Xintao Wang).

El entrenamiento original lo realizó Phhofm sobre el dataset HFA2k de musl, compuesto por fotogramas de películas de anime modernas. En esta conversión no hubo reentrenamiento, fine-tuning, merging ni poda: se verificó el SHA-256 del checkpoint PyTorch, se renombraron tensores donde el layout ESRGAN antiguo lo requería para los nombres de BasicSR, se casteó todo a float16 y se transpusieron los pesos de convolución de `[out, in, kH, kW]` a `[out, kH, kW, in]` (con permutación especial para ConvTranspose). El conversor fue `tools/anime_convert.py` de Quantum Upscaler en el commit e84d0c0c40ea87acaf6144c4dc94287f2bb7fe56.

## Capacidades

- Superresolución de imagen con factor 2x mediante `2xHFA2kCompact`, adecuada para vídeo por su reducido coste.
- Superresolución de imagen con factor 4x mediante `4xHFA2k`, orientada a imágenes individuales y capturas pequeñas.
- Especialización en contenido de anime: el entrenamiento se hizo con fotogramas de películas de anime modernas.
- Entrada y salida de imagen (pipeline image-to-image); no procesa texto, audio ni vídeo de forma nativa más allá de aplicar el upscaler fotograma a fotograma.
- Ejecución en Apple Silicon mediante MLX, con pesos ya transpuestos al layout que espera el runtime.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reescalado de fotogramas de anime en vídeo: `2xHFA2kCompact` convierte un fotograma de 960x540 en 1920x1080 con un coste bajo, lo que permite procesar secuencias completas aplicándolo fotograma a fotograma en un pipeline de vídeo.
- Ampliación de capturas y artwork de baja resolución: `4xHFA2k` lleva una captura pequeña a 4x su tamaño, útil para preparar ilustraciones o fondos de pantalla de anime.
- Restauración de material antiguo o comprimido: al estar entrenado con fotogramas de películas, reconstruye detalle en imágenes con artefactos de compresión típicos de fuentes de anime.
- Integración en flujos de trabajo de Mac: al estar en MLX y fp16, se puede cargar desde Quantum Upscaler en un Mac con Apple Silicon sin GPU dedicada ni entorno CUDA.
- Preprocesado para otros modelos de imagen: ampliar una imagen antes de pasarla a un modelo de visión o de edición evita pérdida de detalle en la entrada.
- Prototipado y pruebas de upscaling en local: el tamaño reducido de ambos checkpoints (1,2 MB y 33,5 MB) permite iterar rápido en un portátil Apple sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad visual (PSNR, SSIM, LPIPS) ni comparativas con otros upscalers. Solo incluye una tabla de paridad numérica frente a la referencia oficial en PyTorch, medida con tres recortes de 64x48 y una imagen de 400x336 del webcomic Pepper&Carrot (CC BY 4.0), no con fotogramas de anime:

| Modelo | Error relativo peor en fp32 | fp32 con tiles | Máx. absoluto en fp16 (imágenes 0-1) |
|---|---|---|---|
| `2xHFA2kCompact` | 8,5e-7 | 1,1e-6 | 0,00304 |
| `4xHFA2k` | 1,14e-5 | 8,1e-6 | 0,01134 |

No se han publicado resultados de benchmarks de calidad en la información disponible. La propia model card advierte de que no se ha demostrado la calidad visual en la aplicación, la velocidad ni el pico de memoria en producción, ni el funcionamiento con vídeo 4K de extremo a extremo. El campo `recommendedMemoryGB` del manifiesto es un marcador de posición, no una medición.

## Requisitos de hardware

- VRAM: no disponible como medición. Por el tamaño de los pesos (1,2 MB y 33,5 MB en fp16), el consumo de memoria vendrá dominado por los tensores intermedios de la imagen de entrada y su salida ampliada, no por el modelo.
- GPU recomendadas: cualquier Mac con Apple Silicon (serie M1 en adelante) es el objetivo declarado; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en el sentido de que el modelo es minúsculo; el límite práctico es la memoria unificada del Mac para las imágenes de alta resolución.
- Opciones de despliegue: Quantum Upscaler con MLX es la vía soportada. Para PyTorch, chaiNNer u otras herramientas hay que usar los checkpoints originales `.pth` enlazados en la model card, ya que los pesos de este repo están en layout MLX.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `2xHFA2kCompact` (este repo) | 600.652 | 2x | safetensors MLX fp16 | CC BY 4.0 | Hugging Face, vía Quantum Upscaler |
| `4xHFA2k` (este repo) | 16.697.987 | 4x | safetensors MLX fp16 | CC BY 4.0 | Hugging Face, vía Quantum Upscaler |
| `2xHFA2kCompact.pth` (original) | 600.652 | 2x | PyTorch `.pth` | CC BY 4.0 | GitHub de Phhofm/models |
| `4xHFA2k.pth` (original) | 16.697.987 | 4x | PyTorch `.pth` | CC BY 4.0 | GitHub de Phhofm/models |
| RealESRGAN_x4plus (base del 4x) | No disponible en la información | 4x | PyTorch | BSD-3-Clause | Repositorio de Xintao Wang |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en ese sentido es inviable.
- Calidad visual no evaluada: no hay PSNR, SSIM ni comparación perceptual publicada, y la paridad numérica se midió con un webcomic occidental, no con anime.
- Especialización estrecha: el entrenamiento con fotogramas de anime puede degradar el resultado en fotografías, ilustraciones realistas o imágenes médicas.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a Phhofm (modelos) y musl (dataset HFA2k), además de indicar los cambios realizados (conversión a fp16 MLX).
- Derechos del dataset no establecidos: la model card señala que los derechos sobre los fotogramas de anime usados para entrenar no están claros, lo que añade incertidumbre legal al uso comercial del modelo derivado.
- No es una release oficial del autor original: es una conversión de terceros; para producción conviene contrastar con los checkpoints `.pth` originales.
- Memoria y velocidad sin medir: `recommendedMemoryGB` es un marcador de posición y no hay datos de latencia ni de pico de memoria en producción.
- Sin cuantizaciones alternativas: solo se ofrece fp16, sin versiones int8 ni GGUF, lo que limita opciones fuera del ecosistema MLX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quantum-suite/HFA2k-MLX
- Modelos originales de Phhofm: https://github.com/Phhofm/models
- Checkpoint 2xHFA2kCompact: https://github.com/Phhofm/models/raw/main/2xHFA2kCompact/2xHFA2kCompact.pth
- Checkpoint 4xHFA2k: https://github.com/Phhofm/models/raw/main/4xHFA2k/4xHFA2k.pth
- Texto de la licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
