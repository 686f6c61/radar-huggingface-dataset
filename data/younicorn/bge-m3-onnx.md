# Younicorn/bge-m3-ONNX

## Resumen

`bge-m3-ONNX` es una conversión a formato ONNX del modelo de embeddings `BAAI/bge-m3`, publicada por el usuario Younicorn. El objetivo es ofrecer grafos ONNX listos para ejecutar en cualquier runtime compatible (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT) sin depender de PyTorch, empaquetando múltiples precisiones en un único repositorio.

El modelo base `BAAI/bge-m3` es un modelo de recuperación de información multilingüe de tipo encoder basado en la arquitectura XLM-RoBERTa. Esta conversión mantiene la funcionalidad de generación de embeddings para tareas de búsqueda y recuperación, con variantes que van desde `fp16` (1.136 MB) hasta `q8` (569 MB), permitiendo desplegar en GPU, CPU, NPU o navegador según las necesidades.

Es relevante porque facilita el despliegue de un modelo de retrieval multilingüe en entornos donde PyTorch no es viable, con métricas de fidelidad medidas frente al grafo original en float32 y velocidades de hasta 2.186 queries/s en GPU con la variante `fp8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4, q8 (int8 dinamico), yd-q4sf16 (4.5 bits promedio, computo fp16) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base BAAI/bge-m3 es multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a `BAAI/bge-m3`, un modelo basado en XLM-RoBERTa orientado a generacion de embeddings para recuperacion de informacion. Esta publicacion no entrena un modelo nuevo: convierte los pesos del modelo base a grafos ONNX en distintas precisiones.

Las precisiones disponibles son: `fp16` (pesos y computo en float16), `fp8` (FP8 E4M3, W8A8), `int16` (activaciones int16 y pesos int8, A16W8), `mxfp4` (pesos MXFP4 de 4 bits en bloques de 32), `q8` (int8 dinamico en pesos y activaciones) y `yd-q4sf16` (Youni Dynamic, 4.5 bits de media con computo en float16). Los grafos en float32 se usan como referencia para medir fidelidad pero no se publican. No se proporciona informacion sobre datos de entrenamiento, tokens vistos ni tecnicas de alineacion.

## Capacidades

- Generacion de embeddings de texto para tareas de retrieval y busqueda semantica.
- Recuperacion bilingue y multilingue (el modelo base BAAI/bge-m3 es multilingue).
- Ejecucion en multiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, NPU y CPU.
- Seleccion de precision segun el hardware objetivo, con seis variantes publicadas.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso (es un modelo de embeddings, no un LLM generativo).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en produccion: generar embeddings de documentos y consultas con la variante `fp16` en GPU para obtener hasta 1.698 queries/s, adecuado para motores de busqueda interna o RAG.
- Recuperacion en navegador: usar la variante `q8` (569 MB) con transformers.js o WASM para busqueda semantica completamente en cliente sin backend.
- Sistemas RAG en CPU: desplegar `q8` o `yd-q4sf16` en servidores sin GPU, con 23.9 queries/s en CPU (i7-8700K) para la variante `q8`, suficiente para cargas moderadas.
- Deduplicacion y clustering de documentos: calcular embeddings por lotes y agrupar por similitud coseno en pipelines de limpieza de datos.
- Busqueda multilingue bilingue: aprovechar la evaluacion en `bitext-fr-en` (ndcg10 100 %) para sistemas que cruzan idiomas en consultas y corpus.
- Despliegue en dispositivos edge con NPU: usar la variante `int16` (A16W8) en hardware con acelerador neuronal o WebNN.
- Inferencia de alta velocidad en TensorRT: la variante `fp8` alcanza 2.186 queries/s en GPU con CUDA/TensorRT, adecuada para servicios de retrieval de baja latencia.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (ndcg10 bitext-fr-en) | Calidad (ndcg10 squad-en) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.136 MB | 100,00 % | 86,82 % | 1.698,6 queries/s (GPU) | 1.295 MB |
| fp8 | 645 MB | 100,00 % | 85,80 % | 2.186,0 queries/s | 1.104 MB |
| int16 | 1.589 MB | 100,00 % | 86,86 % | no disponible | no disponible |
| mxfp4 | 801 MB | 100,00 % | 86,56 % | no disponible | no disponible |
| q8 | 569 MB | 100,00 % | 86,47 % | 23,9 queries/s (CPU) | 326 MB |
| yd-q4sf16 | 591 MB | 100,00 % | 86,60 % | 1.655,8 queries/s (GPU) | 785 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se mide como similitud coseno de las salidas frente al grafo float32 en entradas reales. La velocidad y memoria de `fp8` corresponden a la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`.

## Requisitos de hardware

- VRAM estimada: entre 326 MB (`q8` en CPU) y 1.295 MB (`fp16` en GPU) en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: RTX 4070 Ti (medida de referencia); cualquier GPU con CUDA para `fp16`, `fp8` y `yd-q4sf16`; TensorRT para `fp8` y `mxfp4`.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs consumer de 8 GB o mas, y las variantes cuantizadas (`q8`, `yd-q4sf16`, `mxfp4`) caben en menos de 1 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WASM, WebNN, TensorRT, NPU.
- Latencia y throughput: 1.698,6 queries/s con `fp16` en GPU; 2.186,0 queries/s con `fp8` en TensorRT; 1.655,8 queries/s con `yd-q4sf16` en GPU; 23,9 queries/s con `q8` en CPU (i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bge-m3-ONNX | no disponible | no disponible | MIT | ONNX (multiples precisiones) | Hugging Face |
| BAAI/bge-m3 (original) | no disponible | no disponible | MIT | PyTorch/safetensors | Hugging Face |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La model card no detalla sesgos conocidos ni composicion del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la calidad de recuperacion depende del dominio y del idioma; solo se reportan evaluaciones en `bitext-fr-en` y `squad-en`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad sin reconstruirlos.
- La velocidad y memoria de `fp8` se derivan de la ganancia medida en TensorRT sobre `fp16`, no de una medicion directa en condiciones propias.
- El repositorio ocupa 8,4 GB por incluir todas las precisiones; en produccion conviene descargar solo la variante necesaria.
- Licencia MIT heredada de BAAI/bge-m3: permite uso comercial, pero conviene verificar los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/bge-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-m3
