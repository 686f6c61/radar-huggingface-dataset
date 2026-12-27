# Younicorn/opus-mt-en-zh-ONNX

## Resumen

`Younicorn/opus-mt-en-zh-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-zh`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (proyecto OPUS-MT) y empaquetado por el usuario Younicorn. Resuelve la traduccion de texto de ingles a chino (simplificado) en entornos donde interesa ejecutar la inferencia sin depender de PyTorch, incluyendo navegadores web, CPU, NPU y GPUs, a traves de ONNX Runtime.

Lo relevante de este repositorio es que reune en un mismo espacio multiples precisiones del mismo modelo base (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), con tamanos que van de los 113 MB de `q8` hasta los 472 MB de `int16`, de modo que el desarrollador puede elegir el compromiso entre fidelidad respecto al grafo float32 de referencia, velocidad y memoria. El modelo subyacente es un transformer de tipo Marian, con licencia Apache 2.0, y soporta unicamente el par de idiomas ingles-chino. El repositorio pesa 2,5 GB en total e incluye pesos externos (`*.onnx_data`) junto a cada grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Marian (modelo base OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo en float16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es la conversion a ONNX del modelo `Helsinki-NLP/opus-mt-en-zh`, que a su vez pertenece a la familia OPUS-MT de modelos de traduccion neuronal entrenados por el grupo Language Technology de la Universidad de Helsinki sobre corpus paralelos del proyecto OPUS. Los grafos ONNX estan organizados como `onnx/{component}_{precision}.onnx`, con los pesos externos adjuntos en archivos `*.onnx_data`; se pueden cargar directamente desde cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js). En navegador, los modos WebGPU y WASM requieren onnxruntime-web 1.30 o superior.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplico RLHF o DPO en el modelo base. Las variantes de cuantizacion se midieron comparando sus salidas con las del grafo float32 de referencia (que no se publica) sobre entradas reales, con una metrica de fidelidad definida como la similitud coseno entre salidas. Aquellas variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan.

## Capacidades

- Traduccion de texto de ingles a chino (simplificado), tarea unica del pipeline `translation`.
- Ejecucion en multiplos backends mediante ONNX Runtime: GPU con CUDA, TensorRT, CPU, NPU, WebGPU y WASM.
- Compatibilidad con entornos de navegador via onnxruntime-web 1.30 o superior para WebGPU y WASM.
- Inferencia sin dependencia de PyTorch ni de la libreria `transformers` en tiempo de ejecucion.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni capacidades multilingues fuera del par en-zh.

## Casos de uso

- Traduccion en el navegador: el grafo `q8` (113 MB) o `fp16` (223 MB) puede ejecutarse con onnxruntime-web en WebGPU o WASM para traducir textos introducidos por el usuario sin enviar los datos a un servidor, util en aplicaciones de privacidad o traductores web ligeros.
- Traduccion en servidor sin PyTorch: integrar los grafos en un servicio C++ o Python con ONNX Runtime y CUDA o TensorRT, eliminando la dependencia del stack de PyTorch y reduciendo el tamanio del despliegue.
- Procesamiento por lotes en CPU: con `q8` (350 MB de memoria por proceso y 17,7 ejecuciones por segundo en un Intel i7-8700K) o `int8` (790 MB y 23,8 ejecuciones por segundo), es adecuado para pipelines de traduccion offline sobre CPUs sin GPU.
- Traduccion de catalogos y documentacion tecnica: para conjuntos de productos o manuales en ingles que deben publicarse tambien en chino, la ejecucion en lote con un solo modelo y baja huella de memoria simplifica el despliegue.
- Integracion en aplicaciones de escritorio o moviles: los grafos `int16`, `int8` y `q8` estan preparados para NPU, CPU y WebNN, lo que permite traducir contenido localmente en dispositivos sin conexion a servicios en la nube.
- Preprocesado o postprocesado multilingue en pipelines de datos: usar la traduccion en-zh como paso previo en la construccion de corpus paralelos o en la normalizacion de datos para modelos mayores, con `fp16` en GPU (40,3 ejecuciones por segundo) para alto rendimiento.
- Ejecucion en GPU de gama media: los modos `yd-q4sf16` (189 MB, 1.101 MB de memoria, 38,8 ejecuciones por segundo en GPU) y `fp16` caben ampliamente en GPUs de consumo como la RTX 4070 Ti empleada en la medicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si documenta metricas de fidelidad respecto al grafo float32, tamano, velocidad y memoria, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 223 MB | GPU, CPU, WebGPU, WASM | 1,000 | 40,3 runs/s (GPU) | 1.479 MB |
| fp8 | 174 MB | TensorRT, CUDA | 0,996 | no disponible | no disponible |
| int16 | 472 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 471 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,971 | 23,8 runs/s (CPU) | 790 MB |
| q8 | 113 MB | CPU, WASM | 0,988 | 17,7 runs/s | 350 MB |
| yd-q4sf16 | 189 MB | GPU, CPU, WASM | 0,962 | 38,8 runs/s (GPU) | 1.101 MB |
| mxfp4 | 159 MB | TensorRT, CPU | 0,969 | no disponible | no disponible |

Segun el autor, una ejecucion corresponde a una llamada de cada componente con entradas grabadas, y la memoria es la que consume el proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Requisitos de hardware

- Memoria por proceso segun precision: 350 MB (`q8`), 790 MB (`int8`), 1.101 MB (`yd-q4sf16`) y 1.479 MB (`fp16`). Para `fp8`, `int16` y `mxfp4` no se publicaron cifras de memoria.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para `fp16` y `fp8`; TensorRT indicado para `fp8`, `int8` y `mxfp4`. La medicion de referencia se hizo en una NVIDIA RTX 4070 Ti de 12 GB. No se especificaron modelos concretos como A100, H100 o RTX 4090, pero por tamano el modelo cabe en cualquier GPU de consumo reciente.
- Consumo en CPU: medido en un Intel i7-8700K con ONNX Runtime 1.29, con 17,7 ejecuciones por segundo en `q8` y 23,8 en `int8`.
- Plataformas de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior para WebGPU y WASM, WebNN para int8 e int16, TensorRT y CUDA para GPU, NPU para int16 e int8.
- Latencia y throughput estimados: los valores medidos son de 40,3 runs/s en GPU con `fp16` y 38,8 runs/s en GPU con `yd-q4sf16`, y 23,8 y 17,7 runs/s en CPU con `int8` y `q8` respectivamente. No se detalla la longitud de las secuencias de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `Younicorn/opus-mt-en-zh-ONNX` | no disponible | no disponible | Apache 2.0 | Grafos ONNX multi-precision, sin PyTorch, ejecucion en navegador y NPU |
| `Helsinki-NLP/opus-mt-en-zh` | no disponible | no disponible | Apache 2.0 | Modelo base original en formato de transformers; requiere PyTorch |
| Otros modelos Marian de la familia OPUS-MT | no disponible | no disponible | Apache 2.0 | Mismos fundamentos; el original de Helsinki es la referencia obligada |
| Alternativas de traduccion neuronal en-zh (p. ej. modelos de NMT comerciales o abiertos de mayor tamano) | no disponible | no disponible | no disponible | No hay datos proporcionados para comparar parametros, contexto ni calidad |

La comparativa se limita a los dos primeros por falta de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Dirigido exclusivamente a la direccion en a zh y viceversa no: no soporta otros idiomas ni chino a ingles.
- La salida es chino simplificado segun los tags del modelo; no se indica si maneja variantes como el chino tradicional.
- No se publican datos de sesgo, alucinacion ni calidad de traduccion sobre dominios concretos (tecnico, juridico, coloquial); el autor solo reporta fidelidad al grafo float32, no calidad linguistica.
- `mxfp4` se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel de computo FP4 en el equipo de pruebas; no hay datos de velocidad ni memoria para esa precision y esta destinado a GPUs que ejecuten FP4.
- El modo WebGPU requiere onnxruntime-web 1.30 o superior: la importacion basica `onnxruntime-web` mantiene un proveedor WebGPU antiguo con el que algunos grafos `fp16` producen salidas incorrectas.
- Los grafos float32 de referencia no se publican, por lo que no es posible comparar directamente frente al modelo sin cuantizar.
- La licencia Apache 2.0 es la del modelo base; en produccion deben verificarse los terminos del corpus OPUS y del modelo original para usos comerciales concretos.
- No debe confundirse la fidelidad numérica reportada (coseno respecto a float32) con calidad de traduccion: una fidelidad de 0,962 en `yd-q4sf16` no garantiza ausencia de errores semanticos en textos largos o especializados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-zh-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web (WebGPU y WASM): https://www.npmjs.com/package/onnxruntime-web
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
