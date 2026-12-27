# Younicorn/bge-reranker-v2-m3-ONNX

## Resumen

Younicorn/bge-reranker-v2-m3-ONNX es un paquete de grafos ONNX del modelo de reranking BAAI/bge-reranker-v2-m3, un clasificador de cruce (cross-encoder) basado en XLM-RoBERTa que puntúa pares consulta-documento para reordenar resultados de recuperación. Lo publica el usuario Younicorn el 12 de diciembre de 2026 y su valor está en reunir en un único repositorio seis precisiones (fp16, fp8, int8, q8, q4f16 y mxfp4) con sus pesos externos, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El modelo base resuelve la segunda fase de un pipeline RAG o de búsqueda: tras una recuperación inicial con un bi-encoder, reordena los candidatos con mayor precisión. Al estar exportado a ONNX y cuantizado, permite ejecutar el reranker en CPU, GPU, NPU, WebGPU o WASM, con tamaños que van de 570 MB (fp8 y q8) a 1.364 MB (int8), y con una fidelidad respecto al grafo float32 de referencia de 0,998 en el caso de int8. El repositorio ocupa 7,8 GB en total.

Es relevante ahora porque la inferencia en navegador y en dispositivos sin GPU dedicada se ha vuelto práctica con ONNX Runtime 1.29/1.30, y este paquete elimina el trabajo de exportar y cuantizar el reranker de BAAI, que es uno de los más usados en pipelines multilingües de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder, text-classification) exportado a ONNX |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int8 estatico (W8A8), q8 dinamico, q4f16 (pesos de 4 bits con computo fp16), mxfp4 (floats de 4 bits en bloques de 32 con escala compartida) |
| Idiomas soportados | multilingue (la model card declara `language: ["multilingual"]`; no se detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); no se publican los grafos float32 |

## Arquitectura y entrenamiento

El modelo base es BAAI/bge-reranker-v2-m3, un cross-encoder de la familia XLM-RoBERTa que recibe pares (consulta, documento) y emite una puntuación de relevancia que se usa para reordenar. Este repositorio no contiene un entrenamiento nuevo: contiene la exportación a ONNX de ese modelo base en varias precisiones, con los pesos externos almacenados junto a cada grafo bajo el patrón `onnx/{componente}_{precision}.onnx`.

Las precisiones cuantizadas se construyen a partir de un grafo float32 de referencia que no se publica. El autor indica que las variantes que perdían calidad o no aportaban nada se eliminaron y no aparecen en el repositorio. Para mxfp4, ONNX Runtime 1.29 no dispone de kernel que compute floats de 4 bits en la máquina de pruebas del autor, por lo que su calidad se midió decodificando esos mismos pesos a float16; está pensado para GPU que computen FP4. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de pares consulta-documento y reranking de resultados de búsqueda (pipeline `text-classification`).
- Ejecución en múltiples backends de ONNX Runtime: CPU, CUDA, TensorRT, WebNN, NPU, WebGPU y WASM.
- Uso en navegador mediante `onnxruntime-web` 1.30 o posterior, con proveedor WebGPU (`executionProviders: ["webgpu"]`) o fallback a WASM.
- Soporte multilingüe heredado del modelo base XLM-RoBERTa (la model card declara `multilingual` sin listado de idiomas).
- Compatible con Text Embeddings Inference y con `endpoints_compatible` según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo de clasificación, no generativo.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los 50-100 documentos más similares con un bi-encoder, el cross-encoder puntúa cada par consulta-fragmento y reordena; usar la versión `fp16` en GPU o `q8` en CPU según el presupuesto de latencia.
- Búsqueda en navegador con privacidad del cliente: con `onnxruntime-web` 1.30 y WebGPU, cargar el grafo `q4f16` o `fp16` (702 MB o 1.136 MB) y reordenar resultados sin enviar consultas a un servidor.
- Despliegue en CPU de bajo coste: la variante `q8` (570 MB, 4,1 runs/s en un Intel i7-8700K) o `int8` (325 MB de memoria en proceso, 6,4 runs/s) permiten servir reranking multilingüe en máquinas sin GPU.
- Servicio de alto rendimiento en GPU: `fp8` sobre TensorRT o CUDA alcanza 115,9 runs/s con 570 MB de tamaño y 1.019 MB de memoria, adecuado para picos de tráfico en atención al cliente o búsqueda empresarial.
- Evaluación de calidad de recuperación en CI: fijar una batería de pares con ndcg10 conocido (bitext-fr-en, squad-en) y verificar que la cuantización elegida no degrada la métrica antes de promover a producción.
- Aplicaciones de escritorio o embebidas en C++/C#: cargar directamente los grafos ONNX con pesos externos en herramientas de escritorio con NPU o WebNN, sin dependencias de Python.
- Filtrado y priorización de resultados multilingües: reordenar candidatos en varios idiomas con un único modelo, aprovechando la naturaleza multilingüe del base y el tamaño reducido de las variantes `q8`/`q4f16`.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (calidad medida como ndcg10 en dos tareas de reranking; velocidad y memoria en un Intel i7-8700K y una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.136 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en ndcg10 100,00 % · squad-en ndcg10 97,50 % | 87,8 runs/s (GPU) | 1.311 MB |
| fp8 | 570 MB | TensorRT, CUDA | bitext-fr-en ndcg10 99,82 % · squad-en ndcg10 97,58 % | 115,9 runs/s | 1.019 MB |
| int8 | 1.364 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad a float32 0,998 | 6,4 runs/s (CPU) | 325 MB |
| q8 | 570 MB | CPU, WASM | bitext-fr-en ndcg10 100,00 % · squad-en ndcg10 97,74 % | 4,1 runs/s | 316 MB |
| q4f16 | 702 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en ndcg10 100,00 % · squad-en ndcg10 97,15 % | 74,3 runs/s (GPU) | 891 MB |
| mxfp4 | 691 MB | TensorRT, CPU | bitext-fr-en ndcg10 100,00 % · squad-en ndcg10 97,12 % | no medido | no medido |

Notas del autor: una ejecución es una llamada de todos los componentes sobre las entradas registradas; la velocidad y la memoria de `fp8` son su ganancia frente a `fp16` en TensorRT aplicada a la fila de `fp16`; la memoria es la del proceso con carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se publica el pico de VRAM; los datos de memoria en proceso son 1.311 MB (`fp16`), 1.019 MB (`fp8`), 891 MB (`q4f16`), 325 MB (`int8`), 316 MB (`q8`).
- GPU de referencia: el autor midió con una NVIDIA RTX 4070 Ti de 12 GB; `fp8` requiere TensorRT o CUDA, y `mxfp4` está destinado a GPU con cómputo FP4.
- Cabe en GPU de consumo: sí, tanto `fp16` como `q4f16` en modelos como la RTX 4070 Ti; `fp8` es la opción más ligera en tamaño (570 MB).
- Ejecución en CPU: `q8` (4,1 runs/s) e `int8` (6,4 runs/s y 325 MB de memoria) sobre un Intel i7-8700K.
- Backends de despliegue: ONNX Runtime (Python, C++, C#, WebNN), TensorRT, CUDA, NPU y WASM mediante `onnxruntime-web` 1.30 o posterior; etiquetado como compatible con Text Embeddings Inference.
- Latencia y throughput: los únicos datos disponibles son los de la tabla anterior; el resto no disponible.
- Navegador: en `onnxruntime-web` se debe importar `onnxruntime-web/webgpu` y crear la sesión con `executionProviders: ["webgpu"]`; el import plano conserva un proveedor WebGPU antiguo con el que algunos grafos `fp16` dan salidas incorrectas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Younicorn/bge-reranker-v2-m3-ONNX | no disponible (XLM-RoBERTa) | no disponible | ONNX con pesos externos, 6 precisiones | Apache 2.0 | ndcg10 97,12-97,74 % en squad-en segun precision; fidelidad 0,998 en int8 |
| BAAI/bge-reranker-v2-m3 | no disponible en la informacion proporcionada | no disponible | safetensors (formato habitual, no confirmado) | Apache 2.0 | no disponible |
| Otras variantes ONNX del mismo modelo base | no disponible | no disponible | ONNX | Apache 2.0 | no disponible |

El repositorio se diferencia de la versión original de BAAI por ofrecer grafos ONNX multibackend ya cuantizados y medidas de calidad y velocidad publicadas, frente a unas distribuidas en safetensors. No se dispone de datos comparativos con otros rerankers de la mismo categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de clasificación/cross-encoder: no genera texto ni respalde* tareas de chat, agentes o tool calling.
- El autor no publica el grafo float32 de referencia; solo se pueden usar las precisiones publicadas.
- La variante `mxfp4` no tiene kernel que la compute en ONNX Runtime 1.29 en la máquina de pruebas: su rendimiento y memoria no están medidos y su uso real depende de hardware con cómputo FP4.
- Requiere `onnxruntime-web` 1.30 o posterior para usar WebGPU de forma correcta; con el import plano, algunos grafos `fp16` producen salidas erróneas en navegador.
- La memoria en proceso publicada corresponde a carga ligera y lotes pequeños; lotes mayores o el pool por defecto de ONNX Runtime la aumentan.
- Los idiomas concretos y la longitud máxima de entrada no están documentados en el repositorio.
- No se documentan sesgos, tasas de alucinación (es una tarea de puntuación, no de generación) ni comportamiento fuera de la ventana de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial y modificación siempre que se mantengan los avisos de atribución y la licencia del modelo base.
- El repositorio tiene 7,8 GB y 98 descargas: la variante elegida debe descargarse selectivamente si el espacio es limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/bge-reranker-v2-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
