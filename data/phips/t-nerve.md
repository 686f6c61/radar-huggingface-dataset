# Phips/T-NERVE

## Resumen

T-NERVE es un modelo de superresolucion de video 2x desarrollado por Phips, entrenado con la libreria traiNNer-redux y publicado bajo licencia Apache 2.0. A diferencia de los escaladores de una sola imagen, que procesan cada fotograma de forma independiente, T-NERVE toma 13 fotogramas consecutivos de baja resolucion como contexto y genera unicamente el fotograma central a alta resolucion. Esto elimina el parpadeo de detalle (flickering) y produce texturas temporalmente coherentes entre fotogramas.

El modelo es una red convolucional pura de 1,84 millones de parametros, muy ligera, con forma dinamica y exportable a ONNX, pensada para inferencia en tiempo real a 720p en una RTX 3060. Se inicializo (warm-start) a partir de NERVE, su version de un solo fotograma, mediante inicializacion del fotograma central, de modo que en el paso 0 ambos son equivalentes.

Su relevancia actual radica en que demuestra que la superresolucion temporal coherente no requiere recurrencia, flujo optico ni kernels personalizados: basta una ventana apilada bidireccional de 13 fotogramas con operaciones convolucionales estandar, lo que simplifica el despliegue y el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional estatica bidireccional con ventana apilada (stacked-window), sin recurrencia ni flujo optico |
| Parametros totales | 1,84 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 13 fotogramas consecutivos de entrada; salida del fotograma central |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pretrains/2x_TNERVE_OTF.safetensors`); exportable a ONNX con forma dinamica |

## Arquitectura y entrenamiento

T-NERVE es una red de convoluciones estandar que recibe una ventana de 13 fotogramas consecutivos de baja resolucion y predice el fotograma central escalado 2x. La arquitectura es "stateless": cada ventana se procesa de forma independiente, lo que permite segmentar el video en ventanas seguras respecto a cortes de escena para evitar mezclar contenido de planos distintos. El modelo usa unicamente operaciones estandar (sin flujo optico, sin recurrencia, sin kernels personalizados), un archivo de arquitectura autocontenido y una CLI de inferencia.

El entrenamiento partio de la inicializacion del fotograma central desde el upscaler de una imagen NERVE, seguido de 100.000 iteraciones sobre 823 clips de movimiento moderado y otras 100.000 iteraciones sobre un corpus combinado de 1.350 clips (823 de movimiento moderado y 527 de movimiento alto), todos del dataset FlashVSR_Plus_Dataset (licencia Apache 2.0), publicado como BODY-video-sr-compressed. La funcion de perdida es de tipo FiDeSR, con pesos por pixel derivados de la energia del gradiente de la verdad fundamental y normalizados por la media. La degradacion de entrenamiento simula H.264 temporalmente coherente con ruido. El checkpoint de publicacion se enfoca en PSNR (pretrain sin entrenamiento perceptual ni GAN), aunque el autor menciona variantes adicionales (perceptual y natural) con dietas distintas.

## Capacidades

- Superresolucion de video 2x temporalmente coherente: genera detalle estable entre fotogramas gracias a la ventana de 13 frames.
- Mezcla adaptativa al movimiento: en contenido de movimiento extremo fija el peso en 1,00 (regimen estatico de respaldo anti-ghosting); en contenido tranquilo usa la salida temporal pura de 13 frames.
- Procesamiento por ventanas seguras frente a cortes de escena.
- Exportacion a ONNX con forma dinamica para integracion en cualquier runtime compatible.
- Variantes de distinta dieta de entrenamiento: base (PSNR), perceptual (LPIPS, orientada a rostros y texto mas nitidos) y natural (preservacion de grano, anime, compresion ligera CRF).
- Inferencia en tiempo real: 720p en una RTX 3060.
- No es un modelo de lenguaje: no hace generacion de texto, razonamiento, codigo ni tool calling.

## Casos de uso

- Restauracion y reescalado de archivo de video: aplicar T-NERVE a footage historico o de baja resolucion para obtener 2x sin el parpadeo tipico de los escaladores por fotograma.
- Mejora previa a la distribucion en plataformas: subir un master 720p/1080p comprimido a 1440p/4K antes de subirlo, conservando la estabilidad temporal del detalle.
- Limpieza de grabaciones de vigilancia o camaras de baja calidad: 2x con ventana de 13 frames reduce el ruido de reescalado de una imagen aislada y mantiene estable el detalle entre fotogramas consecutivos.
- Posproduccion de video para creadores de contenido: integrar el modelo ONNX en un pipeline de edicion (por ejemplo FFmpeg o NLEs compatibles) para escalar material rodado en baja resolucion manteniendo consistencia temporal.
- Restauracion de anime y animacion: la variante natural, orientada a preservar grano y line art limpio en contenido con compresion ligera, es adecuada para escalar animacion.
- Procesamiento en tiempo real en hardware consumer: con 1,84 M de parametros y ONNX dinamico, se puede desplegar a 720p en una RTX 3060 para streaming o pipelines en directo.
- Investigacion y desarrollo de modelos de superresolucion temporal: el diseno sin recurrencia ni flujo sirve como baseline reproducible y como punto de partida para entrenar versiones temporales incrementalmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si reporta cifras de rendimiento de inferencia cualitativas y de entrenamiento: 1,84 M de parametros, entrada de 13 fotogramas, formato ONNX de forma dinamica y capacidad de tiempo real a 720p en una RTX 3060. No se detallan PSNR, SSIM ni LPIPS numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; con 1,84 M de parametros el modelo pesa apenas unos pocos MB en FP32, por lo que la memoria dominada por las activaciones de una ventana de 13 fotogramas a 720p es del orden de cientos de MB. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: RTX 3060 como referencia del autor para tiempo real a 720p; cualquier GPU con soporte CUDA/ONNX Runtime o una GPU integrada con aceleracion deberia ser suficiente para inferencia.
- Cabe en GPU consumer: si, claramente; el autor indica tiempo real a 720p en una RTX 3060, y por su tamano es apto para GPUs de gama media y entrada.
- Opciones de despliegue: ONNX Runtime (exportacion ONNX con forma dinamica), traiNNer-redux para entrenamiento e inferencia, y la CLI de inferencia incluida; no se indica compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI (son runtimes de LLM y no aplican a este modelo de vision).
- Latencia y throughput: tiempo real a 720p en RTX 3060 segun el autor; no se proporcionan cifras exactas de FPS, latencia por fotograma ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-NERVE | Convolucional temporal 2x video SR | 1,84 M | 13 fotogramas | Apache 2.0 | Hugging Face (Phips/T-NERVE) |
| NERVE (Phips) | Convolucional 2x imagen SR | No disponible | 1 fotograma | No disponible en la informacion proporcionada | Hugging Face (Phips/NERVE) |
| Bicubico 2x | Interpolacion clasica | 0 | 1 fotograma | N/A | Universal (baseline) |
| FlashVSR | Video SR (familia de dataset) | No disponible | No disponible | Apache 2.0 para el dataset | Hugging Face (dataset Phips/BODY-video-sr-compressed) |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de parametros, contexto ni licencias de FlashVSR ni de otras alternativas de la categoria.

## Limitaciones y advertencias

- Es un modelo de PSNR puro en el checkpoint de publicacion: no hay entrenamiento perceptual ni GAN, por lo que el resultado puede ser mas suave que el de modelos GAN-perceptuales.
- Riesgo de artefactos (ghosting) en contenido de movimiento extremo: el propio autor advierte que en clips violentos la mezcla adaptativa fija el regimen estatico de respaldo, sacrificando la coherencia temporal pura para evitar ghosting.
- El modelo es de primera generacion en la linea temporal del autor, y este advierte explicitamente de que habra cambios y nuevas versiones.
- No hay datos sobre sesgos, idiomas ni cuantizacion.
- El corpus de entrenamiento se limita a clips de movimiento moderado y alto del dataset FlashVSR_Plus_Dataset; el comportamiento en contenido fuera de esa distribucion (por ejemplo, grano intenso, video sintetico o escenas con transiciones complejas) no esta documentado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; no obstante, el modelo utiliza el dataset FlashVSR_Plus_Dataset, tambien Apache 2.0, por lo que no hay restricciones de licencia conocidas, pero no se dispone de terminos adicionales verificados en la informacion proporcionada.
- No se dispone de benchmarks cuantitativos, por lo que las afirmaciones de calidad son cualitativas (videos de demostracion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phips/T-NERVE
- Modelo NERVE (base para warm-start): https://huggingface.co/Phips/NERVE
- Dataset de entrenamiento BODY-video-sr-compressed: https://huggingface.co/datasets/Phips/BODY-video-sr-compressed
- Demo comparativa T-NERVE vs bicubico (clips de muestra): https://huggingface.co/Phips/T-NERVE/resolve/main/examples/tnerve_vs_bicubic_auto_inputclip.mp4
- Demo FlashVSR: https://huggingface.co/Phips/T-NERVE/resolve/main/examples/flashvsr_auto_inputclip.mp4
- Repositorio de entrenamiento traiNNer-redux: no disponible en la informacion proporcionada
