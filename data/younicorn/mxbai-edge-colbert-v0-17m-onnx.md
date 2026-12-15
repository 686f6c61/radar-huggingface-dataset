# Younicorn/mxbai-edge-colbert-v0-17m-ONNX

## Resumen

`Younicorn/mxbai-edge-colbert-v0-17m-ONNX` es una conversion a ONNX del modelo de recuperacion y reranking `mixedbread-ai/mxbai-edge-colbert-v0-17m`, un modelo ColBERT de tipo late interaction basado en la arquitectura ModernBERT y con 17 millones de parametros. Lo publica el usuario Younicorn y su proposito es ofrecer los grafos ONNX ya compilados en varias precisiones para que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda ejecutarlos directamente sin necesidad de exportar el modelo.

El valor anadido de este repositorio es que agrupa en un unico lugar todas las precisiones utiles: fp32, fp16, fp8, int16, int8, mxfp4 y q4, con pesos externos junto a cada grafo. El autor reporta que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Con un tamano por debajo de los 70 MB por variante, el modelo esta pensado para entornos de baja latencia y despliegue en borde, incluyendo CPU, GPU, WASM y NPU.

La relevancia actual radica en que los modelos ColBERT de recuperacion densa son una alternativa eficiente a los cross-encoders para reranking y busqueda semantica, y disponer de versiones ONNX cuantizadas permite integrarlos en pipelines de produccion con requisitos de memoria muy estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con late interaction tipo ColBERT |
| Parametros totales | 17 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q4 (4 bits con computo fp32) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `mixedbread-ai/mxbai-edge-colbert-v0-17m` emplea la arquitectura ModernBERT, un encoder transformer optimizado para eficiencia con atencion de contexto largo y mejoras respecto a BERT clasico. Sobre esa base se aplica un esquema ColBERT de late interaction, en el que las consultas y los documentos se codifican por separado en vectores por token y la puntuacion se calcula mediante MaxSim entre las representaciones de ambos.

Este repositorio no entrena un modelo nuevo: exporta el modelo base a grafos ONNX en distintas precisiones. El autor indica que la fidelidad de cada variante se mide como similitud coseno frente al grafo fp32 de referencia sobre entradas reales (1 = identico), y que las variantes que perdian calidad o no aportaban ganancia fueron descartadas. No se proporciona informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Codificacion de consultas y documentos para recuperacion densa con late interaction (ColBERT).
- Reranking de resultados de busqueda: puntuacion de relevancia consulta-documento mediante MaxSim.
- Busqueda semantica multi-vectorial, adecuada para motores de busqueda y sistemas RAG.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WASM, WebGPU, WebNN, TensorRT, CUDA y NPU.
- Cuantizacion configurable para ajustar memoria y velocidad segun el hardware disponible.
- No se han documentado capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo de representacion, no un modelo generativo.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntua pares consulta-documento con late interaction y puede colocarse como segunda etapa tras un retriever ligero, mejorando la precision de los pasajes entregados al LLM sin el coste de un cross-encoder grande.
- Busqueda semantica en produccion con memoria limitada: con variantes de 17 a 68 MB, cabe en contenedores pequenos y en servicios con presupuesto de RAM reducido, manteniendo una calidad de reranking (ndcg10) en torno al 92-94 % segun la precision.
- Despliegue en navegador: las variantes fp16, fp32, int16, int8 y q4 estan pensadas para WASM y, en algunos casos, WebGPU, lo que permite hacer busqueda semantica local en el cliente sin enviar datos al servidor.
- Inferencia en borde y dispositivos con NPU: las variantes int16 e int8 soportan NPU y WebNN, utiles en escenarios de privacidad donde los documentos no pueden salir del dispositivo.
- Servicios de busqueda con requisitos de latencia: en GPU, la variante fp8 alcanza 66,5 queries/s y fp16 41,5 queries/s en una RTX 4070 Ti, suficiente para atender cargas interactivas de reranking.
- Evaluacion y prototipado rapido: al incluir todas las precisiones en un mismo repositorio, se puede comparar calidad frente a rendimiento sin reexportar el modelo, lo que facilita elegir la variante adecuada para cada entorno.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a calidad de reranking (ndcg10 sobre squad-en, en %) y rendimiento medido en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29.

| Precision | Tamano | Calidad (ndcg10, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 34 MB | 94,04 | 41,5 queries/s (GPU) | 235 MB |
| fp32 | 68 MB | 94,04 | 34,2 queries/s (GPU) | 263 MB |
| fp8 | 17 MB | 93,84 | 66,5 queries/s | 181 MB |
| int16 | 56 MB | 93,05 | no disponible | no disponible |
| int8 | 56 MB | 92,69 | 1,1 queries/s | 67 MB |
| mxfp4 | 28 MB | 94,00 | no disponible | no disponible |
| q4 | 54 MB | 93,95 | 1,3 queries/s | 62 MB |

Notas del autor: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16; las celdas vacias no se midieron en las condiciones propias de esa precision. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 62 MB (q4) y 263 MB (fp32) de memoria de proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA es apta para fp32, fp16 e int8, y TensorRT o CUDA para fp8 y mxfp4.
- Cabe en GPU de consumo: si, con margen amplio; el modelo completo en fp32 ocupa 68 MB de pesos.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WASM, WebGPU, WebNN, TensorRT, CUDA y NPU.
- Latencia y throughput estimados: en RTX 4070 Ti, 41,5 queries/s en fp16, 34,2 queries/s en fp32 y 66,5 queries/s en fp8; en CPU, 1,1 queries/s en int8 y 1,3 queries/s en q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad reranking | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/mxbai-edge-colbert-v0-17m-ONNX | 17 M | no disponible | 92,69-94,04 % ndcg10 (squad-en) | apache-2.0 | ONNX multi-precision |
| mixedbread-ai/mxbai-edge-colbert-v0-17m | 17 M | no disponible | no disponible | apache-2.0 | safetensors (modelo base) |
| Cross-encoders tipo MiniLM (p. ej. ms-marco-MiniLM) | ~22 M | 512 tokens tipico | no disponible en esta ficha | MIT/Apache segun variante | PyTorch/ONNX |

La comparativa con cross-encoders clasicos se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento de esos modelos en la informacion proporcionada. El modelo base de mixedbread-ai es el mismo modelo sin convertir y sin cuantizar.

## Limitaciones y advertencias

- Es un modelo de representacion y reranking: no genera texto ni responde preguntas por si mismo.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles; los idiomas soportados no estan documentados.
- La calidad se ha medido unicamente en squad-en (ndcg10); el rendimiento en otros dominios o idiomas puede diferir.
- Las variantes cuantizadas pierden algo de fidelidad frente a fp32 (int8 baja a 92,69 frente a 94,04), por lo que conviene validar en el dominio de uso antes de desplegar.
- Las velocidades en CPU de int8 y q4 (1,1 y 1,3 queries/s) son bajas para cargas de produccion intensivas; estan pensadas para entornos de borde o lotes pequenos.
- El autor advierte que la memoria medida corresponde a carga ligera y que un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos del modelo original.
- No se han documentado limitaciones especificas de longitud de contexto ni de truncado de documentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-17m-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-17m
