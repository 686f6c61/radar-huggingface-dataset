# Younicorn/mxbai-edge-colbert-v0-32m-ONNX

## Resumen

Younicorn/mxbai-edge-colbert-v0-32m-ONNX es una distribucion en formato ONNX del modelo mixedbread-ai/mxbai-edge-colbert-v0-32m, un modelo de reranking y recuperacion basado en arquitectura ModernBERT con 32 millones de parametros. El modelo original lo desarrolla Mixedbread AI, y esta version lo empaqueta el usuario Younicorn en una unica libreria ONNX que contiene multiples precisiones (fp16, fp8, int16, mxfp4, q4, q4f16, q8, q8f16 y una cuantizacion propia denominada yd-q4sf16) para distintos backends de ejecucion.

El objetivo del repositorio es facilitar el despliegue del modelo en entornos heterogeneos: desde CPU y WebAssembly hasta GPU con WebGPU, CUDA, TensorRT o NPU. Al ofrecer todos los grafos en un solo repositorio, cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin necesidad de conversion adicional.

La relevancia actual radica en la demanda de modelos de reranking ligeros y ejecutables en el borde (edge), donde el coste de inferencia y el consumo de memoria son criticos. Con un tamano de pesos que va de 30 MB a 91 MB segun la precision, el modelo es adecuado para pipelines de busqueda y reranking de baja latencia en hardware modesto, incluidos navegadores y dispositivos con aceleradores dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 32 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4, q4f16, q8, q8f16, yd-q4sf16 (4,5 bits promedio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos en ficheros *.onnx_data) |

## Arquitectura y entrenamiento

El modelo base mixedbread-ai/mxbai-edge-colbert-v0-32m emplea la arquitectura ModernBERT, una evolucion del transformer encoder que incorpora mejoras como attention con RoPE, activaciones GeGLU y eficiencias orientadas a contextos largos. Al tratarse de un modelo ColBERT, produce embeddings por token y realiza un late interaction scoring entre consulta y documento, lo que permite un reranking mas fino que un simple producto escalar de embeddings globales. El modelo esta disenado para tareas de recuperacion y reranking en ingles, segun los datasets de evaluacion citados (squad-en).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio de Younicorn no reentrena el modelo: unicamente exporta y cuantiza los grafos a distintas precisiones, manteniendo la fidelidad respecto al grafo float32 de referencia. La innovacion tecnica destacable de esta distribucion es la cuantizacion propia yd-q4sf16 (Youni Dynamic), que promedia 4,5 bits con computo en float16 y alcanza un ndcg10 del 95,59 %, practicamente identico al fp16 (95,66 %) con un tamano de solo 30 MB.

## Capacidades

- Reranking de pares consulta-documento mediante late interaction (ColBERT).
- Generacion de embeddings por token para recuperacion densa.
- Evaluacion de relevancia en ingles (dataset squad-en en las mediciones).
- Ejecucion en multiples backends: CPU, GPU (CUDA, TensorRT, WebGPU) y NPU.
- Compatibilidad con ONNX Runtime en Python, C++, C# y transformers.js.
- Soporte de WebAssembly para despliegue en navegador.
- No se mencionan capacidades de generacion de texto, tool calling, agentes ni vision; es un modelo exclusivamente de representacion y scoring.

## Casos de uso

- Reranking en motores de busqueda: el modelo puntua pares consulta-documento con late interaction, mejorando la precision de los resultados de un retriever inicial en pipelines RAG. Su tamano reducido permite reordenar decenas de candidatos con latencia baja.
- Busqueda semantica en navegador: gracias a la variante wasm y a los grafos de 30-53 MB, puede ejecutarse del lado del cliente con transformers.js para busquedas privadas sin enviar datos al servidor.
- RAG en produccion con recursos limitados: las variantes q8 y q4 para CPU permiten desplegar reranking en servidores sin GPU, manteniendo un ndcg10 superior al 94 %.
- Sistemas embebidos y edge computing: la variante int16 para NPU y las de bajo consumo habilitan reranking en dispositivos con aceleradores dedicados.
- Filtrado de candidatos en pipelines de recuperacion a gran escala: al ser un modelo de 32M de parametros, se pueden procesar muchos pares por segundo (28 items/s medidos en fp16 sobre RTX 4070 Ti) sin saturar la GPU.
- Prototipado rapido de sistemas de busqueda: la disponibilidad de todas las precisiones en un solo repositorio simplifica la experimentacion y el cambio de backend sin reconvertir el modelo.

## Benchmarks y rendimiento

Las mediciones proporcionadas corresponden a la tarea de reranking sobre el dataset squad-en, con la metrica ndcg10 (mayor es mejor). Se midieron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU.

| Precision | Tamano | Calidad (ndcg10 squad-en) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 66 MB | 95,66 % | 28,1 items/s | 1.225 MB |
| fp8 | 33 MB | 95,33 % | no medido | no medido |
| int16 | 91 MB | 95,47 % | no medido | no medido |
| mxfp4 | 46 MB | 95,15 % | no medido | no medido |
| q4 | 85 MB | 94,44 % | no medido (CPU) | no medido |
| q4f16 | 47 MB | 95,31 % | 27,1 items/s | 1.205 MB |
| q8 | 33 MB | 94,32 % | no medido (CPU) | no medido |
| q8f16 | 53 MB | 95,66 % | 27,3 items/s | 1.211 MB |
| yd-q4sf16 | 30 MB | 95,59 % | 27,0 items/s | 1.189 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1.189 MB y 1.225 MB en las variantes medidas sobre GPU (fp16, q4f16, q8f16, yd-q4sf16). Las variantes fp8, int16 y mxfp4 requieren hardware especifico (FP8, NPU, FP4) y no se midieron.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia); cualquier GPU con soporte CUDA o WebGPU puede ejecutar las variantes correspondientes. Para fp8 se requiere hardware con soporte FP8 (por ejemplo, GPUs Hopper o Ada Lovelace con TensorRT); para mxfp4, GPUs con soporte FP4.
- Cabe en GPU consumer: si, con un consumo de VRAM de aproximadamente 1,2 GB en las variantes medidas, cabe en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WebAssembly, TensorRT y ejecucion en NPU para int16.
- Latencia y throughput: aproximadamente 27-28 items/s en las variantes GPU medidas (fp16, q4f16, q8f16, yd-q4sf16) sobre RTX 4070 Ti. No se proporcionan cifras para CPU ni para las variantes sin medicion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos que permitan una comparativa rigurosa. Como referencia estructural, el modelo base mixedbread-ai/mxbai-edge-colbert-v0-32m es la alternativa directa (mismos pesos en formato original, sin las cuantizaciones ONNX). Otras alternativas de la categoria de reranking ligero (por ejemplo, modelos ColBERT o cross-encoders de tamano similar) no se han evaluado en la informacion disponible, por lo que no se ofrece tabla comparativa con cifras.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Younicorn/mxbai-edge-colbert-v0-32m-ONNX | 32M | no disponible | Apache 2.0 | ONNX (multiples precisiones) |
| mixedbread-ai/mxbai-edge-colbert-v0-32m | 32M | no disponible | Apache 2.0 | safetensors (formato original) |
| Alternativas de reranking ligero | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta orientado a tareas de reranking y recuperacion; no es un modelo generativo y no debe usarse para generar texto.
- Las evaluaciones de calidad se limitan al dataset squad-en; el rendimiento en otros dominios o idiomas no esta documentado en la informacion disponible.
- No se especifican los idiomas soportados; los datos de evaluacion son en ingles, por lo que el soporte multilingue no esta garantizado.
- Riesgo de sesgos: no se documenta ninguna evaluacion de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de scoring, pero el late interaction puede producir puntuaciones erroneas en documentos ambiguos o fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original.
- Las variantes fp8, int16 y mxfp4 requieren hardware especifico y no tienen mediciones de velocidad ni VRAM publicadas, lo que limita su evaluacion previa al despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del empaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-32m-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-32m
