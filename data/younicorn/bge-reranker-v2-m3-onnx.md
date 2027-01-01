# Younicorn/bge-reranker-v2-m3-ONNX

## Resumen

`Younicorn/bge-reranker-v2-m3-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de reranking `BAAI/bge-reranker-v2-m3`, mantenido por el usuario Younicorn. Su proposito es ofrecer una version portable y optimizada del cross-encoder original, con todas las precisiones relevantes empaquetadas en un unico repositorio: fp16, fp8, int8, q8, q4f16 y mxfp4. Esto permite ejecutar el reranker en ONNX Runtime desde Python, C++, C#, transformers.js o directamente en navegador mediante WebGPU y WASM.

El modelo subyacente es un cross-encoder basado en XLM-RoBERTa que asigna una puntuacion de relevancia a un par consulta-documento, una pieza clave en pipelines de recuperacion (RAG) donde un primer recuperador devuelve decenas de candidatos y hace falta reordenarlos con mayor precision. El repositorio no introduce cambios en los pesos mas alla de la cuantizacion: todas las variantes se derivan del grafo float32 de referencia, que no se publica.

Es relevante ahora porque permite desplegar un reranker multilingue de calidad sin depender de PyTorch, reduciendo el consumo de memoria hasta cifras de 316 MB (q8 en CPU) o 462 MB (q4f16 en GPU), y habilitando escenarios de busqueda semantica en entornos con recursos limitados, navegador o hardware heterogeneo. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder basado en transformer) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int8 estatico (W8A8), q8 dinamico, q4f16, mxfp4 |
| Idiomas soportados | multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicadas (tamano del fichero cargado, calidad y fidelidad frente al grafo float32):

| Precision | Tamano | Ejecuta en | Calidad (ndcg10) | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.136 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 100,00 %; squad-en 97,50 % | 1,000 | 87,8 runs/s (GPU) | 1.311 MB |
| fp8 | 570 MB | TensorRT, CUDA | bitext-fr-en 99,82 %; squad-en 97,58 % | 1,000 | 115,9 runs/s | 1.019 MB |
| int8 | 597 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0,998 | 5,7 runs/s (CPU) | 624 MB |
| q8 | 570 MB | CPU, WASM | bitext-fr-en 100,00 %; squad-en 97,74 % | 0,997 | 4,1 runs/s | 316 MB |
| q4f16 | 462 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 100,00 %; squad-en 97,15 % | 0,995 | 73,7 runs/s (GPU) | 663 MB |
| mxfp4 | 691 MB | TensorRT, CPU | bitext-fr-en 100,00 %; squad-en 97,12 % | 0,995 | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo base `BAAI/bge-reranker-v2-m3` es un cross-encoder XLM-RoBERTa que procesa conjuntamente la consulta y el documento y devuelve una puntuacion de relevancia, a diferencia de los bi-encoders de embeddings que codifican ambos por separado. Este repositorio no modifica la arquitectura ni los pesos originales: exporta el grafo a ONNX y genera variantes cuantizadas con `onnx/{component}_{precision}.onnx` y pesos externos contiguos. Las variantes que perdian calidad o no ofrecian ganancia fueron descartadas y no aparecen en la tabla.

Del entrenamiento original de BGE-reranker-v2-m3 (datos, uso de hard negatives, RLHF u otros metodos) no se aporta informacion en este repositorio; toda esa informacion corresponde a la model card del modelo base, aqui no disponible. Un detalle tecnico relevante de las variantes: mxfp4 almacena pesos en formato de 4 bits por bloques de 32 con una escala compartida (OCP Microscaling), pero ONNX Runtime 1.29 no dispone de kernel que compute FP4 en la maquina de pruebas, por lo que su calidad se midio decodificando los pesos a float16 y no se reportan velocidad ni memoria. La variante fp8 corresponde a FP8 E4M3 con pesos y activaciones (W8A8); int8 es cuantizacion estatica W8A8; q8 es cuantizacion dinamica.

## Capacidades

- Reranking de pares consulta-documento mediante clasificacion de relevancia (pipeline `text-classification`).
- Soporte multilingue (el modelo base esta etiquetado como multilingue; los idiomas concretos no se detallan).
- Ejecucion portable en ONNX Runtime desde Python, C++, C#, transformers.js y navegador.
- Ejecucion en navegador via WebGPU (`onnxruntime-web/webgpu` 1.30 o superior) y via WASM.
- Ejecucion en CPU (principalmente `q8` e `int8`), GPU con CUDA (fp16, fp8, q4f16) y TensorRT (fp8, mxfp4, int8).
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints compatibles.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento; es un componente de scoring.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un bi-encoder, el cross-encoder reordena los candidatos con mayor precision; la variante `q8` en CPU (316 MB) permite desplegarlo en servidores sin GPU.
- Busqueda semantica en navegador: con `q4f16` o `fp16` sobre WebGPU y `onnxruntime-web` 1.30+, se puede reordenar resultados en el cliente sin exponer la consulta a un backend.
- Atencion al cliente multilingue: dados los pares de preguntas frecuentes y la consulta del usuario, el modelo asigna puntuaciones de relevancia para elegir la respuesta correcta en articulos de helpdesk multilingues.
- Filtrado de resultados en foros o documentacion interna: ordenar issues, articulos de wiki o tickets por relevancia para una consulta concreta antes de generar una respuesta.
- Servicios de recomendacion de contenido textual: puntuar noticias o productos por relevancia frente a un perfil de usuario expresado en texto.
- Evaluacion offline de sistemas de recuperacion: usar `fp16` como referencia (fidelidad 1,000, ndcg10 97,50 % en squad-en) y comparar la calidad de otras variantes en condiciones controladas.
- Entornos con NPU o WebNN: la variante `int8` esta pensada para NPU, TensorRT, CPU, WebNN y WASM, utile en dispositivos edge.

## Benchmarks y rendimiento

Datos de calidad y fidelidad publicados en la model card (medidos en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | reranking bitext-fr-en (ndcg10) | reranking squad-en (ndcg10) | Fidelidad vs float32 | Velocidad |
|---|---|---|---|---|
| fp16 | 100,00 % | 97,50 % | 1,000 | 87,8 runs/s (GPU) |
| fp8 | 99,82 % | 97,58 % | 1,000 | 115,9 runs/s |
| q8 | 100,00 % | 97,74 % | 0,997 | 4,1 runs/s (CPU) |
| q4f16 | 100,00 % | 97,15 % | 0,995 | 73,7 runs/s (GPU) |
| mxfp4 | 100,00 % | 97,12 % | 0,995 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas reportadas son especificas de tarea de reranking y de fidelidad frente al grafo float32 de referencia.

## Requisitos de hardware

- VRAM/memoria: 1.311 MB en proceso para `fp16` (GPU), 1.019 MB para `fp8`, 663 MB para `q4f16`, 624 MB para `int8` en CPU, 316 MB para `q8` en CPU. Son cifras de carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU: CUDA (fp16, fp8, q4f16), TensorRT (fp8, mxfp4, int8). Las mediciones se hicieron sobre una NVIDIA RTX 4070 Ti de 12 GB.
- CPU: Intel i7-8700K como referencia; `q8` a 4,1 runs/s e `int8` a 5,7 runs/s.
- Cabe sobradamente en cualquier GPU consumer actual: cualquiera con mas de 1,5 GB libres, incluida RTX 3060, RTX 4060 o equipos con 8 GB de VRAM.
- Navegador: WebGPU con `onnxruntime-web` 1.30 o superior (la importacion `onnxruntime-web/webgpu`); WASM disponible en ambos imports.
- Despliegue: ONNX Runtime (Python, C++, C#, ONNX Runtime Web), transformers.js, Text Embeddings Inference y endpoints compatibles.
- Comportamiento: el rendimiento de `fp8` se deriva de la ganancia sobre `fp16` en TensorRT; para `mxfp4` no hay velocidad ni memoria medidas porque ONNX Runtime 1.29 no computa FP4 en la maquina de pruebas.

## Comparativa con modelos similares

| Modelo | Base | Tamano/parametros | Precision disponible | Licencia | Idiomas |
|---|---|---|---|---|---|
| Younicorn/bge-reranker-v2-m3-ONNX | XLM-RoBERTa (BGE-reranker-v2-m3) | no disponible (repositorio 8,9 GB) | fp16, fp8, int8, q8, q4f16, mxfp4 | Apache-2.0 | multilingue |
| BAAI/bge-reranker-v2-m3 | XLM-RoBERTa | no disponible | PyTorch (float32/16) | Apache-2.0 | multilingue |
| bge-reranker-base | XLM-RoBERTa | no disponible | PyTorch | MIT | multilingue |
| bge-reranker-large | XLM-RoBERTa | no disponible | PyTorch | MIT | multilingue |

La alternativa principal es el modelo base `BAAI/bge-reranker-v2-m3`, del que este repositorio solo aporta los grafos ONNX cuantizados; `bge-reranker-base` y `bge-reranker-large` son modelos de la generacion anterior, con menor capacidad y solo en formato PyTorch. No se han reportado datos comparativos de rendimiento entre estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo cubre la tarea de reranking; no genera texto ni respuestas y no debe usarse como generador.
- Riesgo de alucinacion bajo en lo relativo a generacion, pero las puntuaciones de relevancia pueden ser erroneas en dominios muy especializados; conviene calibrar umbrales con datos propios.
- Los idiomas concretos no estan detallados; el modelo base esta etiquetado como multilingue.
- La longitud de contexto del modelo no se indica en este repositorio.
- Los grafos float32 de referencia no se publican, por lo que la comparacion de fidelidad solo es posible en terminos de las metricas cocinadas por el autor.
- En WebGPU, usar la importacion `onnxruntime-web/webgpu` 1.30 o superior; con el import `onnxruntime-web` clasico, algunos grafos `fp16` producen salidas incorrectas.
- `mxfp4` requiere GPUs que computen FP4; con ONNX Runtime 1.29 no hay kernel y no se han medido velocidad ni memoria.
- Las cifras de memoria corresponden a carga ligera; conviene medir con los batches reales de produccion.
- Licencia Apache-2.0 heredada del modelo base: permisiva para uso comercial, sin restricciones adicionales conocidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-reranker-v2-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
