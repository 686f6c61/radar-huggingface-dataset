# Younicorn/opus-mt-en-de-ONNX

## Resumen

`Younicorn/opus-mt-en-de-ONNX` es una coleccion de grafos ONNX derivados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-de`, desarrollado por el grupo Language Technology de la Universidad de Helsinki como parte del proyecto OPUS. El autor, Younicorn, publica en un unico repositorio el modelo convertido a ONNX en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), con pesos externos adjuntos en ficheros `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU y WASM) pueda cargarlos directamente.

El modelo resuelve traduccion automatica neuronal ingles-aleman en el pipeline `translation` de Hugging Face. Su relevancia practica es la portabilidad: al tratarse de un Marian NMT de tamano moderado con versiones desde 106 MB (`q8`) hasta 429 MB (`int16`), puede ejecutarse en CPU, en el navegador via WASM o WebGPU y en aceleradores con TensorRT o NPU, con fidelidad medida frente al grafo float32 de referencia.

La ficha recoge la informacion publicada en la model card y en los metadatos del repositorio. Los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder de traduccion neuronal), exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (Youni Dynamic, 4,5 bits de media), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | cc-by-4.0 (heredada de Helsinki-NLP/opus-mt-en-de) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); grafo float32 no publicado |

Tabla de precisiones publicada por el autor (medida en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 209 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,3 ejecuciones/s (GPU) | 1.429 MB |
| fp8 | 161 MB | TensorRT, CUDA | 0,998 | No medida | No medida |
| int16 | 429 MB | NPU, CPU, WebNN, WASM | 1,000 | No medida | No medida |
| int8 | 428 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,977 | 24,5 ejecuciones/s (CPU) | 723 MB |
| q8 | 106 MB | CPU, WASM | 0,989 | 18,4 ejecuciones/s | 324 MB |
| yd-q4sf16 | 151 MB | GPU, CPU, WASM | 0,992 | 40,0 ejecuciones/s (GPU) | 865 MB |
| mxfp4 | 145 MB | TensorRT, CPU | 0,985 | No medida | No medida |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales. Una "ejecucion" corresponde a una llamada de todos los componentes del modelo sobre entradas registradas. Las variantes que perdian calidad o no aportaban mejora fueron eliminadas.

## Arquitectura y entrenamiento

El modelo es un Marian NMT, la familia de transformers encoder-decoder utilizada habitualmente por el proyecto OPUS para traduccion neuronal. El repositorio no aporta detalles sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre el corpus de entrenamiento, el numero de tokens o si hubo etapas de ajuste fino con RLHF o DPO; esos datos corresponden a la model card del modelo base `Helsinki-NLP/opus-mt-en-de` y no estan incluidos en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la conversion a ONNX y la generacion de grafos en siete precisiones distintas a partir de un grafo float32 de referencia (no publicado). Destaca el esquema propio `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con computo en float16) y el formato `mxfp4`, que almacena los pesos como floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling). En el caso de `mxfp4`, ONNX Runtime 1.29 no dispone de kernel que compute floats de 4 bits en la maquina de pruebas, por lo que la calidad se midio decodificando los mismos pesos a float16; no se reportan velocidad ni memoria para esa precision.

## Capacidades

- Traduccion automatica de ingles a aleman en el pipeline `translation`.
- Ejecucion mediante ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatibilidad con multiples precisiones en un mismo repositorio, lo que permite elegir entre calidad y huella de memoria.
- Ejecucion en GPU (CUDA, WebGPU, TensorRT), CPU, NPU y WebNN segun la variante.
- Ejecucion en navegador: WebGPU y WASM requieren onnxruntime-web 1.30 o posterior.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de localizacion: el modelo traduce fragmentos de ingles a aleman con un grafo ONNX que se integra en un servidor C++ o C# sin dependencias de PyTorch, usando la variante `int8` de 428 MB en CPU o `fp16` de 209 MB en GPU.
- Traduccion en el navegador: con `q8` (106 MB) o `yd-q4sf16` (151 MB) y onnxruntime-web 1.30, un cliente puede traducir texto en el propio dispositivo via WASM o WebGPU sin enviar datos a un servidor.
- Procesamiento por lotes en CPU: con `q8` a 18,4 ejecuciones/s y 324 MB de memoria en un i7-8700K, resulta adecuado para traducir grandes volumenes de texto en entornos sin GPU.
- Despliegue en entornos con NPU o WebNN: la variante `int16` (429 MB, fidelidad 1,000 frente a float32) esta pensada para aceleradores de bajo consumo y aplicaciones cliente de escritorio.
- Inferencia con TensorRT en produccion: las variantes `fp8` (161 MB, fidelidad 0,998) y `mxfp4` (145 MB) estan orientadas a GPUs con soporte de FP8 y FP4 y reduzcan la huella respecto a float16.
- Integracion en pipelines de microservicios: al cargar los grafos con pesos externos `*.onnx_data`, un servicio puede elegir en tiempo de arranque la precision segun el hardware objetivo (CPU, GPU o NPU) sin cambiar de codigo.
- Traduccion asistida en aplicaciones de escritorio: los tamanos de 106-209 MB permiten empaquetar el modelo dentro de un instalador cliente y traducir sin conexion entre ingles y aleman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio unicamente reporta las metricas de fidelidad y velocidad indicadas en la tabla de precisiones, medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: variable segun precision. Las medidas del proceso a carga ligera son 324 MB (`q8`), 723 MB (`int8`), 865 MB (`yd-q4sf16`) y 1.429 MB (`fp16`); un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: RTX 4070 Ti de 12 GB utilizada para las mediciones; por su tamano (106-429 MB de peso) deberia caber en cualquier GPU consumer con soporte CUDA, aunque no se reportan pruebas en otras tarjetas. `fp8` requiere TensorRT o CUDA; `mxfp4` esta destinado a GPUs que computan FP4.
- Cabe en GPU consumer: si, con las variantes `fp16`, `yd-q4sf16`, `int8` o `q8`; no se especifican modelos concretos verificados aparte de la RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; ONNX Runtime Web con WebGPU (importando `onnxruntime-web/webgpu` 1.30 o posterior) o WASM; WebNN y NPU para `int16`; TensorRT para `fp8` y `mxfp4`.
- Latencia y throughput medidos: 41,3 ejecuciones/s en GPU con `fp16`; 40,0 ejecuciones/s en GPU con `yd-q4sf16`; 24,5 ejecuciones/s en CPU con `int8`; 18,4 ejecuciones/s con `q8`. Una ejecucion es una llamada de todos los componentes sobre entradas registradas, por lo que no equivale directamente a tokens por segundo del mismo modo en todos los grafos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-de-ONNX | No disponible | No disponible | en, de | ONNX (multiples precisiones) | cc-by-4.0 | Conversion ONNX en 7 precisiones; 0 descargas y 0 likes en la fecha de publicacion |
| Helsinki-NLP/opus-mt-en-de | No disponible | No disponible | en, de | Pesos originales (no ONNX) | cc-by-4.0 | Modelo base del que deriva este repositorio |
| Otras conversiones ONNX de Marian | No disponible | No disponible | Segun modelo origen | ONNX | Heredada | No se dispone de comparacion concreta en la informacion proporcionada |

No se dispone de datos de modelos comparables adicionales (por ejemplo, encoders-decoder de traduccion de tamano similar en ONNX) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce ingles a aleman; no es un modelo multilingue general ni soporta otras direcciones.
- No se detallan sesgos conocidos ni limitaciones de longitud de contexto en la informacion disponible; al tratarse de un modelo de traduccion de tipo Marian, la ventana de entrada suele estar acotada, pero no se confirma en el repositorio.
- Riesgo de alucinacion en traduccion: existe, como en cualquier modelo NMT, pero no se cuantifica en la model card.
- En navegador, la importacion simple de `onnxruntime-web` mantiene un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos `fp16`; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior.
- `mxfp4` no tiene kernel de computo en ONNX Runtime 1.29: la calidad reportada (0,985) corresponde a los mismos pesos decodificados a float16, y no hay datos de velocidad o memoria; su uso real requiere GPUs con computo FP4.
- `int8` estatico (fidelidad 0,977) y `q8` (0,989) implican una perdida notable de fidelidad frente a `fp16` o `int16` (1,000); en produccion con requisitos de calidad deberia validarse la salida en el dominio concreto.
- Los pesos externos `*.onnx_data` deben desplegarse junto al grafo; hay que tenerse en cuenta el tamano del repo (2,2 GB) al empaquetar para un cliente.
- La licencia cc-by-4.0 permite uso comercial pero exige atribucion al modelo base y al autor de la conversion.
- El repositorio se creo y actualizo el 27 de diciembre de 2026, sin descargas ni likes, y contiene solo grafos ONNX (no publica el grafo float32 de referencia); conviene verificar la validez de las salidas antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-de-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Repositorio del proyecto OPUS: no disponible en la informacion proporcionada
- Paper de Marian NMT: no disponible en la informacion proporcionada
- ONNX Runtime Web (WebGPU): no disponible en la informacion proporcionada
