# TheRizzlers/Texel-4.1

## Resumen

Texel-4.1 es un modelo de superresolucion 2x especializado en texturas de videojuegos, desarrollado por TheRizzlers como una variante orientada al detalle de Texel-4. Su objetivo es restaurar texturas comprimidas con dano de bloque (BC1/DXT, JPEG) y ruido, reconstruyendo grano de superficie fino en lugar de suavizarlo, algo relevante para materiales como grava, roca o tierra.

A diferencia de los upscalers genericos orientados a fotografia, Texel-4.1 prioriza la percepcion de detalle sobre la fidelidad pixel a pixel, sacrificando alrededor de 1,5 dB de PSNR frente a Texel-4 a cambio de una energia de detalle de 0,92 frente a 0,52 (donde 1,0 equivale a la textura original). Se distribuye como un unico archivo ONNX de 48 MB con arquitectura ResSR y 11,97 millones de parametros, ejecutable tanto en chaiNNer como en onnxruntime sobre CPU o GPU CUDA.

Su relevancia actual reside en el flujo de remasterizacion de assets: permite recuperar texturas de juegos clasicos o comprimidos de forma automatica, sin dependencias de Python, con licencia CC0 1.0 y sin introducir patrones de rejilla repetitivos, un problema habitual en los modelos generativos de superresolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResSR: CNN residual con PixelShuffle y skip nearest-neighbour; 128 canales, 80 convoluciones |
| Parametros totales | 11,97 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible; se distribuye en fp32 |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | CC0 1.0 (dominio publico) |
| Formato de pesos | ONNX (archivo unico `Texel-4.1_2x_fp32.onnx`, 48 MB) |
| Factor de escala | 2x exacto, cualquier tamano de entrada |
| Entrada / salida | float32 `[batch, 3, H, W]` RGB 0..1 / `[batch, 3, 2H, 2W]` |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

Texel-4.1 emplea la misma arquitectura que Texel-4: ResSR, una red convolucional residual con 128 canales, 80 capas de convolucion y 11,97 millones de parametros. El muestreo ascendente se realiza mediante PixelShuffle combinado con un skip de tipo nearest-neighbour, lo que permite reconstruir detalle de alta frecuencia sin ampliar el coste computacional de forma cuadratica.

El modelo parte de Texel-4 y se afina durante 10.000 pasos con una funcion de recompensa orientada al detalle: matrices de Gram de estadisticas de textura extraidas de VGG19, distancia de caracteristicas VGG y perdida L1 sobre pixeles. Los recortes de entrenamiento priorizan parches de textura con mucha informacion, y las entradas incorporan dano severo de BC1 y JPEG para acercarse a archivos reales de juego. Ademas, se aplica una penalizacion FFT para evitar que el modelo invente patrones de rejilla repetitivos. Los datos de entrenamiento incluyen texturas de *The Legend of Zelda: Breath of the Wild* y *Bonelab*, junto con fotografias de DIV2K; ninguno de esos datos se distribuye con el modelo.

## Capacidades

- Superresolucion 2x exacta de texturas de color (albedo) de videojuegos con cualquier resolucion de entrada.
- Eliminacion de artefactos de compresion: bloques BC1/DXT, blocking JPEG y ruido.
- Reconstruccion de grano de superficie fino (grava, roca, tierra) frente al suavizado tipico de upscalers clasicos.
- Entrada y salida RGB en float32 normalizada en 0..1; soporte de batch.
- Ejecucion via ONNX Runtime con proveedores CUDA y CPU, o mediante chaiNNer sin programar.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales: es un modelo puramente de imagen a imagen.
- No procesa mapas de normales, mascaras ni otros data maps; para transparencias debe upscalarse el canal alfa por separado (por ejemplo con Lanczos).

## Casos de uso

- Remasterizacion de texturas de juegos clasicos: aplicando Texel-4.1 a assets comprimidos en BC1/DXT se pasa de 512x512 a 1024x1024 con grano reconstruido, util cuando el material original ya no esta disponible en alta resolucion.
- Limpieza de albedos danados por JPEG: texturas almacenadas como imagenes JPEG con blocking pueden recuperarse antes de integrarlas en un motor, evitando el aspecto suavizado de un filtro bicubico.
- Pipeline automatizado de assets en chaiNNer: usando los nodos Load Model (ONNX) y Upscale Image se puede escalar en lote una carpeta completa de texturas sin escribir codigo ni instalar Python.
- Integracion en exportadores propios con onnxruntime: el modelo puede embeberse en una herramienta de build de assets que ejecute inferencia sobre CUDA o CPU con el mismo binario de 48 MB.
- Texturas en tile (materials repetibles): aplicando el procedimiento de wrap-pad de 16 px, upscale y recorte de 32 px en cada borde, se obtienen materiales sin costuras y sin patrones de rejilla, algo que el modelo evita por su penalizacion FFT.
- Prototipado de assets en estudios pequenos: al ser un archivo ONNX de 48 MB con licencia CC0, se puede desplegar en estaciones con GPU consumer (RTX 3060/4090) o incluso en CPU para pruebas de concepto.
- Mejora de vistas previas de texturas en visores o catalogs: escalar albedos a 2x para renderizados de inspeccion rapida sin alterar el asset original.

## Benchmarks y rendimiento

Evaluacion sobre 83 texturas de terreno de *Breath of the Wild*, reducidas 2x y reconstruidas al tamano original. La "distancia perceptiva" compara caracteristicas VGG19 (menor es mejor) y "detalle" mide la energia de detalle fino relativa a la textura real, donde 1,0 equivale a igual detalle.

| Metodo | PSNR | Distancia perceptiva ↓ | Detalle | Desplazamiento de color |
|---|---|---|---|---|
| Lanczos | 33,98 dB | 0,697 | 0,30 | 0,1/255 |
| Texel-4 | **35,46 dB** | 0,599 | 0,52 | 0,3/255 |
| **Texel-4.1** | 33,94 dB | **0,538** | **0,92** | 0,5/255 |
| Real-ESRGAN x2plus | 30,00 dB | 0,834 | 0,60 | 8,2/255 |

Sobre 100 fotografias de DIV2K, Texel-4.1 obtiene 30,60 dB frente a 27,17 dB de Real-ESRGAN x2plus y conserva 0,95 del detalle real frente a 0,73. En uso real (texturas de 1024² escaladas a 2048², sin reduccion previa), el pico de patron de rejilla es de 23–60, frente a unos 20 en Texel-4 y 244–331 en Real-ESRGAN, es decir, Texel-4.1 no anade patrones repetitivos visibles.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 48 MB en fp32 y 11,97 M de parametros; no se han publicado mediciones de VRAM, pero el peso y las activaciones son muy reducidos y cabe holgadamente en cualquier GPU moderno, incluso en numerosamente pequenos. La memoria dominante es la de las activaciones, que crece con H x W; con procesado por imagenes de 1024² o 2048² es manejable, y con tiles grandes puede escalarse por trozos.
- GPUs recomendadas: cualquier GPU con soporte CUDA (el autor muestra el proveedor CUDAExecutionProvider), incluidas RTX 3060, RTX 4090, A100 o H100. Tambien funciona en CPU con CPUExecutionProvider.
- Consumer GPU: si, encaja en cualquier GPU consumer con al menos unos cientos de MB libres; el cuello de botella es el ancho de banda y el numero de operaciones, no la memoria.
- Opciones de despliegue: onnxruntime (CUDA o CPU) y chaiNNer mediante Load Model + Upscale Image. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput: no disponible (no hay datos publicados). El modelo tiene 80 convoluciones a 128 canales, coste moderado para un 2x con PixelShuffle, pero no se aportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Texel-4.1 | 11,97 M | 2x | Detalle de texturas de juego | CC0 1.0 | ONNX, 48 MB |
| Texel-4 | 11,97 M | 2x | Fidelidad pixel a pixel, tambien fotos | CC0 1.0 (segun el repositorio del autor) | ONNX, repo Hugging Face |
| Real-ESRGAN x2plus | No disponible en la informacion | 2x | Superresolucion generativa general | No disponible en la informacion | No disponible en la informacion |
| Lanczos (referencia) | 0 | 2x | Filtro clasico de interpolacion | No aplica | Uso libre |

Frente a Texel-4, Texel-4.1 gana en distancia perceptiva (0,538 frente a 0,599) y en detalle (0,92 frente a 0,52) pero pierde unos 1,5 dB de PSNR (33,94 frente a 35,46 dB) y se recomienda Texel-4 para fotos o cuando importa el PSNR. Frente a Real-ESRGAN x2plus, Texel-4.1 es superior en la evaluacion de texturas (PSNR 33,94 frente a 30,00 dB, menos desplazamiento de color 0,5/255 frente a 8,2/255) y en fotos DIV2K (30,60 frente a 27,17 dB), y no introduce patrones de rejilla repetitivos (pico 23–60 frente a 244–331).

## Limitaciones y advertencias

- El PSNR es aproximadamente 1,5 dB inferior al de Texel-4: parte del grano anadido es plausible pero no coincide con el original, por lo que no es adecuado cuando se exige fidelidad exacta.
- En fotografias el autor recomienda Texel-4; Texel-4.1 esta optimizado para texturas de juego.
- Solo acepta RGB: no procesa transparencias; el canal alfa debe tratarse por separado (Lanczos, por ejemplo).
- No debe usarse sobre normal maps, mascaras ni data maps: solo texturas de color.
- No es tile-aware: para materiales repetibles hay que aplicar wrap-pad de 16 px y recorte de 32 px en la salida.
- Los datos de entrenamiento incluyen texturas con copyright de Nintendo (*Breath of the Wild*) y Stress Level Zero (*Bonelab*), ademas de DIV2K; los pesos son CC0 pero el proyecto no esta afiliado ni respaldado por dichas empresas.
- No hay informacion sobre sesgos, comportamiento con texturas no presentes en el dominio de entrenamiento o posibles artefactos fuera de los casos evaluados.
- Las mediciones de rendimiento se limitan a los conjuntos de evaluacion del autor (83 texturas de BoTW y 100 fotos DIV2K); no hay benchmarks independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheRizzlers/Texel-4.1
- Version orientada a fidelidad: https://huggingface.co/TheRizzlers/Texel-4
- Paper, blog, demo y otros enlaces: no disponible.
