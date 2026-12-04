# WaveCut/Kandinsky-ImageSR-2.0-OrbitQuant-W4A8

## Resumen

Kandinsky-ImageSR-2.0-OrbitQuant-W4A8 es una version cuantizada del modelo de superresolucion de imagenes Kandinsky ImageSR 2.0 desarrollado por KandinskyLab, publicada por el usuario WaveCut. Se trata de un modelo de difusion para image-to-image que restaura una imagen a su tamano original (x1) o la reescala x2 y x4 en teselas de salida de 1024 pixeles, con un paso de transformer por tesela. La cuantizacion reduce el peso de descarga de 8,1 GB a 2,2 GB manteniendo la calidad de salida respecto al original en BF16.

La relevancia de esta version radica en su eficiencia: sobre una RTX 5090, un reescalado x4 de 1024x1024 a 4096x4096 tarda 4,67 s con un pico de memoria de 5,96 GiB, frente a los 8,53 s y 10,36 GiB del original en BF16 compilado. Esto permite ejecutar superresolucion de alta calidad en GPUs de consumo con requisitos de VRAM notablemente menores.

El modelo emplea pesos de 4 bits con activaciones de 8 bits (W4A8), con redondeo GPTQ calibrado sobre 14 imagenes DIV2K ajenas al conjunto de evaluacion. El VAE de FLUX.1 conserva sus pesos originales, aunque OrbitQuant 0.19.0 ejecuta sus convoluciones resnet y su upsampling como kernels INT8. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con transformer (Kandinsky ImageSR 2.0); cuantizacion W4A8 sobre transformer y VAE INT8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | W4A8 (4 bits en pesos, 8 bits en activaciones), GPTQ, INT8 en VAE; tambien disponible en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers); repo de 2,2 GB |

## Arquitectura y entrenamiento

El modelo base Kandinsky ImageSR 2.0 es un modelo de difusion para superresolucion de imagenes que opera en teselas de salida de 1024 pixeles, con un paso de transformer por tesela. Esta version cuantizada mantiene la arquitectura del original pero sustituye los pesos del transformer por codigos de 4 bits seleccionados mediante redondeo GPTQ, con activaciones de 8 bits. La calibracion GPTQ se realizo sobre 14 imagenes DIV2K que no forman parte del conjunto de evaluacion, lo que evita fuga de datos en la medicion de calidad.

El VAE, heredado de FLUX.1, conserva sus pesos originales en BF16 por defecto, aunque el runtime de OrbitQuant 0.19.0 puede ejecutar sus convoluciones resnet y su upsampling como kernels INT8 (opcion por defecto en esta release). El pipeline expone los mismos argumentos que el modelo original: `upscale_factor` (1, 2 o 4) y `creativity` (0 a 8, por defecto 4), que controla la fuerza de denoising calibrada para cada escala. La cuantizacion no requiere reentrenamiento del modelo base.

## Capacidades

- Superresolucion de imagenes con factores x1 (restauracion al mismo tamano), x2 y x4, con salida en teselas de 1024 pixeles.
- Restauracion de detalle en imagenes degradadas: el modo x1 aplica un denoising calibrado para recuperar nitidez sin cambiar la resolucion.
- Generacion image-to-image dentro del pipeline `KandinskyImageSRPipeline` de diffusers.
- Control de creatividad mediante el parametro `creativity` (0 a 8) para ajustar el equilibrio entre fidelidad y regeneracion de detalle.
- Ejecucion con VAE en BF16 o INT8 segun preferencia de calidad o rendimiento.
- No soporta tool calling, agentes, texto ni audio: es un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion de fotografias antiguas o degradadas: con `upscale_factor=1` y un `creativity` moderado, el modelo recupera detalle y reduce ruido en imagenes de baja calidad sin alterar su resolucion, util para archivos y digitalizaciones.
- Reescalado de material grafico para impresion: un x4 sobre una imagen de 1024x1024 produce una salida de 4096x4096 en 4,67 s en una RTX 5090, adecuado para preparar assets de alta resolucion en flujos de produccion.
- Mejora de fotogramas de video: al procesar teselas de 1024 pixeles con un solo paso de transformer por tesela, el modelo puede integrarse en pipelines de restauracion o reescalado de video fotograma a fotograma.
- Preparacion de datasets de vision artificial: el modo x1 permite normalizar y restaurar imagenes de entrenamiento con ruido o compresion JPEG agresiva, mejorando la calidad del dataset sin cambiar dimensiones.
- Ampliacion de miniaturas y capturas de pantalla: capturas de baja resolucion pueden reescalarse x2 o x4 para su uso en documentacion, presentaciones o interfaces, con tiempos de 1,66 s (x2) y 4,67 s (x4) en RTX 5090.
- Despliegue en GPUs de consumo: con un pico de 5,96 GiB para x4, el modelo cabe en GPUs de 8 GB o mas, lo que permite ofrecer superresolucion como servicio local o en estaciones de trabajo sin GPUs de datacenter.
- Restauracion de ilustraciones y material grafico digital: el modo x1 con `creativity` alto regenera detalle en ilustraciones comprimidas o reescaladas previamente, util en flujos de diseno grafico.

## Benchmarks y rendimiento

Evaluacion sobre 12 imagenes de validacion DIV2K (0801 a 0867, cada sexta imagen) en tres escalas, con `creativity=4` y la misma semilla. LPIPS (AlexNet) y PSNR comparados con la imagen de alta resolucion (ground truth) y con la salida del original en BF16.

| Variante | LPIPS vs ground truth ↓ | PSNR vs ground truth (dB) ↑ | LPIPS vs BF16 ↓ | PSNR vs BF16 (dB) ↑ |
|---|---:|---:|---:|---:|
| Original BF16 | 0,1684 | 25,51 | — | — |
| W4A8 transformer, redondeo al mas cercano, VAE BF16 | — | — | 0,0158 | 37,28 |
| W4A8 transformer, GPTQ, VAE BF16 | 0,1686 | 25,51 | 0,0079 | 41,05 |
| Esta release: GPTQ, VAE INT8 | 0,1687 | 25,49 | 0,0107 | 38,04 |

Desglose por escala (12 imagenes por escala), LPIPS / PSNR (dB):

| Escala | Original BF16 vs ground truth | Esta release vs ground truth | Esta release vs BF16 |
|---|---:|---:|---:|
| x4 | 0,2227 / 22,72 | 0,2240 / 22,71 | 0,0227 / 32,35 |
| x2 | 0,1299 / 25,73 | 0,1300 / 25,69 | 0,0070 / 37,45 |
| x1 | 0,1526 / 28,08 | 0,1523 / 28,06 | 0,0026 / 44,31 |

Rendimiento en una RTX 5090 (32 GB, limite de 600 W), Torch 2.12.1, CUDA 13.0, recorte de 1024x1024 de DIV2K 0801, `creativity=4`:

| Configuracion | Tiempo | Pico de memoria |
|---|---:|---:|
| Esta release, x4 (1024 a 4096) | 4,67 s | 5,96 GiB |
| Original BF16 compilado, x4 | 8,53 s | 10,36 GiB |
| Esta release, x2 | 1,66 s | no disponible |
| Original BF16, x2 | 3,03 s | no disponible |
| Esta release, x1 | 0,21 s | no disponible |
| Original BF16, x1 | 0,41 s | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 5,96 GiB en x4 sobre RTX 5090 con el runtime INT8; el original en BF16 requiere 10,36 GiB para la misma tarea.
- GPU recomendadas: RTX 5090 (configuracion de referencia probada); GPUs NVIDIA con soporte de CUDA 13.0 y al menos 8 GB de VRAM para x4.
- Cabe en GPUs de consumo: si, con 8 GB o mas de VRAM para x4; el modo x1 y x2 requiere menos memoria (valores no disponibles en la informacion).
- Opciones de despliegue: runtime propio `kandinsky_image_sr` 1.1.1 junto con OrbitQuant 0.19.0 y Diffusers 0.43.0, sobre Torch 2.12.1 y CUDA 13.0 en Linux con Python 3.12. Tambien existe una version GGUF del modelo original en el repo de KandinskyLab.
- Latencia y throughput: x4 en 4,67 s, x2 en 1,66 s y x1 en 0,21 s en RTX 5090. La primera llamada de cada nuevo layout de tesela requiere compilacion de kernels Triton: 124 s con cache vacia y 14 s con cache previa de otro proceso; la opcion `--warmup` ejecuta la imagen una vez antes de la medicion.
- Reproducibilidad: dos procesos que reescalaron la misma imagen generaron archivos PNG identicos byte a byte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta release (W4A8) | no disponible | no aplica | x4 en 4,67 s / 5,96 GiB en RTX 5090 | MIT | Hugging Face, 2,2 GB |
| Kandinsky ImageSR 2.0 original (BF16) | no disponible | no aplica | x4 en 8,53 s / 10,36 GiB en RTX 5090 | MIT | Hugging Face, 8,1 GB |
| Kandinsky-ImageSR-2.0-GGUF | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Otros modelos de superresolucion (p. ej. Real-ESRGAN, SwinIR) | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparacion con otros modelos de superresolucion no esta disponible en la informacion proporcionada; solo se dispone de los datos del modelo original y de su variante GGUF.

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: no procesa texto, audio ni soporta tool calling, agentes o razonamiento multi-paso.
- La cuantizacion introduce una desviacion respecto al original en BF16 (LPIPS 0,0107 frente a la salida BF16), pequena pero no nula; para maxima fidelidad puede usarse el VAE en BF16 (`int8_vae=False` o `--bf16-vae`), que reduce la desviacion a 0,0079.
- El calibrado GPTQ uso solo 14 imagenes DIV2K; el comportamiento en dominios muy distintos (medico, satelital, artistico) no esta evaluado en la informacion disponible.
- Requiere Linux, Python 3.12, Torch 2.12.1 y CUDA 13.0; el stack probado es especifico y puede no funcionar en otras combinaciones de versiones.
- La primera llamada con un nuevo layout de tesela compila kernels Triton y puede tardar hasta 124 s con cache vacia; en produccion conviene usar `--warmup` o precalentar la cache.
- No se han publicado datos sobre sesgos, alucinacion visual (artefactos generados) ni comportamiento en idiomas, ya que el modelo no procesa lenguaje.
- La licencia MIT permite uso comercial, pero el modelo base y el VAE de FLUX.1 pueden tener condiciones adicionales que conviene verificar en sus repositorios originales.
- El repo tiene 15 descargas y 0 likes en el momento de la consulta: es una publicacion reciente con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Kandinsky-ImageSR-2.0-OrbitQuant-W4A8
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Version GGUF del original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Repositorio de OrbitQuant: https://github.com/iamwavecut/OrbitQuant
