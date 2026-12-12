# Younicorn/ettin-reranker-17m-v1-ONNX

## Resumen

Ettin-reranker-17m-v1-ONNX es la distribucion en formato ONNX del modelo cross-encoder/ettin-reranker-17m-v1, un reranker (cross-encoder de reordenacion) de 17 millones de parametros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn como un repositorio que empaqueta el mismo modelo en nueve precisiones distintas, todas en un unico espacio de nombres `onnx/{componente}_{precision}.onnx` con pesos externos en ficheros `*.onnx_data` adyacentes. El objetivo es que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) pueda cargar los grafos directamente sin conversion adicional.

La relevancia de esta ficha es practica: no introduce un modelo nuevo, sino que facilita el despliegue del reranker base en entornos muy diversos, desde GPU de consumo hasta NPU, WebGPU o CPU pura. El tamano del repositorio es de 0,3 GB y la licencia es Apache 2.0, heredada del modelo base.

Al tratarse de una conversion y cuantizacion del modelo original, no hay informacion sobre datos de entrenamiento propios, idiomas soportados ni pipeline declarado. La model card se centra en las precisiones, sus metricas de calidad (nDCG@10 sobre SQuAD en ingles), velocidad y consumo de VRAM medidos en una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder para reranking), exportado a ONNX |
| Parametros totales | 17 M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4, q4, q4f16, q8f16, yd-q4mf16 (Youni Dynamic, 4,85 bits de media) |
| Idiomas soportados | no disponible (las metricas de la model card son sobre SQuAD en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder de la familia Ettin, construido sobre ModernBERT y especializado en reranking: recibe un par consulta-documento y produce una puntuacion de relevancia. Esta publicacion no entrena nada nuevo; su aportacion es la exportacion a ONNX en multiples precisiones, cada una con su propio grafo y sus pesos externos.

La model card detalla el esquema de cuantizacion de cada variante: `fp16` usa pesos y computo en float16; `fp8` aplica FP8 E4M3 en pesos y activaciones (W8A8); `int16` combina activaciones int16 con pesos int8 (A16W8); `int8` es cuantizacion estatica W8A8; `mxfp4` usa pesos MXFP4 en bloques de 32; `q4` y `q4f16` emplean pesos de 4 bits con computo float32 y float16 respectivamente; `q8f16` usa pesos de 8 bits con computo float16; y `yd-q4mf16` (Youni Dynamic) promedia 4,85 bits con computo float16. Las variantes que perdian calidad se eliminaron y no se listan. Los grafos float32 son la referencia de la que se derivan los demas y no se publican.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ni en esta ficha ni en la model card proporcionada.

## Capacidades

- Reranking de pares consulta-documento: asigna una puntuacion de relevancia para reordenar resultados de busqueda o recuperacion.
- Integracion en pipelines de recuperacion (RAG, busqueda semantica) como segunda etapa tras un retriever.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU, CPU, NPU, WebGPU, wasm y TensorRT segun la precision elegida.
- Precisiones optimizadas para hardware especifico: `int16` e `int8` para NPU, `mxfp4` para GPUs con soporte FP4 en TensorRT, `yd-q4mf16` para WebGPU, CPU y wasm.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de reranking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar candidatos con un retriever vectorial, el cross-encoder reordena los documentos por relevancia antes de pasarlos al generador; su tamano de 17 M permite ejecutarlo en cada consulta con latencia baja.
- Busqueda semantica en produccion: integrado como etapa de reordenacion en un motor de busqueda, con la variante `fp16` en GPU (49,6 items/s medidos) o `q8f16` si se prioriza velocidad (69,9 items/s).
- Despliegue en el navegador: la variante `yd-q4mf16` (12 MB) esta pensada para WebGPU, CPU y wasm, lo que permite reranking local en aplicaciones web sin backend.
- Reranking en dispositivos con NPU: las variantes `int16` e `int8` estan orientadas a NPU, utiles en portatiles y equipos de borde con aceleradores de inferencia.
- Servicios de bajo consumo en CPU: `q4` e `int8` corren en CPU, adecuados para entornos sin GPU donde el volumen de consultas es moderado.
- Despliegue en TensorRT: `fp8` y `mxfp4` estan pensadas para TensorRT, incluidas GPUs con soporte FP4, para maximizar throughput en servidores.
- Prototipado rapido con ONNX Runtime: al publicarse todas las precisiones en un mismo repositorio, se puede comparar calidad y velocidad cambiando solo el fichero cargado.

## Benchmarks y rendimiento

Metricas de la model card medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La calidad es nDCG@10 sobre reranking de SQuAD en ingles (mayor es mejor).

| Precision | Tamano | Ejecuta en | Calidad (nDCG@10) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 34 MB | GPU, WebGPU | 94,61 % | 49,6 items/s | 425 MB |
| fp8 | 17 MB | CUDA, TensorRT | 94,54 % | 41,8 items/s | 409 MB |
| int16 | 56 MB | NPU | 94,08 % | 1,6 items/s | 439 MB |
| int8 | 56 MB | NPU, TensorRT, CPU | 94,24 % | 28,1 items/s | 695 MB |
| mxfp4 | 28 MB | TensorRT (GPUs FP4), compiladores | 94,59 % | 30,2 items/s | 297 MB |
| q4 | 54 MB | CPU, CUDA | 95,21 % | 46,7 items/s | 2.229 MB |
| q4f16 | 28 MB | GPU, WebGPU | 94,45 % | 47,9 items/s | 419 MB |
| q8f16 | 30 MB | GPU, wasm | 94,61 % | 69,9 items/s | 1.189 MB |
| yd-q4mf16 | 12 MB | GPU, CPU, wasm (WebGPU cuando ningun MatMul esta a 8 bits) | 94,46 % | 48,0 items/s | 403 MB |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de la propia model card.

## Requisitos de hardware

- VRAM estimada: entre 297 MB (`mxfp4`) y 2.229 MB (`q4`) segun la precision, con la mayoria de variantes en torno a 400-700 MB.
- GPU recomendadas: RTX 4070 Ti es la referencia de medida; `fp8` y `mxfp4` requieren TensorRT, y `mxfp4` ademas GPUs con soporte FP4.
- Cabe en cualquier GPU de consumo: el consumo maximo medido es de 2,2 GB en `q4`, muy por debajo de los 8-12 GB habituales.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) en CUDA, CPU, NPU, WebGPU, wasm y TensorRT.
- Latencia y throughput: entre 1,6 items/s (`int16` en NPU) y 69,9 items/s (`q8f16`), con la mayoria de variantes GPU entre 41 y 50 items/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10 SQuAD-en) | Licencia | Formato |
|---|---|---|---|---|---|
| ettin-reranker-17m-v1-ONNX (esta ficha) | 17 M | no disponible | 94,08-95,21 % segun precision | Apache 2.0 | ONNX |
| cross-encoder/ettin-reranker-17m-v1 | 17 M | no disponible | no disponible | Apache 2.0 | safetensors (formato original) |
| Otras alternativas de reranking | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base del que se deriva, que es el mismo modelo en formato original. No hay datos de otros rerankers en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de reranking, no de generacion: no produce texto ni responde preguntas por si mismo.
- Las metricas de calidad publicadas corresponden solo a SQuAD en ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No se documenta la longitud de contexto del modelo base, lo que impide planificar el tamano maximo de par consulta-documento.
- Las variantes cuantizadas pueden degradar la calidad respecto a float32; la model card indica que las que perdian calidad se eliminaron, pero las diferencias entre precisiones son pequenas y medidas solo en una tarea.
- `int16` en NPU muestra un throughput muy bajo (1,6 items/s) en la medicion realizada; conviene validar en el hardware objetivo antes de adoptarlo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Algunas variantes dependen de hardware o runtime especificos (TensorRT, WebGPU, NPU, wasm), lo que limita la portabilidad si el entorno cambia.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera de dominio.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/ettin-reranker-17m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-17m-v1
