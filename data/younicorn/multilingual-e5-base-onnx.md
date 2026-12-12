# Younicorn/multilingual-e5-base-ONNX

## Resumen

Younicorn/multilingual-e5-base-ONNX es una distribucion de grafos ONNX del modelo de embeddings intfloat/multilingual-e5-base, publicado por el usuario Younicorn. El modelo original es un encoder XLM-RoBERTa de 278 millones de parametros especializado en recuperacion de informacion multilingue (retrieval), desarrollado por el equipo intfloat de Microsoft. Esta version no reentrena ni modifica los pesos semanticos: su aportacion es empaquetar el modelo en multiples precisiones ONNX (fp16, fp8, int16, q4f16 y una cuantizacion propia denominada yd-q4sf16) dentro de un unico repositorio, con pesos externos adjuntos en ficheros `*.onnx_data`.

La relevancia practica esta en el despliegue: al ofrecer grafos ONNX listos para ONNX Runtime, el modelo puede ejecutarse desde Python, C++, C#, transformers.js o entornos WebGPU/wasm sin depender de PyTorch. La variante yd-q4sf16 ocupa 174 MB y mantiene una fidelidad alta respecto a float32, lo que la hace atractiva para busqueda semantica en el navegador o en dispositivos con poca memoria. El repositorio ocupa 2,3 GB en total.

Se trata, por tanto, de un artefacto de infraestructura mas que de un modelo nuevo: util para equipos que ya usan e5-base y quieren llevarlo a produccion con cuantizacion controlada y metricas de calidad publicadas por variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (heredada de intfloat/multilingual-e5-base) |
| Parametros totales | 278 M (modelo base); no se detalla recuento por grafo ONNX |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (W8A8 E4M3), int16 (A16W8), q4f16 (4 bits, computo fp16), yd-q4sf16 (4,5 bits medios, computo fp16) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base e5 es multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de intfloat/multilingual-e5-base: un encoder XLM-RoBERTa de 12 capas y 278 millones de parametros, entrenado por el equipo intfloat para generar embeddings de frases y pasajes orientados a recuperacion. El entrenamiento original combina pares texto-texto multilingues y datos de recuperacion; esta publicacion no aporta informacion adicional sobre el dataset, el numero de tokens ni el proceso de alineacion (RLHF/DPO no aplica a un modelo de embeddings).

La innovacion de esta ficha es exclusivamente de despliegue. Cada grafo se exporta a ONNX y se cuantiza en una precision concreta, manteniendo los pesos externos junto al grafo. La variante yd-q4sf16 ("Youni Dynamic") aplica 4,5 bits de media con computo en float16, y segun la model card puede ejecutarse en GPU, CPU y wasm, con WebGPU cuando ninguna operacion MatMul queda a 8 bits. Las variantes que perdian calidad fueron descartadas y no se listan. Los grafos float32 de referencia no se publican.

## Capacidades

- Generacion de embeddings de frases y pasajes para busqueda semantica y recuperacion densa (retrieval).
- Calculo de similitud semantica entre textos, util para deduplicacion, clustering y ranking.
- Soporte multilingue heredado del modelo base e5 (el detalle de idiomas no se especifica en la informacion disponible).
- Ejecucion via ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y wasm.
- Variantes optimizadas para GPU (fp16, q4f16), CUDA/TensorRT (fp8) y NPU (int16).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en aplicaciones web: el grafo yd-q4sf16 (174 MB) puede cargarse en el navegador con transformers.js/WebGPU para calcular embeddings de consultas y documentos sin enviar texto a un servidor.
- Recuperacion aumentada (RAG) en produccion: usar la variante fp16 o q4f16 en ONNX Runtime para indexar y consultar un corpus documental con latencia baja y VRAM contenida (816-1.366 MB medidos).
- Deduplicacion y clustering de textos: calcular embeddings por lotes con fp16 (4.570 items/s medidos) y agrupar por similitud coseno en pipelines de limpieza de datos.
- Sistemas de recomendacion basados en contenido: representar articulos o productos como vectores y recuperar los mas similares por embedding.
- Despliegue en edge o NPU: la variante int16 (A16W8) esta pensada para aceleradores NPU, util en dispositivos con restricciones de energia.
- Servicio de similitud multilingue: comparar consultas y pasajes en distintos idiomas dentro de una misma aplicacion, aprovechando la naturaleza multilingue del modelo base.
- Inferencia en C++ o C#: integrar el grafo ONNX directamente en aplicaciones de escritorio o servicios nativos sin dependencia de Python ni PyTorch.

## Benchmarks y rendimiento

La model card publica metricas de retrieval por precision, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA (salvo precisiones solo CPU). La calidad se expresa como ndcg10 (mayor es mejor).

| Precision | Tamano | Calidad (bitext-fr-en, ndcg10) | Calidad (squad-en, ndcg10) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 555 MB | 99,29 % | 89,29 % | 4.570,8 items/s | 1.366 MB |
| fp8 | 280 MB | 99,41 % | 88,46 % | no medido | no medido |
| int16 | 856 MB | 99,15 % | 89,33 % | no medido | no medido |
| q4f16 | 433 MB | 99,17 % | 88,15 % | 4.411,2 items/s | 1.112 MB |
| yd-q4sf16 | 174 MB | 99,01 % | 89,95 % | 4.435,7 items/s | 816 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 816 MB (yd-q4sf16), 1.112 MB (q4f16) y 1.366 MB (fp16) segun mediciones en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 4070 Ti o superior para las cifras publicadas. fp8 requiere hardware con soporte FP8 (TensorRT); int16 esta orientado a NPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 2-4 GB libres; yd-q4sf16 tambien en CPU y wasm.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU y wasm; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un encoder de embeddings).
- Latencia y throughput: 4.570,8 items/s en fp16, 4.411,2 items/s en q4f16 y 4.435,7 items/s en yd-q4sf16, medidos en RTX 4070 Ti. No hay cifras de latencia individual ni de CPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-base-ONNX | 278 M | no disponible | MIT | ONNX (multiples precisiones) | Esta ficha; cuantizacion propia yd-q4sf16 |
| intfloat/multilingual-e5-base | 278 M | no disponible | MIT | safetensors/PyTorch | Modelo base original; sin grafos ONNX publicados |
| intfloat/multilingual-e5-large | 560 M | no disponible | MIT | safetensors/PyTorch | Version mayor del mismo familia; mas calidad, mas coste |
| BAAI/bge-m3 | no disponible | no disponible | MIT | safetensors | Alternativa multilingue de retrieval; datos no verificados aqui |

No se dispone de comparativas de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un encoder de embeddings: no genera texto, no razona y no soporta tool calling ni agentes.
- La calidad de las variantes cuantizadas se midio solo en dos tareas de retrieval (bitext-fr-en y squad-en); el comportamiento en otros dominios o idiomas no esta validado.
- No se especifican los idiomas cubiertos ni la longitud de contexto en la informacion disponible; conviene consultar la model card del modelo base.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin el original.
- El repositorio tiene 0 descargas y 0 likes; es una publicacion reciente sin validacion comunitaria.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero el autor no ofrece garantias sobre las variantes cuantizadas.
- Al ser un artefacto de terceros, la trazabilidad del proceso de exportacion y cuantizacion no esta documentada mas alla de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-base-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
