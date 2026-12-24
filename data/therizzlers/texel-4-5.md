# TheRizzlers/Texel-4.5

## Resumen

Texel-4.5 es un modelo de superresolución 2× orientado a texturas de videojuegos y fotografías, desarrollado por TheRizzlers y publicado en Hugging Face bajo licencia CC0-1.0. Su función principal es ampliar imágenes al doble de resolución eliminando artefactos de compresión (bloques BC1/DXT, bloqueo JPEG, ruido) y reconstruyendo detalle fino de superficie. Es relevante porque ofrece una alternativa más rápida y ligera que Real-ESRGAN x2plus: según el autor, entre 1,35 y 1,5 veces más rápida con aproximadamente la mitad de VRAM.

El modelo se distribuye como un único archivo ONNX de 88 MB en fp32, con una arquitectura denominada UnshuffleSR de 22,0 millones de parámetros. Acepta cualquier tamaño de entrada, incluidos tamaños impares, y produce siempre una salida exactamente 2×. Su integración está pensada para herramientas como chaiNNer y para Python con onnxruntime, lo que facilita su uso en pipelines de procesamiento de texturas sin necesidad de dependencias de PyTorch.

Dentro de la familia Texel, 4.5 es la variante rápida: Texel-4.2 obtiene mejor puntuación de calidad global (71,7 frente a 65,0 en el benchmark del autor) pero es aproximadamente el doble de lento. Texel-4.5 compite directamente con Real-ESRGAN x2plus, al que supera en todas las categorías de calidad evaluadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnshuffleSR (pixel-unshuffle a media resolución + cuerpo convolucional de 192 canales y 64 convoluciones + etapa de refinado a resolución completa + PixelShuffle + skip nearest-neighbour) |
| Parametros totales | 22,0 M |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp32 (archivo distribuido); el autor menciona pruebas en fp16 con PyTorch + torch.compile para medición de velocidad |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX (archivo `Texel-4.5_2x_fp32.onnx`, 88 MB) |
| Tamaño del repositorio | 0,1 GB |
| Entrada / salida | float32 `[batch, 3, H, W]` RGB en 0..1; salida `[batch, 3, 2H, 2W]` |
| Factor de escala | 2× fijo |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

La arquitectura UnshuffleSR aplica un pixel-unshuffle a la entrada para que el cuerpo principal del modelo opere a media resolución, con 192 canales y 64 convoluciones. Posteriormente, una etapa de refinado a resolución completa y una operación PixelShuffle generan la salida 2×, complementada con un skip nearest-neighbour. Trabajar a media resolución en el cuerpo es el mecanismo que reduce el coste computacional y el consumo de VRAM.

El entrenamiento se realizó íntegramente sobre texturas de color de *Breath of the Wild* y *Bonelab*, junto con escaneos de materiales CC0 de Poly Haven, con una mezcla aleatoria de degradaciones en las entradas (downscaling, JPEG, BC1, ruido y banding). El proceso consta de dos fases: una base de 60.000 pasos desde cero con pérdida L1 en píxeles y destilación desde Texel-4.2-Base, y una fase de detalle con cuatro fine-tunes encadenados (100.000 pasos en total) destilados desde Texel-4.2 con peso 2-4. Se emplean penalizaciones de perfil de borde por fase para evitar ritmos repetitivos de 2/4/8/16 px y una penalización FFT para suprimir patrones de rejilla inventados.

## Capacidades

- Superresolución 2× de imágenes RGB, con soporte para tamaños de entrada arbitrarios, incluidos impares.
- Eliminación de daños de compresión: rejillas de bloques BC1/DXT, bloqueo JPEG, ruido y banding.
- Reconstrucción de detalle fino de superficie en texturas de color (albedo) y fotografías.
- Procesamiento de texturas tileables mediante wrap-padding manual de 16 px en cada lado, ampliación y recorte de 32 px en cada borde de la salida.
- Inferencia mediante onnxruntime (CPU y CUDA) y en la aplicación chaiNNer sin necesidad de Python.
- No es un modelo multimodal ni de texto: no tiene capacidades de lenguaje, tool calling, agentes ni razonamiento.

## Casos de uso

- Actualización de texturas de mods de videojuegos: ampliación 2× de texturas de color con compresión BC1/DXT previa, restaurando detalle y eliminando la rejilla de bloques de compresión.
- Remasterizado de assets de juegos clásicos: conversión de texturas de baja resolución a dobles de resolución antes de reempaquetarlas en el motor.
- Limpieza de fotografías con artefactos JPEG: recuperación de detalle en imágenes de cámara o descargas comprimidas con calidad q75.
- Pipeline de preprocesado en chaiNNer: integración como nodo Load Model (ONNX) → Upscale Image en flujos sin código para artistas técnicos.
- Generación de texturas tileables para materiales PBR: uso con wrap-padding de 16 px y recorte de 32 px para mantener la continuidad en texturas repetitivas de albedo.
- Procesado por lotes en servidor con onnxruntime y CUDA: ampliación de colecciones de fotografías o texturas con un consumo de VRAM bajo (1,19 GB a 1080p), adecuado para GPUs de gama media.
- Ampliación de fotogramas de vídeo a 1080p: el modelo procesa un fotograma 1920×1080 en unos 318 ms en una RTX 4070 Ti SUPER, lo que permite flujos de mejora de vídeo de baja resolución.

## Benchmarks y rendimiento

El autor publica el Texel Visual Benchmark (TVB) sobre 444 casos de prueba (texturas de *Breath of the Wild* no vistas en entrenamiento, texturas de Poly Haven y fotos DIV2K, cada una en versión limpia, JPEG q75 y BC1). Cada imagen se reduce 2× y se vuelve a ampliar, comparándose con el original en 9 métricas visuales agrupadas en detalle, artefactos, estructura y color. El Visual Score es el porcentaje de comparaciones cara a cara ganadas frente a todos los demás modelos (50 = media).

### Resultados globales

| # | Modelo | Visual Score | Detalle | Artefactos | Estructura | Color | Defecto visible | PSNR |
|---|---|---|---|---|---|---|---|---|
| 1 | Texel-4.2 | 71,7 | 84,0 | 58,5 | 66,0 | 68,2 | 2% | 29,89 dB |
| 2 | Texel-4.5 | 65,0 | 74,0 | 61,7 | 54,0 | 61,1 | 5% | 29,26 dB |
| 3 | Texel-4.1 | 61,8 | 76,2 | 46,9 | 56,4 | 55,3 | 13% | 29,68 dB |
| 4 | Texel-4 | 55,4 | 38,5 | 58,9 | 77,4 | 65,3 | 11% | 31,02 dB |
| 5 | Lanczos | 45,7 | 22,3 | 68,9 | 51,4 | 61,9 | 6% | 29,61 dB |
| 6 | SwinIR-M | 41,4 | 42,1 | 37,0 | 44,9 | 42,5 | 41% | 30,45 dB |
| 7 | Real-ESRGAN x2plus | 40,3 | 44,4 | 57,3 | 22,0 | 25,6 | 5% | 27,39 dB |
| 8 | HAT | 36,4 | 36,5 | 32,0 | 41,2 | 37,2 | 50% | 30,53 dB |
| 9 | HAT-L | 32,3 | 32,0 | 28,7 | 36,8 | 33,0 | 58% | 30,52 dB |

### Texel-4.5 frente a Real-ESRGAN x2plus, por conjunto e input

| Prueba | Texel-4.5 | Real-ESRGAN x2plus | Texel-4.2 |
|---|---|---|---|
| Texturas BotW (no vistas) | 63,3 | 36,5 | 73,5 |
| Texturas Poly Haven (no vistas) | 76,8 (1.º de 9) | 46,5 | 76,4 |
| Fotos DIV2K | 61,1 | 38,7 | 69,8 |
| Input limpio | 56,9 | 22,5 | 64,4 |
| Input JPEG q75 | 69,4 | 53,1 | 77,8 |
| Input BC1 | 68,7 | 45,4 | 72,8 |

Según el autor, Texel-4.5 deja el menor número de bloques de compresión de los modelos probados (puntuación bruta de bloques 0,024, frente a 0,035 de Real-ESRGAN y 0,197 de Texel-4.2).

### Velocidad (RTX 4070 Ti SUPER, 2×, imagen completa, mediana tras calentamiento, solo modelo)

| Entrada | Texel-4.5 | Real-ESRGAN x2plus | Texel-4.2 |
|---|---|---|---|
| 256×256 | 11 ms | 40 ms | 22 ms |
| 512×512 | 40 ms | 62 ms | 93 ms |
| 1024×1024 (textura) | 170 ms | 260 ms | 365 ms |
| 1920×1080 (fotograma) | 318 ms | 429 ms | 723 ms |
| VRAM a 1080p | 1,19 GB | 2,46 GB | 2,49 GB |

En fp32 plano, el autor reporta 818 ms para Texel-4.5 frente a 1091 ms para Real-ESRGAN en un fotograma 1080p.

## Requisitos de hardware

- VRAM estimada: 1,19 GB a 1080p (medido en RTX 4070 Ti SUPER, fp16 con torch.compile); el modelo es de 22,0 M de parámetros y el archivo ONNX ocupa 88 MB en fp32.
- GPUs recomendadas: RTX 4070 Ti SUPER como referencia de las mediciones publicadas; cualquier GPU NVIDIA moderna con CUDA para la ruta CUDAExecutionProvider de onnxruntime.
- Cabe en GPU de consumo: sí, con un consumo de VRAM inferior a 1,2 GB a 1080p, por lo que es apto para GPUs de gama media y entrada.
- Opciones de despliegue: onnxruntime (CPU y CUDA), chaiNNer (nodo Load Model ONNX → Upscale Image). El autor midió también con PyTorch fp16 y torch.compile.
- Latencia y throughput estimados: 11 ms a 256×256, 40 ms a 512×512, 170 ms a 1024×1024 y 318 ms a 1920×1080 en RTX 4070 Ti SUPER (mediana tras calentamiento, sin carga ni guardado de ficheros).
- Uso en CPU: soportado mediante CPUExecutionProvider de onnxruntime, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Escala | Visual Score (TVB) | PSNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Texel-4.5 | 22,0 M | 2× | 65,0 | 29,26 dB | CC0-1.0 | ONNX en Hugging Face |
| Texel-4.2 | no disponible | 2× | 71,7 | 29,89 dB | no disponible en la información | Hugging Face |
| Real-ESRGAN x2plus | no disponible | 2× | 40,3 | 27,39 dB | no disponible en la información | no disponible en la información |
| SwinIR-M | no disponible | 2× | 41,4 | 30,45 dB | no disponible en la información | no disponible en la información |
| HAT / HAT-L | no disponible | 2× | 36,4 / 32,3 | 30,53 / 30,52 dB | no disponible en la información | no disponible en la información |

Criterios de comparación: Texel-4.5 es la opción rápida y de bajo consumo de VRAM; Texel-4.2 es la opción de máxima calidad dentro de la familia Texel; Real-ESRGAN x2plus es la referencia de la comunidad y resulta superada en TVB y velocidad; SwinIR-M, HAT y HAT-L tienen mejor PSNR pero peores puntuaciones visuales y mayor tasa de defectos visibles (41% y 50%/58% respectivamente).

## Limitaciones y advertencias

- La calidad global es inferior a la de Texel-4.2 (65,0 frente a 71,7), sobre todo en estructura (posición exacta de los bordes). Si prima la calidad sobre la velocidad, el autor recomienda Texel-4.2.
- Puede añadir grano: en texturas con ruido fino, como hierba o grava, puede sobreenfocar y generar un grano crujiente. Se recomienda mezclar la salida con un Lanczos simple o usar Texel-4.2.
- Solo RGB: para texturas con transparencia, el canal alfa debe ampliarse por separado (por ejemplo con Lanczos).
- El archivo ONNX no es consciente de tiles: para texturas repetibles hay que aplicar wrap-padding de 16 px por lado y recortar 32 px de cada borde de la salida.
- No debe usarse en normal maps, máscaras u otros mapas de datos, solo en texturas de color (albedo) y fotos.
- Riesgo de alucinación de detalle: el modelo reconstruye detalle fino que puede no existir en el original, con penalizaciones aplicadas para limitar patrones de rejilla inventados.
- Licencia CC0-1.0: sin restricciones conocidas para uso comercial; no obstante, las texturas de *Breath of the Wild* y *Bonelab* usadas en el entrenamiento tienen sus propias condiciones, no detalladas en la información disponible.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta; el proyecto es reciente (creado el 14 de noviembre de 2026) y la cifra de actualización es del 16 de diciembre de 2026.
- No aplica a tareas de texto, visión general ni razonamiento: es exclusivamente un ampliador de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/TheRizzlers/Texel-4.5
- Texel-4.2: https://huggingface.co/TheRizzlers/Texel-4.2
- Archivo del modelo: `Texel-4.5_2x_fp32.onnx` (88 MB, en la raíz del repositorio de Hugging Face)
- Poly Haven (datos de entrenamiento CC0): https://polyhaven.com
- chaiNNer (aplicación compatible): no disponible en la información proporcionada
- onnxruntime (librería de inferencia): no disponible en la información proporcionada
