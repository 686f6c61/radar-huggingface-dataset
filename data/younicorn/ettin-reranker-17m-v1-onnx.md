# Younicorn/ettin-reranker-17m-v1-ONNX

## Resumen

Ettin reranker 17m v1 ONNX es una coleccion de grafos ONNX cuantizados del modelo base `cross-encoder/ettin-reranker-17m-v1`, publicado por el usuario Younicorn. Se trata de un cross-encoder (reranker) de arquitectura ModernBERT con 17 millones de parametros, disenado para reordenar una lista de pasajes candidatos segun su relevancia respecto a una consulta, una tarea central en pipelines de recuperacion aumentada por generacion (RAG) y busqueda semantica.

Lo relevante de esta publicacion es que reune en un unico repositorio todas las precisiones habituales (fp32, fp16, fp8, int16, int8, q4 y mxfp4) con sus pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM en navegador) puede cargarlas sin reexportar el modelo. El autor documenta metricas de fidelidad frente al grafo float32 y de velocidad en una RTX 4070 Ti y un Intel i7-8700K, lo que facilita elegir el compromiso entre calidad, memoria y latencia.

El modelo se distribuye bajo licencia Apache 2.0, heredada del original, y esta orientado al ingles. Su tamano minimo (17 MB en fp8, 28 MB en mxfp4) permite desplegar reranking en entornos con recursos limitados, incluidos navegadores y dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT, cross-encoder (reranker) |
| Parametros totales | 17 millones (17m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q4 (pesos 4 bits, computo fp32), mxfp4 (flotantes de 4 bits en bloques de 32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), nomenclatura `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT de 17 millones de parametros. Un cross-encoder procesa conjuntamente la consulta y cada documento candidato en una unica pasada, produciendo una puntuacion de relevancia; se diferencia de los bi-encoders (usados en recuperacion) en que es mas preciso pero computacionalmente mas costoso por par consulta-documento. Los grafos publicados son exportaciones del modelo original a ONNX Runtime, no un reentrenamiento del modelo.

La metainformacion de la model card incluye `dataset_size:143393475` y `loss:MSELoss`, lo que sugiere que el modelo original se entreno con una funcion de perdida de error cuadratico medio sobre un conjunto de datos de gran volumen (el dato de tamano de dataset procede de los tags de la publicacion base). No se dispone de informacion sobre composicion del dataset, procesos de RLHF/DPO ni detalles de entrenamiento adicionales en la informacion proporcionada.

La innovacion principal de esta publicacion es la ingenieria de cuantizacion: el autor selecciono y conservo solo las variantes que mantienen la calidad o aportan mejoras claras, descartando las que degradan el rendimiento o no aportan ganancia. Se incluye el grafo float32 de referencia, del que se derivan las demas precisiones.

## Capacidades

- Reranking de documentos o pasajes por relevancia dada una consulta (pipeline `text-ranking`).
- Puntuacion conjunta consulta-documento mediante mecanismo cross-encoder (mayor precision que bi-encoder a costa de mayor coste por par).
- Ejecucion en multiples entornos: GPU (CUDA, TensorRT), CPU, NPU, WebNN, WebGPU y WASM.
- Compatibilidad con ONNX Runtime 1.29 (y onnxruntime-web 1.30 o posterior para la ejecucion en navegador con el proveedor WebGPU).
- Integracion con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Soporte en Python, C++, C# y transformers.js mediante ONNX Runtime.
- Procesamiento en ingles: el modelo esta entrenado y evaluado para textos en ingles.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un bi-encoder (por ejemplo, embeddings densos), el cross-encoder reordena las 20-100 mejores candidatas para que el LLM generador reciba los pasajes mas relevantes, mejorando la precision de las respuestas.
- Busqueda en corpus tecnicos internos: en una empresa con documentacion de producto o manuales, el modelo puntua y reordena los resultados de busqueda semantica en milisegundos por lote, gracias a su bajo coste computacional (162-307 ejecuciones/segundo segun precision en el hardware de referencia).
- Bandeja de entrada o busqueda en navegador: las variantes WASM y WebGPU permiten ejecutar reranking directement en el navegador con onnxruntime-web 1.30 o posterior, sin enviar consultas a un servidor.
- Atencion al cliente asistida por IA: el modelo puede seleccionar los articulos de base de conocimiento mas relevantes para cada consulta antes de la generacion de respuesta, reduciendo alucinaciones al acotar el contexto.
- Filtrado de revisión de codigo o documentacion en CI: dado un conjunto de fragmentos candidatos y una consulta de issue o error, el reranker prioriza el codigo o documentacion relevante para herramientas de asistencia automatica.
- Sistemas de recomendacion de contenido textual: ordenar articulos, tutoriales o entradas de blog segun su afinidad con una consulta o tema dado, usando la puntuacion del cross-encoder como senal de relevancia.
- Despliegue en dispositivos de borde: la version de 17 MB (fp8) o 28 MB (mxfp4) cabe en memoria de dispositivos con microcontroladores o NPUs, permitiendo reranking local sin conexion.

## Benchmarks y rendimiento

Las metricas de calidad y rendimiento disponibles corresponden al propio modelo exportado y estan medidas con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K. La columna de calidad muestra el nDCG@10 en el conjunto `squad-en` (o fidelidad frente al grafo float32 cuando aplica), comparando precisiones del mismo modelo:

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 68 MB | GPU, CPU, WebGPU, WASM | nDCG@10 squad-en: 95.14 % | 191.6 ejecuciones/s (GPU) | 267 MB |
| fp16 | 34 MB | GPU, CPU, WebGPU, WASM | nDCG@10 squad-en: 94.61 % | 203.8 ejecuciones/s (GPU) | 237 MB |
| fp8 | 17 MB | TensorRT, CUDA | nDCG@10 squad-en: 94.54 % | 306.9 ejecuciones/s | 183 MB |
| int16 | 56 MB | NPU, CPU, WebNN, WASM | nDCG@10 squad-en: 94.08 % | no medido | no medido |
| int8 | 56 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad frente a float32: 0.952 | 135.2 ejecuciones/s (CPU) | 68 MB |
| q4 | 54 MB | CPU, WASM | nDCG@10 squad-en: 95.21 % | 162.0 ejecuciones/s | 63 MB |
| mxfp4 | 28 MB | TensorRT, CPU | nDCG@10 squad-en: 94.59 % | no medido | no medido |

Notas del autor: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16; la calidad de mxfp4 se midio con los mismos pesos decodificados a float16 porque ONNX Runtime 1.29 no dispone de kernel para flotantes de 4 bits en la maquina de pruebas; las celdas vacias indican mediciones no realizadas en las condiciones de esa precision. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en GPU: la variante fp16 ocupa 237 MB de memoria de proceso con carga ligera; fp8 reduce el uso a 183 MB y fp32 a 267 MB. Cabe con holgura en cualquier GPU consumer (RTX 4070 Ti de 12 GB fue la usada en las mediciones; tambien cabe en GPUs con 4-6 GB).
- Inferencia en CPU: las variantes int8 (68 MB de memoria) y q4 (63 MB) estan pensadas para CPU, con 135.2 y 162.0 ejecuciones/s respectivamente en un Intel i7-8700K.
- Aceleradores y borde: int16 y mxfp4 orientados a NPU, TensorRT y CPU; int8 tambien con soporte NPU, WebNN y WASM.
- Navegador: WebGPU requiere onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]`; WASM funciona con cualquiera de las dos importaciones, aunque el autor advierte que la importacion `onnxruntime-web` con el proveedor WebGPU antiguo produce salidas incorrectas en algunos grafos fp16.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js), compatible con Text Embeddings Inference y endpoints compatibles; TensorRT para fp8 y mxfp4.
- Latencia y throughput: segun la tabla anterior (por ejemplo, 191.6-306.9 ejecuciones/s en GPU segun precision; 135-162 ejecuciones/s en CPU). Cada ejecucion corresponde al procesamiento de todos los componentes sobre las entradas grabadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de modelos comparables de la misma categoria (cross-encoders o rerankers de ~17m parametros de arquitectura ModernBERT). La unica comparacion directa posible es entre las propias precisiones del mismo modelo (ver tabla de benchmarks). No disponible para modelos alternativos.

| Modelo | Parametros | Contexto | nDCG@10 squad-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ettin reranker 17m v1 ONNX (fp32) | 17m | no disponible | 95.14 % | Apache 2.0 | ONNX (este repositorio) |
| Ettin reranker 17m v1 ONNX (q4) | 17m | no disponible | 95.21 % | Apache 2.0 | ONNX cuantizado |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo esta orientado al ingles; el soporte para otros idiomas no esta documentado ni garantizado.
- Dimension de contexto: no se proporciona la longitud maxima de contexto del modelo en la informacion disponible, por lo que debe verificarse antes de usarlo con documentos largos.
- Riesgo de alucinacion: el reranker no genera texto, pero puede puntuar como relevantes pasajes incorrectos o sesgados; su salida debe tratarse como senal probabilistica y no como verdad absoluta.
- Cuantizacion: int8 tiene una fidelidad de 0.952 frente a float32 (menor que otras precisiones); mxfp4 no tiene velocidad ni memoria medidas y solo es recomendable en GPUs con soporte para FP4.
- Comportamiento en navegador: el proveedor WebGPU antiguo de `onnxruntime-web` produce salidas incorrectas con algunos grafos fp16; debe usarse onnxruntime-web 1.30 o posterior importando `onnxruntime-web/webgpu`.
- Licencia: Apache 2.0, permite uso comercial sin restricciones adicionales segun el autor, pero conviene verificar las condiciones de la licencia del modelo base original.
- Sesgos: no se documentan evaluaciones de sesgo ni de robustez en la informacion proporcionada.
- Origen: el repositorio es una cuantizacion y exportacion realizada por un usuario (Younicorn), no una publicacion del equipo que desarrollo el modelo original; conviene auditar las variantes antes de desplegarlas en produccion.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/ettin-reranker-17m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-17m-v1
- Otros enlaces relevantes (papers, blogs, demos): no disponibles en la informacion proporcionada.
