# Younicorn/opus-mt-tc-big-fr-en-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-fr-en-ONNX` es una conversion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-fr-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki. Resuelve la tarea de traduccion de frances a ingles en un unico repositorio que agrupa multiples precisiones numericas: fp16, fp8, int16, int8 estatico, q8 dinamico, q4sf16 dinamico y mxfp4.

La relevancia de esta version reside en la distribucion multiformato y su optimizacion para despliegue: las distintas variantes permiten ejecutar el modelo desde GPU con CUDA o TensorRT hasta CPU, WebGPU y WASM en navegador, cubriendo un rango de tamanos que va de 268 MB a 1041 MB por programa cargado. La arquitectura subyacente es Marian (transformer encoder-decoder), el esquema clasico de los modelos OPUS-MT.

El repositorio ocupa 9,8 GB porque contiene todas las precisiones y sus pesos externos (`*.onnx_data`), no porque sea necesario cargarlas simultaneamente. Cada aplicacion carga unicamente el grafo y los pesos de la variante elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media), mxfp4 (bloques de 32 con escala compartida) |
| Idiomas soportados | frances e ingles (fr, en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es Marian, un transformer encoder-decoder con atencion completa, entrenado por la Universidad de Helsinki dentro de la familia OPUS-MT "tc-big". El sufijo `tc-big` identifica las variantes de mayor capacidad de la coleccion OPUS-MT, derivadas del corpus TC (Tatoeba Challenge). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Esta version concreta no reentrena el modelo: convierte los grafos originales a ONNX y genera variantes cuantizadas. Las precisiones publicadas son fp16 (float16 en pesos y computo), fp8 (E4M3 en pesos y activaciones), int16 (activaciones int16 con pesos int8), int8 estatico, q8 dinamico, `yd-q4sf16` (esquema propio de Younicorn de 4,5 bits de media con computo en float16) y `mxfp4` (floats de 4 bits en bloques de 32 con una escala compartida, conforme a la especificacion OCP Microscaling). Las variantes que perdian calidad o no aportaban mejoria fueron eliminadas del repositorio.

## Capacidades

- Traduccion automatica frances-ingles y ingles-frances en un solo modelo bidireccional de tarea.
- Inferencia en multiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o posterior; el proveedor WebGPU antiguo del import `onnxruntime-web` no carga las capas de 8 bits de `yd-q4sf16` y produce salidas incorrectas en algunos grafos fp16.
- Despliegue en GPU con CUDA o TensorRT, en NPU y en CPU con kernels int8 y cuantizacion dinamica.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica interna de frances a ingles: el modelo genera traducciones de parrafo con una calidad medida de chrf 62,65 en WMT fr-en (variante fp16), adecuada para contenidos donde no se exige traduccion editorial humana.
- Localizacion de interfaces web en el navegador: la variante q8 (343 MB) o `yd-q4sf16` (268 MB) puede ejecutarse con WASM o WebGPU sin enviar texto a un servidor, lo que evita salida de datos y permite traduccion en tiempo real de contenido generado por el usuario.
- Procesamiento por lotes de articulos o correos en servidores sin GPU: la variante int8 estatica alcanza 10,9 ejecuciones por segundo en un Intel i7-8700K, suficiente para traducir volumenes medios con un coste de infraestructura bajo.
- Servicio de traduccion de baja latencia en GPU consumer: fp16 rinde 38,8 ejecuciones por segundo en una RTX 4070 Ti y ocupa 935 MB, por lo que puede convivir con otros modelos en la misma tarjeta.
- Integracion en pipelines de CI/CD para normalizar mensajes de registro o incidencias escritos en frances antes de su analisis: el modelo tiene un contrato de entrada y salida determinista y un formato ONNX portable entre entornos.
- Traduccion asistida de contenido de foros o soporte al cliente en aplicaciones de escritorio en C# o C++: el repositorio incluye grafos ONNX directamente cargables por ONNX Runtime sin dependencias de Python.
- Despliegue en dispositivos con NPU o WebNN: las variantes int16 e int8 estan pensadas para aceleradores enteros y mantienen una fidelidad a float32 de 1,000 e 0,996 respectivamente.

## Benchmarks y rendimiento

Las cifras que siguen provienen de la model card del autor y se midieron con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K. La calidad se expresa como chrf en WMT fr-en o como similitud coseno frente al grafo float32.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 683 MB | GPU, CPU, WebGPU, WASM | chrf 62,65 (WMT fr-en) | 38,8 ejecuciones/s (GPU) | 935 MB |
| fp8 | 554 MB | TensorRT, CUDA | fidelidad 0,997 | 39,0 ejecuciones/s | 756 MB |
| int16 | 1041 MB | NPU, CPU, WebNN, WASM | fidelidad 1,000 | no disponible | no disponible |
| int8 | 1041 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad 0,996 | 10,9 ejecuciones/s (CPU) | 1122 MB |
| q8 | 343 MB | CPU, WASM | chrf 62,61 (WMT fr-en) | 14,2 ejecuciones/s | 361 MB |
| yd-q4sf16 | 268 MB | GPU, CPU, WebGPU, WASM | chrf 61,80 (WMT fr-en) | 35,7 ejecuciones/s (GPU) | 725 MB |
| mxfp4 | 345 MB | TensorRT, CPU | chrf 62,49 (WMT fr-en) | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es exclusivamente de traduccion.

## Requisitos de hardware

- La variante mas ligera, `yd-q4sf16`, ocupa 268 MB en disco y 725 MB de memoria de proceso en carga ligera; `q8` ocupa 343 MB en disco y 361 MB en memoria.
- La variante fp16 necesita 935 MB de memoria de proceso; int8 requiere 1122 MB.
- Cabe en cualquier GPU consumer con al menos 1 GB libre: RTX 4070 Ti (medida), y por la misma cota practicamente cualquier RTX 20/30/40, GTX 16 o superior.
- En CPU funciona sin GPU con int8 estatica (10,9 ejecuciones/s en i7-8700K) o q8 dinamica (14,2 ejecuciones/s).
- En navegador es viable con WASM en cualquier CPU y con WebGPU en navegadores compatibles, siempre con onnxruntime-web 1.30 o posterior.
- Aceleradores compatibles segun el autor: CUDA, TensorRT, NPU, WebNN y WASM; `mxfp4` esta destinado a GPU que computen FP4, pero en ONNX Runtime 1.29 no existe kernel de computo FP4 en la maquina de pruebas, por lo que no hay datos de velocidad ni memoria para esa variante.
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-fr-en-ONNX | no disponible (base Marian) | no disponible | chrf 62,65 en fp16; 61,80 en q4 | CC-BY-4.0 | ONNX multiformato |
| Helsinki-NLP/opus-mt-tc-big-fr-en | no disponible | no disponible | referencia float32 no publicada; fp16 reporta chrf 62,65 | CC-BY-4.0 | PyTorch / safetensors |
| Otros modelos de traduccion fr-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base PyTorch y a la version ONNX, porque en la informacion disponible no constan modelos alternativos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El modelo solo cubre frances e ingles; no traduce a ni desde otras lenguas.
- La calidad se ha medido con chrf en WMT fr-en y, para varias variantes, como fidelidad coseno frente a float32; esto mide proximidad al grafo de referencia, no correccion linguistica absoluta.
- `yd-q4sf16` pierde cerca de 0,85 puntos de chrf frente a fp16 (61,80 frente a 62,65); debe evaluarse por tarea antes de adoptarlo.
- `mxfp4` no tiene kernel de computo en ONNX Runtime 1.29; su calidad se midio decodificando los mismos pesos a float16. No hay datos de velocidad ni memoria.
- En navegador, el import `onnxruntime-web` sin la ruta `webgpu` usa el proveedor WebGPU antiguo: no carga `yd-q4sf16` y puede devolver salidas incorrectas en algunos grafos fp16. Es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 no estan publicados, de modo que no se puede reproducir localmente la referencia de fidelidad.
- No hay informacion sobre sesgos del modelo base ni sobre evaluacion en dominios especializados (juridico, medico, tecnico).
- Licencia CC-BY-4.0: permite uso comercial con atribucion; cualquier despliegue en produccion debe conservar la atribucion a Helsinki-NLP y a Younicorn.
- El repositorio pesa 9,8 GB; conviene descargar solo los archivos de la precision necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
