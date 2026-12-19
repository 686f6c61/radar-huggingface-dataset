# Yesianrohn/OpenOCRv2-TensorRT

## Resumen

OpenOCRv2-TensorRT es una distribucion optimizada para inferencia en GPU NVIDIA del modelo OpenOCRv2, un sistema OCR de extremo a extremo que integra deteccion de texto, reconocimiento, ordenacion por layout y deduplicacion en una sola llamada. Lo publica el usuario Yesianrohn como derivado cuantizado del modelo base Yesianrohn/OpenOCRv2, con soporte para TensorRT 10.x y cuantizacion en FP32, FP16, INT8 e INT4.

El paquete se distribuye como rueda de Python (`openocrv2_tensorrt`) que carga motores TensorRT precompilados o los construye en local a partir de grafos ONNX. El autor reporta en una RTX 3090 un rendimiento medio de 28,43 ms por pagina en modo CTC INT8 tras el calentamiento, con un P95 de 58,98 ms sobre un subconjunto de 240 paginas, y un tamano de descarga de 45,07 MiB para los ficheros CTC INT4 precompilados.

Su relevancia radica en que ofrece un pipeline OCR completo y desplegable con una API unica, con dos variantes de reconocimiento (CTC, no autorregresiva, y AR, autorregresiva) y cuatro niveles de precision, lo que permite ajustar latencia, memoria y calidad segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas (detector de texto y reconocedor) con variantes CTC y AR; no se detalla la arquitectura interna de las redes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8, INT4 (tanto en CTC como en AR) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT precompilados y grafos ONNX; runtime distribuido como wheel de Python |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de OpenOCRv2 orientado a despliegue con TensorRT. El pipeline ejecuta deteccion de texto, reconocimiento, ordenacion por layout y deduplicacion en una unica llamada. El reconocimiento admite dos modos: CTC (no autorregresivo, mas rapido) y AR (autorregresivo). Cada modo se ofrece en cuatro precisiones (FP32, FP16, INT8, INT4).

El runtime comprueba la GPU activa y la pila de software: en un sistema compatible con los motores precompilados (Linux x86-64, RTX 3090, CUDA 11 y TensorRT 10.8.0.43) los carga directamente; en otras configuraciones soportadas descarga los grafos ONNX con sus pesos y parametros de cuantizacion y construye y cachea los motores TensorRT en la GPU destino. No se proporcionan datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni si hubo tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Deteccion de texto en imagenes y reconocimiento optico de caracteres en un solo pipeline.
- Dos modos de reconocimiento: CTC (rapido, no autorregresivo) y AR (autorregresivo).
- Ordenacion del texto en orden de lectura mediante layout (`reading_order="layout"`).
- Deduplicacion de regiones detectadas (`deduplicate=True`).
- Filtrado por umbral de confianza configurable (`drop_score`, por defecto 0,60 en CTC y 0,55 en AR).
- Procesamiento por lotes de paginas (`ocr_batch` con `page_batch`).
- Entradas flexibles: rutas de imagen, bytes codificados, imagenes PIL o arrays uint8 RGB (con opcion `color="bgr"` para imagenes OpenCV).
- Salida estructurada: texto en orden de lectura y, por region, texto, puntuacion de reconocimiento y coordenadas del cuadrilatero.
- Carga separada de detector y reconocedor mediante `load_models`.
- No se documentan capacidades de tool calling, agentes, razonamiento o multilingues.

## Casos de uso

- Digitalizacion masiva de documentos: el pipeline procesa paginas completas con deteccion, reconocimiento y ordenacion en una llamada, con latencias de decenas de milisegundos por pagina en GPU, adecuado para lotes de cientos o miles de paginas.
- Extraccion de texto en flujos de archivo y gestion documental: la salida incluye coordenadas por region, lo que permite reconstruir la estructura de la pagina y asociar cada fragmento a su posicion.
- Procesamiento por lotes en servidores con GPU: `ocr_batch` con `page_batch` permite encolar varias paginas y amortizar el coste de inicializacion de los motores.
- Despliegue en entornos con restricciones de memoria: la variante CTC INT4 ocupa 45,07 MiB en descarga, lo que facilita su inclusion en imagenes de contenedor o dispositivos con poco espacio.
- Integracion en aplicaciones Python existentes: la API se instala como wheel y acepta imagenes PIL, arrays de OpenCV o bytes, lo que simplifica su incorporacion a pipelines ya escritos en Python.
- Escenarios de baja latencia en tiempo real: el modo CTC INT8, con 28,43 ms de media por pagina en RTX 3090, es adecuado para captura y lectura de documentos en flujos interactivos.
- Extraccion de texto de capturas o fotos en aplicaciones de escritorio: la entrada admite arrays RGB uint8 y rutas de archivo, por lo que puede conectarse directamente a la salida de camaras o capturadores.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a una RTX 3090 con el perfil CTC INT8, medidos tras el calentamiento sobre un subconjunto de 240 paginas:

| Metrica | Valor |
|---|---|
| Latencia media por pagina (CTC INT8) | 28,43 ms |
| Latencia P95 (CTC INT8) | 58,98 ms |
| Tamano de descarga de ficheros CTC INT4 precompilados | 45,07 MiB |
| Tiempo de construccion y carga de CTC INT8 (prueba offline) | ~215 s |
| Tiempo de carga desde cache de motor | ~0,37 s |

No se han publicado resultados de benchmarks de calidad (precision, recall, CER/WER) en la informacion disponible. El autor indica que otros modelos de GPU aun no se han probado en hardware.

## Requisitos de hardware

- GPU NVIDIA con capacidad de computo 7.5 o superior.
- Linux x86-64 y Python 3.10 o posterior.
- TensorRT 10.x a partir de 10.8, con compilaciones de cuBLAS y NVRTC compatibles con la GPU y el driver, y la misma version mayor de CUDA.
- Los motores precompilados estan probados para RTX 3090 con CUDA 11 y TensorRT 10.8.0.43; en otras configuraciones soportadas se construyen en local (la primera compilacion puede tardar varios minutos; ~215 s medidos para CTC INT8).
- La precision y el soporte de operadores varian segun el dispositivo; se recomienda consultar las matrices de soporte de TensorRT y CUDA.
- Opciones de despliegue: runtime propio `openocrv2_tensorrt` sobre TensorRT, con motores precompilados o construidos a partir de ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- VRAM estimada: no disponible de forma explicita; el tamano de descarga de los ficheros CTC INT4 es de 45,07 MiB y el repositorio completo ocupa 1,0 GB.
- Latencia y throughput: 28,43 ms de media y 58,98 ms de P95 por pagina en RTX 3090 con CTC INT8; no se reportan datos de throughput agregado ni de otras GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia interna es el modelo base Yesianrohn/OpenOCRv2, del que este repositorio es un derivado cuantizado para TensorRT; no se dispone de cifras del modelo base para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo se ha validado en hardware RTX 3090; el resto de GPU NVIDIA soportadas no se han probado en hardware, por lo que el rendimiento y la compatibilidad de operadores pueden variar.
- Los motores precompilados solo cargan en configuraciones compatibles (Linux x86-64, RTX 3090, CUDA 11, TensorRT 10.8.0.43); en otros casos es necesario compilar en local, con tiempos de inicializacion de varios minutos.
- La primera compilacion de kernels CUDA en cada proceso anade latencia de arranque.
- No se documentan idiomas soportados ni metricas de calidad del reconocimiento, lo que impide evaluar su adecuacion a alfabetos o dominios concretos.
- No se detallan sesgos conocidos ni tasas de error; al ser un sistema OCR, los errores de reconocimiento en texto degradado, manuscrito o baja resolucion son un riesgo esperable, aunque no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de las dependencias de NVIDIA (TensorRT, CUDA) y de PyTorch, que tienen sus propias licencias.
- El modelo base y este derivado pertenecen a un autor individual con 50 descargas y 0 likes en el momento de la consulta; no hay evidencia de soporte a largo plazo ni de mantenimiento continuado.
- No se dispone de informacion sobre el dataset de entrenamiento, por lo que no puede evaluarse el riesgo de sesgo en la deteccion o el reconocimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT
- Modelo base: https://huggingface.co/Yesianrohn/OpenOCRv2
- README en chino: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/blob/main/README.zh-CN.md
- Grafos ONNX: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/onnx
- Wheel del runtime: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/resolve/main/wheels/openocrv2_tensorrt-0.2.0-py3-none-any.whl
- Matriz de soporte de TensorRT: https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/getting-started/support-matrix.html
- Matriz de arquitecturas CUDA: https://docs.nvidia.com/datacenter/tesla/drivers/latest/cuda-toolkit-driver-and-architecture-matrix.html
- PyTorch 2.7 (Blackwell, CUDA 12.8): https://pytorch.org/blog/pytorch-2.7/
- Indice de paquetes NVIDIA: https://pypi.nvidia.com
