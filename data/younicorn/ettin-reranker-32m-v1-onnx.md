# Younicorn/ettin-reranker-32m-v1-ONNX

## Resumen

Ettin-reranker-32m-v1-ONNX es la conversion a ONNX del cross-encoder cross-encoder/ettin-reranker-32m-v1, publicada por el usuario Younicorn. Se trata de un modelo de reranking de 32 millones de parametros basado en arquitectura ModernBERT, pensado para reordenar documentos recuperados en pipelines de busqueda y RAG (retrieval-augmented generation).

El repositorio destaca por ofrecer todas las precisiones de cuantizacion en un unico lugar, con ficheros organizados como `onnx/{componente}_{precision}.onnx` acompanados de sus pesos externos (`*.onnx_data`). Para cada precision se reportan datos medidos de tamano, fidelidad respecto al grafo float32, velocidad y memoria, lo que facilita elegir el equilibrio adecuado entre rendimiento y huella de memoria en funcion del hardware destino.

Su relevancia actual radica en que permite ejecutar el reranker en entornos muy diversos: desde GPUs CUDA y TensorRT hasta CPU, NPU, WebNN, WebGPU y WASM en navegador, con opciones que van de 20 MB a 128 MB por grafo. Con licencia Apache 2.0 y compatibilidad con text-embeddings-inference, es una pieza util para integrar reranking de bajo coste en aplicaciones de busqueda y RAG, incluidas aquellas que se ejecutan en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (cross-encoder) |
| Parametros totales | 32 millones (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, ~4,5 bits), mxfp4 (MXFP4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); el repo ocupa 0,8 GB |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT, una arquitectura de transformer encoder con mejoras sobre BERT tradicional (atencion de contexto largo, RoPE, etc.). El modelo puntua pares (consulta, documento) y sirve para reranking; en la model card se indica que el dataset utilizado tiene 143.393.475 ejemplos y que la funcion de perdida es MSELoss. No se especifica si se empleo RLHF, DPO u otro metodo de ajuste posterior.

Esta version publicada por Younicorn no reentrena el modelo: convierte el modelo base a grafos ONNX en multiples precisiones y mide la fidelidad de cada una respecto al grafo float32 de referencia mediante similitud coseno sobre entradas reales. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Se documenta que `mxfp4` almacena pesos en bloques de 32 con una escala compartida (OCP Microscaling), y que la fidelidad se midio decodificando esos pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel FP4 en el equipo de pruebas.

## Capacidades

- Reranking de pares (consulta, documento) para busqueda y RAG.
- Puntuacion de relevancia de documentos ordenados por un retriever previo.
- Compatibilidad con text-embeddings-inference (endpoints compatibles).
- Ejecucion en Python, C++, C# y transformers.js mediante ONNX Runtime.
- Ejecucion en navegador con WebGPU (onnxruntime-web 1.30 o superior) y WASM.
- Despliegue en GPU (CUDA, TensorRT), CPU, NPU, WebNN y WASM.
- Modelo en ingles (`en`); no se declaran capacidades multilingues.

## Casos de uso

- Busqueda documental con reranking en backend: recuperar candidatos con un retriever vectorial o BM25 y reordenarlos con el cross-encoder, usando la variante `fp16` o `fp8` en GPU para minimizar latencia.
- Pipelines RAG de bajo coste: integrar el modelo en fases de post-recuperacion antes de pasar el contexto al LLM, usando `int8` o `q8` en CPU si no hay GPU disponible (40,8 runs/s en CPU con `int8` en las pruebas del autor).
- Ejecucion en navegador: usar la variante `yd-q4sf16` (20 MB) o `fp16` (64 MB) con ONNX Runtime WebGPU para reranking local en aplicaciones cliente, sin enviar datos al servidor.
- Despliegue en dispositivos perifericos o NPU: emplear `int16` (91 MB) o `int8` (33 MB) en NPU/WebNN para reranking en hardware con aceleradores de baja potencia.
- Servicios de busqueda interna: servir el modelo detras de una API compatible con text-embeddings-inference para estandarizar el reranking en toda la organizacion.
- Filtrado de resultados en foros o bases de conocimiento: usar `mxfp4` o `fp8` en GPUs con soporte TensorRT/FP4 para reducir el coste por consulta cuando el volumen de trafico es alto.
- Evaluacion offline de motores de busqueda: ejecutar la variante `fp32` de referencia como patron de comparacion para validar la calidad de configuraciones alternativas.

## Benchmarks y rendimiento

Resultados medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a CPU). La calidad se mide como NDCG@10 en el subconjunto squad-en del dataset de reranking; la fidelidad es la similitud coseno con el grafo float32.

| Precision | Tamano | Ejecuta en | Calidad (NDCG@10 squad-en) | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 128 MB | GPU, CPU, WebGPU, WASM | 95,96 % | referencia | 146,9 runs/s (GPU) | 335 MB |
| fp16 | 64 MB | GPU, CPU, WebGPU, WASM | 95,96 % | 1,000 | 152,3 runs/s (GPU) | 267 MB |
| fp8 | 33 MB | TensorRT, CUDA | 96,22 % | 1,000 | 249,7 runs/s | 234 MB |
| int16 | 91 MB | NPU, CPU, WebNN, WASM | 95,80 % | 1,000 | no disponible | no disponible |
| int8 | 33 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0,968 | 40,8 runs/s (CPU) | 60 MB |
| q8 | 34 MB | CPU, WASM | 95,61 % | 1,000 | 20,0 runs/s | 67 MB |
| yd-q4sf16 | 20 MB | GPU, CPU, WebGPU, WASM | 95,78 % | 0,994 | 143,3 runs/s (GPU) | 225 MB |
| mxfp4 | 46 MB | TensorRT, CPU | 95,34 % | 0,993 | no disponible | no disponible |

Notas del autor: la velocidad y memoria de `fp8` corresponden a la ganancia frente a `fp16` en TensorRT aplicada a la fila de `fp16`; las celdas vacias indican que no se midio en las condiciones propias de esa precision. Un "run" es una llamada a todos los componentes sobre entradas registradas. No se han publicado comparaciones con otros modelos de reranking en la informacion disponible.

## Requisitos de hardware

- VRAM/huella en GPU: de 128 MB (fp32, grafo) a 20 MB (yd-q4sf16) en pesos; memoria total de proceso de 225 a 335 MB segun precision.
- GPU de referencia: NVIDIA RTX 4070 Ti (12 GB). No se aportan datos para A100, H100 ni otras GPUs.
- Cabe en GPU consumer: si; la RTX 4070 Ti logra de 143 a 250 runs/s segun precision (fp16, fp8, yd-q4sf16).
- CPU: Intel i7-8700K de referencia; `int8` rinde 40,8 runs/s y `q8` 20,0 runs/s.
- NPU, WebNN y WASM: soportados por `int16`, `int8` y `q8`; no hay cifras de latencia en esos entornos.
- WebGPU: requiere onnxruntime-web 1.30 o superior e importar `onnxruntime-web/webgpu`; con la importacion por defecto (`onnxruntime-web`) las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas. WASM funciona desde ambas importaciones.
- `mxfp4`: pensado para GPUs con computo FP4; ONNX Runtime 1.29 no tiene kernel FP4 en el equipo de pruebas, por lo que no se reportan velocidad ni memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web), TensorRT, CUDA, WebNN, WASM, NPU y text-embeddings-inference.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de reranking (como bge-reranker o similares) ni datos de rendimiento de terceros.

## Limitaciones y advertencias

- Solo ingles: el modelo declara `language: ["en"]`; no hay garantia de calidad en castellano u otros idiomas.
- Longitud de contexto no especificada en la model card; el comportamiento con documentos muy largos no esta documentado en la informacion disponible.
- La variante `int8` pierde fidelidad (coseno 0,968) y no se reporta su NDCG@10; no se recomienda como referencia de calidad.
- `mxfp4` no se ha podido medir en cuanto a velocidad y memoria con ONNX Runtime 1.29; su uso en produccion requiere GPUs con soporte FP4.
- En navegador, es obligatorio importar onnxruntime-web 1.30 o superior especificamente con `onnxruntime-web/webgpu` para evitar fallos de carga o salidas incorrectas con `yd-q4sf16` y algunos `fp16`.
- La memoria reportada es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Licencia Apache 2.0: permisiva para uso comercial. Conviene verificar la licencia del modelo base `cross-encoder/ettin-reranker-32m-v1` en su repositorio.
- No hay comparaciones publicadas frente a otros rerankers en la informacion disponible, por lo que la eleccion entre alternativas deberia validarse con pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-32m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-32m-v1
