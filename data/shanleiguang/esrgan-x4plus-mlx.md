# shanleiguang/esrgan-x4plus-mlx

## Resumen

esrgan-x4plus-mlx es una conversión del modelo de superresolución Real-ESRGAN x4plus al formato nativo de MLX, el framework de Apple para ejecutar redes neuronales sobre silicio de Apple (M1, M2, M3, M4). Lo publica el usuario shanleiguang y no entrena nada nuevo: reproduce los mismos pesos del release oficial de xinntao/Real-ESRGAN, reorganizados con el layout de canales que esperan las convoluciones de MLX (channels last, OHWC) y convertidos a fp16.

El modelo resuelve un problema concreto: escalar imágenes por un factor de 4 con calidad perceptual, reconstruyendo detalles en lugar de interpolar píxeles. Con 16,7 millones de parámetros y 32 MB en fp16, es lo bastante pequeño como para ejecutarse en local en un Mac sin cuantización ni pérdida medible de fidelidad respecto a la implementación de referencia en PyTorch.

Su relevancia actual es de nicho pero clara: permite integrar un paso de upscaling en aplicaciones nativas de Apple Silicon sin depender de PyTorch ni de la GPU. La model card indica que lo usa la app Clutcha como paso opcional de escalado tras la generación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (red residual densa, superresolucion x4) |
| Parametros totales | 16,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp16 (sin cuantizacion; el autor indica que no aporta beneficio a este tamano) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (fp16, conv weights OHWC, 702 tensores) |

## Arquitectura y entrenamiento

RRDBNet es la red de Real-ESRGAN: un generador basado en bloques residuales densos (RRDB) con conexiones residuales multiples, disenado originalmente para superresolucion x4. Esta version no reentrena ni modifica los pesos; solo cambia el layout de memoria (de NCHW a NHWC/OHWC) y el dtype a fp16 para que MLX ejecute las convoluciones de forma eficiente. El repositorio incluye model.json con la procedencia, el recuento de parametros y el sha256, ademas de SHA256SUMS para verificar la descarga.

El entrenamiento es el del release oficial de Real-ESRGAN, que combina una perdida adversarial (GAN) con una perdida perceptual para favorecer la nitidez y la reconstruccion de texturas. La model card no detalla el dataset ni el numero de pasos. La fidelidad respecto a la implementacion de referencia en PyTorch se verifico con coseno de similitud 1.000000 y una desviacion maxima de 0,0002 atribuida al redondeo de fp16.

## Capacidades

- Superresolucion de imagen x4 con reconstruccion de detalle (upscaling perceptual).
- Procesamiento por tiles con solapamiento de 16 px para controlar el pico de memoria.
- Escalado x2 implementado como x4 seguido de un downscale Lanczos, que segun el autor supera a una red nativa x2.
- Entrada y salida en NHWC, float16, valores normalizados en el rango 0 a 1.
- Ejecucion nativa en Apple Silicon mediante MLX.
- No soporta tool calling, agentes, texto ni vision de alto nivel: es exclusivamente image-to-image.
- No dispone de capacidades multilingues (no aplica).

## Casos de uso

- Upscaling en apps nativas de macOS/iOS: integrar el paso x4 en una app de edicion o generacion de imagenes usando MLX directamente, sin arrastrar PyTorch ni CUDA. Es el caso real documentado (Clutcha).
- Postprocesado de imagenes generadas por IA: aplicar el escalado tras un modelo de difusion para obtener salidas de 2048² o 4096² a partir de 512² o 1024², con tiempos de 1,2 a 5 s en un M4 Max.
- Restauracion de fotografia antigua o de baja resolucion: reconstruir texturas perdidas en escaneos o capturas de baja calidad antes de imprimir.
- Preparacion de assets para impresion o pantallas de alta densidad: subir resolucion de material grafico sin interpolar, manteniendo bordes nitidos.
- Mejora de miniaturas y capturas en pipelines de contenido: procesar lotes de imagenes pequenas en local con un consumo de memoria de alrededor de 1,3 GB.
- Prototipado e investigacion en Apple Silicon: banco de pruebas para comparar tecnicas de superresolucion en MLX sin reescribir el modelo en PyTorch.
- Escalado por lotes en un Mac de sobremesa: al ser un modelo de 32 MB y fp16, permite procesar muchas imagenes en serie sin agotar memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la informacion disponible. La model card solo aporta datos de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| Similitud coseno frente a referencia PyTorch | 1.000000 |
| Desviacion maxima | 0.0002 (por redondeo fp16) |
| Entrada 512², salida 2048² (M4 Max, tiles 256 px, solape 16 px) | 1,21 s, pico 1,27 GB |
| Entrada 768², salida 3072² | 2,81 s, pico 1,41 GB |
| Entrada 1024², salida 4096² | 5,08 s, pico 1,41 GB |
| Pico sin tiling a 512² | 2,4 GB |

## Requisitos de hardware

- VRAM/memoria unificada: alrededor de 1,3 a 1,4 GB con tiling a 256 px; hasta 2,4 GB en una sola pasada a 512².
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Los tiempos citados corresponden a un M4 Max.
- Cabe en cualquier Mac con Apple Silicon: el modelo pesa 32 MB y el pico de memoria depende del tamano de imagen, no del modelo.
- Opciones de despliegue: MLX (libreria mlx) directamente; no hay versiones GGUF, ONNX ni para vLLM/llama.cpp, ya que no es un modelo de lenguaje.
- Latencia y throughput: 1,21 s para 512² a 2048², 5,08 s para 1024² a 4096² en M4 Max con fp16 y tiles de 256 px.

## Comparativa con modelos similares

| Modelo | Parametros | Factor de escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esrgan-x4plus-mlx | 16,7 M | x4 (y x2 via downscale) | safetensors fp16, MLX | BSD-3-Clause | Hugging Face (este repo) |
| Real-ESRGAN x4plus (xinntao) | 16,7 M | x4 | PyTorch (.pth) | BSD-3-Clause | GitHub oficial |
| Otros upscalers MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas MLX comparables en la busqueda proporcionada. Frente al original de xinntao, la diferencia es el layout y el runtime (MLX frente a PyTorch), no los pesos ni la calidad.

## Limitaciones y advertencias

- Solo realiza upscaling de imagen; no genera texto, no razona y no soporta tool calling.
- Al ser un modelo GAN, puede introducir artefactos o texturas inventadas en zonas con poco detalle o ruido; conviene revisar las salidas en contextos donde la fidelidad literal sea critica.
- La desviacion de 0,0002 respecto a PyTorch es pequena pero no nula; para pipelines que exijan reproducibilidad exacta hay que tenerlo en cuenta.
- El tiling con solape de 16 px puede producir costuras visibles en imagenes con bordes muy marcados si el solape no se ajusta.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y las condiciones; hay que revisar LICENSE y NOTICE del repositorio.
- El repositorio figura con 0 descargas y 0 likes: es una publicacion reciente y sin validacion de la comunidad, por lo que conviene verificar la integridad con SHA256SUMS antes de usarlo en produccion.
- No hay informacion sobre sesgos ni sobre el dataset de entrenamiento original en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanleiguang/esrgan-x4plus-mlx
- Repositorio oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Modelo base en Hugging Face: https://huggingface.co/xinntao/Real-ESRGAN
- App Clutcha (mencionada en la model card): https://apps.apple.com/
