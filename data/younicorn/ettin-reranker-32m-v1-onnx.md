# Younicorn/ettin-reranker-32m-v1-ONNX

## Resumen

Ettin-reranker-32m-v1-ONNX es la conversión a formato ONNX del modelo cross-encoder/ettin-reranker-32m-v1, un reranker de 32 millones de parámetros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn y su aportación principal no es un modelo nuevo, sino un paquete de grafos ONNX en múltiples precisiones (fp16, fp8, int16, int8, mxfp4, q4, q4f16, q8, q8f16 y una variante propietaria yd-q4sf16) que permite ejecutar el reranker en prácticamente cualquier runtime compatible con ONNX Runtime: Python, C++, C#, wasm o WebGPU.

El problema que resuelve es el de la portabilidad y el coste de despliegue de un reranker en producción. Al ofrecer variantes desde 20 MB hasta 91 MB, el modelo puede ejecutarse desde un navegador con WebGPU hasta una NPU o una CPU sin GPU, manteniendo una calidad de ranking muy alta (NDCG@10 entre 94,94 % y 96,22 % en el dataset squad-en según las mediciones del autor).

Es relevante ahora porque los pipelines RAG necesitan etapas de reranking ligeras y desplegables en el borde; un modelo de 32M con contexto ModernBERT y licencia Apache 2.0 encaja en ese hueco sin depender de infraestructura GPU dedicada. El repositorio ocupa 0,6 GB e incluye todos los grafos y sus pesos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder para reranking) |
| Parametros totales | 32 millones (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8), mxfp4, q4, q4f16, q8, q8f16, yd-q4sf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT de 32 millones de parámetros, diseñado específicamente para reranking de pares consulta-documento. La conversión a ONNX preserva la topología del transformer original y se publica en diez precisiones distintas, cada una con su propio grafo y pesos externos en el mismo repositorio, siguiendo el esquema `onnx/{componente}_{precision}.onnx`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo fases de RLHF o DPO en el modelo base. La model card del repositorio ONNX se centra exclusivamente en las precisiones, sus métricas de fidelidad respecto a float32 y sus requisitos de ejecución, sin detallar el proceso de entrenamiento original.

## Capacidades

- Reranking de pares consulta-documento: puntúa la relevancia de cada documento respecto a una consulta, uso típico como segunda etapa en pipelines RAG.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, wasm y WebGPU.
- Despliegue en GPU, CPU, NPU y TensorRT según la precisión elegida.
- Variantes optimizadas para navegador (q4f16, q8f16, yd-q4sf16 con WebGPU).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo de scoring, no generativo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntúa los documentos recuperados por un retriever vectorial y reordena los resultados antes de pasarlos al LLM generador. Su tamaño de 32M permite añadir esta etapa sin disparar la latencia.
- Búsqueda semántica en el navegador: con la variante q4f16 o yd-q4sf16 y WebGPU, el reranker puede ejecutarse del lado del cliente en una aplicación web, evitando enviar consultas a un servidor.
- Despliegue en CPU sin GPU: las variantes q4 y q8 (32-85 MB) permiten reranking en servidores sin acelerador, con NDCG@10 superior al 94,9 %.
- Sistemas embebidos y NPU: la variante int8 o int16 (91 MB) está pensada para NPUs y TensorRT, útil en dispositivos de borde.
- Filtrado de resultados en motores de búsqueda internos: reordenar los resultados de un buscador corporativo según relevancia semántica antes de presentarlos al usuario.
- Evaluación de calidad de recuperación: usar el modelo como juez de relevancia en experimentos offline para medir y comparar retrievers.
- Servicios de bajo coste en producción: el reducido consumo de VRAM (411-1.320 MB en las variantes medidas) permite múltiples instancias por GPU.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card, medidas sobre el dataset squad-en con la métrica NDCG@10 (mayor es mejor). La velocidad y VRAM se midieron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo CPU.

| Precision | Tamano | Calidad (NDCG@10 squad-en) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 64 MB | 95,96 % | 38,5 items/s | 1.320 MB |
| fp8 | 33 MB | 96,22 % | no disponible | no disponible |
| int16 | 91 MB | 95,80 % | no disponible | no disponible |
| int8 | 91 MB | 95,73 % | no disponible | no disponible |
| mxfp4 | 46 MB | 95,34 % | no disponible | no disponible |
| q4 | 85 MB | 94,94 % | no disponible | no disponible |
| q4f16 | 46 MB | 95,93 % | 35,1 items/s | 698 MB |
| q8 | 32 MB | 95,61 % | no disponible | no disponible |
| q8f16 | 52 MB | 95,78 % | 37,3 items/s | 447 MB |
| yd-q4sf16 | 20 MB | 95,78 % | 40,1 items/s | 411 MB |

No se han publicado resultados de benchmarks del modelo base frente a otros rerankers en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 411 MB (yd-q4sf16) y 1.320 MB (fp16) según las mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA; la RTX 4070 Ti es la referencia medida. Las variantes fp8 y mxfp4 requieren hardware con soporte FP8 o FP4 (TensorRT, GPUs Blackwell o similares).
- Cabe holgadamente en GPUs de consumo: una RTX 3060 de 12 GB o superior puede ejecutar todas las variantes.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, wasm, WebGPU, TensorRT y ejecución en NPU para int8/int16.
- Throughput medido: 35,1-40,1 items/s en las variantes con cifras publicadas (q4f16, q8f16, yd-q4sf16, fp16). No hay datos de latencia por item.
- Las variantes marcadas como CPU-only (q4, q8) no tienen cifras de velocidad ni VRAM publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base cross-encoder/ettin-reranker-32m-v1 es la alternativa directa en formato PyTorch/safetensors, mientras que esta versión ONNX añade portabilidad multiplataforma y múltiples precisiones.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ettin-reranker-32m-v1-ONNX | 32M | no disponible | Apache 2.0 | ONNX (multiples precisiones) |
| cross-encoder/ettin-reranker-32m-v1 | 32M | no disponible | Apache 2.0 | safetensors (PyTorch) |
| Otros rerankers | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se ha publicado la métrica NDCG@10 sobre squad-en; no hay evaluación en otros idiomas ni dominios, por lo que el rendimiento multilingüe es desconocido.
- Las cifras de velocidad y VRAM solo cubren cuatro precisiones (fp16, q4f16, q8f16, yd-q4sf16); el resto carece de mediciones publicadas.
- El modelo es un reranker de scoring, no un generador: no puede usarse para tareas de generación, tool calling ni razonamiento multi-step.
- La variante yd-q4sf16 es una cuantización propietaria del autor ("Youni Dynamic"), sin documentación pública sobre su método exacto más allá de "4,5 bits de media".
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar puntuaciones altas a documentos irrelevantes si el dominio difiere del de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales del modelo base más allá de heredar su licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria del funcionamiento de los grafos.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/ettin-reranker-32m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-32m-v1
