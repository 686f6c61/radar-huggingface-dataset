# Younicorn/bge-small-en-v1.5-ONNX

## Resumen

`Younicorn/bge-small-en-v1.5-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de embeddings `BAAI/bge-small-en-v1.5`, orientado a similitud semantica y recuperacion de informacion en ingles. Lo publica el usuario Younicorn y su aportacion principal no es un modelo nuevo, sino un empaquetado unificado de varias precisiones (fp32, fp16, fp8, int16 y una cuantizacion dinamica propietaria de 4,5 bits) en un unico repositorio de 0,4 GB, pensado para cargarse directamente con ONNX Runtime en Python, C++, C#, transformers.js o navegador.

El modelo base es un transformer tipo BERT pequeno (arquitectura encoder) especializado en generar representaciones vectoriales para tareas de sentence-similarity y feature-extraction, evaluado en MTEB. La relevancia practica del repositorio radica en que ofrece variantes ligeras (desde 27 MB) con perdida de calidad medida y documentada, lo que facilita el despliegue en entornos con restricciones de memoria, CPU, NPU o incluso WebGPU/WASM en el navegador.

No se dispone de datos sobre el numero exacto de parametros, la longitud de contexto ni los detalles de entrenamiento en la informacion proporcionada; se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), modelo base BAAI/bge-small-en-v1.5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (dinamica, ~4,5 bits, computo fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (heredada de BAAI/bge-small-en-v1.5) |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no define un entrenamiento propio: redistribuye el modelo `BAAI/bge-small-en-v1.5` convertido a ONNX en varias precisiones. La arquitectura subyacente es un transformer encoder tipo BERT de la familia "small", optimizado para producir embeddings de frases y pasajes utilizables en busqueda semantica y recuperacion. Cada grafo se publica como `onnx/{component}_{precision}.onnx` acompanado de sus pesos externos `*.onnx_data`.

Las precisiones disponibles y sus caracteristicas declaradas son: `fp32` (pesos y computo float32, 133 MB), `fp16` (67 MB), `fp8` (pesos y activaciones FP8 E4M3, esquema W8A8, 34 MB, orientado a TensorRT y CUDA), `int16` (activaciones int16 y pesos int8, A16W8, 70 MB, orientado a NPU, CPU, WebNN y WASM) y `yd-q4sf16` ("Youni Dynamic", 4,5 bits de media con computo float16, 27 MB). El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. Se desconoce el numero de tokens de entrenamiento, la composicion del dataset y si hubo etapas de RLHF o DPO; no disponible.

## Capacidades

- Generacion de embeddings de frases y pasajes para similitud semantica y recuperacion (retrieval).
- Extraccion de caracteristicas (pipeline `feature-extraction`).
- Soporte de busqueda semantica en ingles, evaluado en tareas MTEB (retrieval bitext-fr-en y squad-en).
- Ejecucion en multiples runtimes: ONNX Runtime en Python, C++, C#, transformers.js, y en navegador via WebGPU y WASM (con onnxruntime-web 1.30 o superior para el proveedor WebGPU actual).
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: es un modelo de embeddings, no un LLM generativo.

## Casos de uso

- Busqueda semantica en aplicaciones web: el modelo genera embeddings de consultas y documentos en ingles; con la variante `yd-q4sf16` (27 MB) o `fp16` (67 MB) se puede ejecutar la inferencia en el navegador con WebGPU o WASM sin servidor, manteniendo un ndcg10 de 70,80 % en bitext-fr-en y 82,11 % en squad-en.
- Recuperacion aumentada (RAG) en pipelines de documentacion tecnica en ingles: indexar fragmentos con `fp32` o `fp16` y consultar en tiempo real; el throughput medido de 2671,2 queries/s (fp32) y 3465,4 queries/s (fp16) en RTX 4070 Ti permite servir cargas altas con una sola GPU consumer.
- Deduplicacion y agrupacion de contenidos: calcular similitud coseno entre embeddings de articulos, tickets o registros para detectar duplicados; la variante `int16` (A16W8) es adecuada para ejecucion en CPU o NPU en entornos sin GPU.
- Clasificacion y enrutado de tickets de soporte: usar los embeddings como entrada de un clasificador ligero para asignar categoria o prioridad; el modelo base esta entrenado para similitud de frases, lo que facilita el prototipado por comparacion con ejemplos etiquetados.
- Sistemas de recomendacion basados en contenido: representar items y preferencias del usuario como vectores y recuperar los mas proximos; la variante `fp8` en TensorRT ofrece 4357,8 queries/s con una perdida de calidad minima (ndcg10 71,99 % en bitext-fr-en frente a 72,29 % en fp32).
- Despliegue en dispositivos edge o navegador: la variante `yd-q4sf16` con 235 MB de memoria de proceso y 2035,4 queries/s en GPU permite integrar busqueda semantica en extensiones o aplicaciones web cliente; `int16` cubre escenarios WebNN/WASM en CPU.
- Filtrado y moderacion de contenido en ingles: comparar embeddings de textos entrantes con un conjunto de referencia de contenidos permitidos o prohibidos para una primera capa de cribado de bajo coste.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados por el autor corresponden a evaluaciones de retrieval (ndcg10) y a mediciones en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo fp32.

| Precision | Tamano | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| fp32 | 133 MB | 72,29 % | 82,04 % | 2671,2 queries/s (GPU) | 385 MB |
| fp16 | 67 MB | 72,31 % | 82,02 % | 3465,4 queries/s (GPU) | 279 MB |
| fp8 | 34 MB | 71,99 % | 81,64 % | 4357,8 queries/s | 250 MB |
| int16 | 70 MB | 72,21 % | 81,82 % | no disponible | no disponible |
| yd-q4sf16 | 27 MB | 70,80 % | 82,11 % | 2035,4 queries/s (GPU) | 235 MB |

Notas del autor: la velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; las celdas vacias no se midieron en las condiciones propias de esa precision. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: el grafo `fp32` ocupa 133 MB de pesos y 385 MB de memoria de proceso en carga ligera; `fp16` 67 MB y 279 MB; `fp8` 34 MB y 250 MB; `yd-q4sf16` 27 MB y 235 MB. Con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB) con CUDA; por el tamano del modelo cabe en practicamente cualquier GPU consumer con CUDA (GTX 1060 en adelante, RTX 20/30/40). `fp8` requiere TensorRT o CUDA con soporte FP8. No se proporcionan datos especificos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja; tambien en CPU (i7-8700K usado en las mediciones), NPU (variante `int16`) y navegador via WebGPU o WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM, version 1.30 o superior para el proveedor WebGPU actual), TensorRT (para `fp8`), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: 2671,2 queries/s en `fp32`, 3465,4 en `fp16`, 4357,8 en `fp8` y 2035,4 en `yd-q4sf16`, medidos en GPU RTX 4070 Ti con ONNX Runtime 1.29. No hay datos de latencia por consulta ni de rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (retrieval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bge-small-en-v1.5-ONNX (este) | no disponible (base BERT small) | no disponible | ndcg10 72,29 % (bitext-fr-en, fp32) / 82,04 % (squad-en, fp32) | MIT | ONNX en Hugging Face, 101 descargas |
| BAAI/bge-small-en-v1.5 | no disponible | no disponible | referencia fp32 del anterior (mismos grafos) | MIT | Hugging Face, modelo base |
| BAAI/bge-base-en-v1.5 | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |
| BAAI/bge-large-en-v1.5 | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |

La comparativa se limita a los modelos de la misma familia BGE, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. La diferencia clave de este repositorio frente al modelo base es la disponibilidad de grafos ONNX cuantizados con metricas de fidelidad y rendimiento publicadas.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles: el tag de idioma es `en`; no se garantiza calidad en otros idiomas, aunque se reporten evaluaciones en bitext-fr-en.
- Es un modelo de embeddings, no un LLM: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud semantica puede producir recuperaciones erroneas en dominios muy especializados; conviene validar con datos propios.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al heredar el modelo base BAAI, los sesgos de este se trasladan.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el autor indica que la licencia es la de BAAI/bge-small-en-v1.5.
- Caveats de produccion: en navegador, la variante `yd-q4sf16` (capas de 8 bits) no carga y algunos grafos `fp16` dan salidas incorrectas si se usa el import antiguo `onnxruntime-web`; es necesario `onnxruntime-web/webgpu` 1.30 o superior para el proveedor WebGPU actual. `fp8` requiere TensorRT o CUDA. Las celdas de velocidad y memoria vacias en la tabla del autor no se midieron en las condiciones propias de esa precision.
- El repositorio tiene 101 descargas y 0 likes en el momento de la consulta; es un empaquetado de terceros, no oficial de BAAI, por lo que conviene verificar la integridad de los grafos antes de usarlos en produccion.
- No se dispone de datos sobre longitud de contexto, numero de parametros ni detalles de entrenamiento; si estos son criticos para el caso de uso, deben consultarse en la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-small-en-v1.5-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
