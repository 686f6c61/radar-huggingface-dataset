# Younicorn/opus-mt-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-en-fr-ONNX` es una distribucion en formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-fr`, desarrollado originalmente por el grupo de investigacion de Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS y empaquetado en ONNX por el usuario Younicorn. El modelo resuelve la tarea de traduccion de texto de ingles a frances con una arquitectura Marian (transformer encoder-decoder), publicada bajo licencia Apache 2.0.

Su relevancia practica reside en que consolida en un solo repositorio multiples precisiones (fp16, fp8, int16, int8, q8 y mxfp4) de los grafos ONNX, con pesos externos adyacentes, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) puede cargarlos directamente en funcion del hardware disponible. Con tamanos que van desde 107 MB (q8) hasta 438 MB (int16) por componente, el modelo cabe comodamente en CPU, GPU de consumo y navegador.

El repositorio ocupa 3,9 GB en total, tiene 92 descargas y 0 likes, fue creado el 12 de diciembre de 2026 y actualizado el 27 de diciembre de 2026. El modelo base esta especializado en el par de idiomas ingles-frances, con calidad medida en WMT en-fr (chrF en torno a 62 segun la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (medida en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Entornos | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 212 MB | GPU, CPU, WebGPU, WASM | WMT en-fr chrF 62,06 | 37,4 runs/s (GPU) | 621 MB |
| fp8 | 163 MB | TensorRT, CUDA | fidelidad a fp32: 0,998 | 36,9 runs/s | 554 MB |
| int16 | 438 MB | NPU, CPU, WebNN, WASM | fidelidad a fp32: 1,000 | no disponible | no disponible |
| int8 | 437 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad a fp32: 0,982 | 38,9 runs/s (CPU) | 518 MB |
| q8 | 107 MB | CPU, WASM | WMT en-fr chrF 62,12 | 16,1 runs/s | 328 MB |
| mxfp4 | 148 MB | TensorRT, CPU | WMT en-fr chrF 62,32 | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder orientado a traduccion automatica neuronal, heredado directamente de `Helsinki-NLP/opus-mt-en-fr`. La model card del repositorio ONNX no documenta el numero de parametros, la composicion del dataset de entrenamiento, el volumen de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO en la fase original; esos datos corresponden al modelo base de Helsinki-NLP y no se reproducen aqui porque no figuran en la informacion proporcionada.

La innovacion tecnica de esta distribucion es la ingenieria de cuantizacion y empaquetado en ONNX: los grafos se exportan en seis precisiones distintas, cada una dirigida a un hardware objetivo (por ejemplo, int16 para NPU y WebNN, int8 para TensorRT y CPU, q8 para WASM, mxfp4 para GPU con computo FP4). El autor indica que las variantes que perdian calidad o no aportaban mejora fueron eliminadas, y que los grafos float32 de referencia no se publican. Tambien se advierte de que el proveedor WebGPU antiguo de `onnxruntime-web` puede producir salidas incorrectas en algunos grafos fp16, recomendando onnxruntime-web 1.30 o superior.

## Capacidades

- Traduccion de texto de ingles a frances (pipeline `translation` / `text2text-generation`).
- Inferencia en multiples entornos de ejecucion: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en GPU (CUDA, TensorRT), CPU y NPU segun la precision seleccionada.
- Funcionamiento en navegador mediante WebGPU (onnxruntime-web 1.30 o superior) o WASM.
- Soporte para pesos MXFP4 orientados a GPU con capacidad de computo en FP4.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de paginas web en el cliente: cargando el grafo q8 (107 MB) o fp16 mediante onnxruntime-web, un navegador puede traducir texto en-ingles->frances localmente sin enviar contenido a servidores externos.
- Localizacion de contenido editorial: un pipeline de publicacion puede integrar el modelo int8 o fp16 en ONNX Runtime para traducir articulos, fichas de producto o documentation tecnica de forma automatizada a frances.
- Procesamiento por lotes en servidor CPU: la variante int8 alcanza 38,9 runs/s en un Intel i7-8700K con 518 MB de memoria, suficiente para traducir volumenes moderados sin GPU dedicada.
- Aplicaciones de escritorio y moviles: el tamano reducido de q8 (107 MB) permite embeber la traduccion en aplicaciones nativas multiplataforma con ONNX Runtime C++ o C#, sin dependencia de servicios en la nube.
- Traduccion de subtitulos y transcripciones: el modelo puede traducir lineas cortas de forma rapida (mas de 30 runs/s en GPU con fp16) dentro de una pipeline de postprocesado de video.
- Microservicio contenerizado de traduccion: los grafos ONNX se cargan en un contenedor ligero con ONNX Runtime y se exponen via API REST, con latencias bajas y consumo de memoria inferior a 700 MB por proceso.
- Preprocesado en pipelines de datos multilingues: como paso previo a tareas de analisis, clasificacion o indexacion, el modelo traduce documentos para unificarlos en un idioma comun.

## Benchmarks y rendimiento

La model card publica las siguientes metricas de calidad y velocidad:

| Metrica | Valor | Precision | Entorno |
|---|---|---|---|
| WMT en-fr chrF | 62,06 | fp16 | GPU (RTX 4070 Ti) |
| WMT en-fr chrF | 62,12 | q8 | CPU (i7-8700K) |
| WMT en-fr chrF | 62,32 | mxfp4 | CPU (calidad del fichero, sin kernel FP4 en el equipo de prueba) |
| Fidelidad cosine a fp32 | 0,998 | fp8 | - |
| Fidelidad cosine a fp32 | 1,000 | int16 | - |
| Fidelidad cosine a fp32 | 0,982 | int8 | - |
| Throughput | 37,4 runs/s | fp16 | GPU |
| Throughput | 38,9 runs/s | int8 | CPU |
| Throughput | 16,1 runs/s | q8 | CPU |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo que es coherente con un modelo especializado exclusivamente en traduccion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las precisiones (621 MB con fp16, 554 MB con fp8, 518 MB con int8 segun las mediciones del autor).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para fp16, fp8 e int8; TensorRT para fp8 y mxfp4; GPU con computo FP4 para mxfp4. El autor probo sobre una RTX 4070 Ti de 12 GB.
- Cabe en cualquier GPU de consumo actual: el modelo ocupa menos de 700 MB de memoria, por lo que funciona en tarjetas de gama baja y en iGPU compatibles con ONNX Runtime.
- CPU: funciona en procesadores de consumo (medido en un Intel i7-8700K); soporta tambien NPU y WebNN en precisiones int8 e int16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU o WASM, version 1.30 o superior para WebGPU), TensorRT.
- Latencia y throughput estimados: 37,4 runs/s con fp16 en GPU, 38,9 runs/s con int8 en CPU, 16,1 runs/s con q8 en CPU (un run es una llamada completa a todos los componentes sobre entradas grabadas).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-fr-ONNX | Marian ONNX, 6 precisiones | en, fr | no disponible | Apache 2.0 | Hugging Face, ONNX Runtime |
| Helsinki-NLP/opus-mt-en-fr (base) | Marian PyTorch | en, fr | no disponible | Apache 2.0 | Hugging Face, transformers |
| Otros modelos Marian del proyecto OPUS | Marian | pares varios | no disponible | variable (mayoria Apache 2.0) | Hugging Face |
| Modelos de traduccion genericos multilingues (tipo NLLB o M2M-100) | Transformer multilingue | decenas o cientos | mayor | variable | Hugging Face |

No se dispone de datos comparativos de parametros, rendimiento o benchmarks frente a alternativas en la informacion proporcionada; la comparativa se limita a aspectos estructurales y de licencia. La ventaja diferencial de esta version frente al modelo base es la disponibilidad de grafos ONNX pre-cuantizados listos para ejecucion en entornos sin PyTorch.

## Limitaciones y advertencias

- Especializacion estricta en el par ingles-frances: no traduce a otros idiomas ni en sentido inverso (frances-ingles).
- No se ha documentado el sesgo del modelo base; al tratarse de un sistema entrenado con corpus OPUS, pueden aparecer sesgos propios de los datos de origen.
- Riesgo de alucinacion y de traducciones imperfectas en dominios tecnicos, nombres propios o palabras poco frecuentes, como en cualquier modelo NMT de este tamano.
- El proveedor WebGPU antiguo de `onnxruntime-web` puede generar salidas incorrectas con algunos grafos fp16; es obligatorio usar la version 1.30 o superior.
- La precision mxfp4 no dispone de kernel de computo FP4 en ONNX Runtime 1.29; su calidad se midio decodificando a float16, sin datos de velocidad ni memoria.
- No se publican los grafos float32 de referencia, por lo que la verificacion de fidelidad solo puede hacerse contra las metricas reportadas por el autor.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base `Helsinki-NLP/opus-mt-en-fr` y de los datos OPUS subyacentes.
- El repositorio tiene muy baja adopcion (92 descargas, 0 likes) y no se ha revisado externamente; en produccion convendria validar la calidad de las salidas con un conjunto de pruebas propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Proyecto OPUS (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT-train
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
