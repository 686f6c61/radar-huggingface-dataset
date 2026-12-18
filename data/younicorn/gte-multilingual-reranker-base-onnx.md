# Younicorn/gte-multilingual-reranker-base-ONNX

## Resumen

gte-multilingual-reranker-base-ONNX es la conversión a formato ONNX del modelo Alibaba-NLP/gte-multilingual-reranker-base, un reranker multilingüe de tipo cross-encoder desarrollado originalmente por Alibaba NLP. El modelo resuelve la tarea de reordenar (reranking) una lista de documentos candidatos en función de su relevancia respecto a una consulta, una pieza clave en pipelines de recuperación aumentada por generación (RAG) y búsqueda semántica. La versión publicada por Younicorn empaqueta múltiples precisiones cuantizadas (fp16, int16, int8, q8, q4f16, q4 y yd-q4sf16) en un único repositorio, lo que permite ejecutar el modelo en GPU, CPU, WebGPU y WASM sin necesidad de convertir los pesos.

La relevancia de esta ficha radica en que ofrece una alternativa lista para producción y multiplataforma del reranker original, con tamaños que van desde 209 MB (yd-q4sf16) hasta 917 MB (int16/int8), facilitando su despliegue tanto en servidores con GPU como en entornos de navegador o dispositivos con recursos limitados. El modelo soporta más de 70 idiomas y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (base model: Alibaba-NLP/gte-multilingual-reranker-base) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), q4f16 (4-bit pesos + fp16 compute), q4 (4-bit pesos + fp32 compute), yd-q4sf16 (Youni Dynamic, 4.5 bits promedio + fp16 compute) |
| Idiomas soportados | 70+ idiomas (af, ar, az, be, bg, bn, ca, ceb, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, no, pa, pl, pt, qu, ro, ru, si, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, Alibaba-NLP/gte-multilingual-reranker-base, es un cross-encoder basado en arquitectura transformer que evalúa pares (consulta, documento) y produce una puntuación de relevancia. A diferencia de un bi-encoder, el cross-encoder procesa conjuntamente consulta y documento, lo que generalmente ofrece mayor precisión en la tarea de reranking a costa de un mayor coste computacional por par evaluado.

La versión ONNX publicada por Younicorn no añade entrenamiento nuevo: se trata de una conversión de los pesos del modelo original a grafos ONNX en distintas precisiones. El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, y que los grafos float32 de referencia no se publican. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Reranking de documentos: puntúa pares (consulta, documento) para reordenar resultados de búsqueda o recuperación.
- Clasificación de texto: el pipeline declarado es text-ranking, con tags de text-classification.
- Multilingüe: soporte declarado para más de 70 idiomas, incluyendo español, inglés, chino, árabe, hindi, ruso y la mayoría de lenguas europeas.
- Ejecución multiplataforma: los grafos ONNX son cargables desde Python, C++, C#, transformers.js y onnxruntime-web (WebGPU y WASM).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Cuantización dinámica y estática: permite elegir el equilibrio entre fidelidad (cosine similarity respecto a float32) y tamaño/velocidad.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión: es un modelo discriminativo de ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una primera fase de recuperación vectorial (bi-encoder), el reranker reordena los candidatos para mejorar la precisión de los fragmentos enviados al LLM generador. Su naturaleza cross-encoder lo hace adecuado para esta segunda etapa.
- Búsqueda semántica multilingüe: en un buscador corporativo con documentos en varios idiomas, el modelo puntúa la relevancia de cada resultado respecto a la consulta del usuario en su idioma, gracias al soporte de más de 70 lenguas.
- Despliegue en navegador con WebGPU/WASM: la variante yd-q4sf16 (209 MB) o q4f16 (466 MB) permite ejecutar el reranker en el cliente usando onnxruntime-web 1.30 o superior, útil para aplicaciones web que necesitan búsqueda local sin enviar datos al servidor.
- Servicio de reranking en CPU: las variantes q8 (340 MB) y q4 (865 MB) están pensadas para CPU y WASM, con velocidades medidas de 3,8 y 2,8 runs/s respectivamente en un Intel i7-8700K, adecuadas para cargas moderadas sin GPU.
- Filtrado de resultados en motores de búsqueda internos: integrado como etapa de reordenación tras un índice invertido o vectorial, mejora la relevancia de los top-k devueltos al usuario.
- Evaluación de calidad de respuestas en sistemas de QA: el modelo puede puntuar la relevancia de pasajes candidatos antes de que un LLM componga la respuesta final, reduciendo alucinaciones por contexto irrelevante.
- Clasificación de pares texto-texto: aunque su pipeline es text-ranking, el modelo puede emplearse para tareas de similitud o relevancia entre dos textos en entornos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí proporciona métricas de fidelidad y rendimiento de las conversiones ONNX, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad (cosine vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 629 MB | GPU, CPU, WebGPU, WASM | 1.000 | 180,6 runs/s (GPU) | 927 MB |
| int16 | 917 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 917 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.953 | 3,2 runs/s (CPU) | 1.004 MB |
| q8 | 340 MB | CPU, WASM | 0.996 | 3,8 runs/s | 422 MB |
| yd-q4sf16 | 209 MB | GPU, CPU, WebGPU, WASM | 0.999 | 153,6 runs/s (GPU) | 527 MB |
| q4f16 | 466 MB | GPU, CPU, WebGPU, WASM | 0.995 | 151,6 runs/s (GPU) | 767 MB |
| q4 | 865 MB | CPU, WASM | 0.969 | 2,8 runs/s | 921 MB |

Nota: un "run" corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: entre 527 MB (yd-q4sf16 en GPU) y 927 MB (fp16 en GPU) según la precisión elegida, en carga ligera.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre debería poder ejecutar las variantes GPU (fp16, q4f16, yd-q4sf16).
- Cabe en GPU de consumo: sí, las variantes GPU ocupan menos de 1 GB de memoria en carga ligera, por lo que caben en GPUs de gama media y baja con CUDA.
- CPU: las variantes q8, q4, int8, int16 y fp16 pueden ejecutarse en CPU; el autor midió con un Intel i7-8700K.
- Navegador: WebGPU y WASM requieren onnxruntime-web 1.30 o superior; la variante yd-q4sf16 y fp16 son las recomendadas para WebGPU según la model card.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web (WebGPU/WASM), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: en GPU, 151,6-180,6 runs/s según precisión (RTX 4070 Ti); en CPU, 2,8-3,8 runs/s (i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| gte-multilingual-reranker-base-ONNX (este) | no disponible | no disponible | 70+ | Apache 2.0 | ONNX (multi-precision) | Conversión cuantizada del original, multiplataforma |
| Alibaba-NLP/gte-multilingual-reranker-base | no disponible | no disponible | 70+ | Apache 2.0 | PyTorch (safetensors) | Modelo original; requiere conversión para ONNX |
| Otros rerankers multilingües (p. ej. bge-reranker-v2-m3) | no disponible en esta ficha | no disponible | multilingüe | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un modelo discriminativo de ranking, no un generador: no produce texto ni responde preguntas directamente.
- La fidelidad de la cuantización int8 es 0.953 respecto a float32, la más baja de la tabla; para tareas sensibles a la precisión conviene usar fp16, int16, q8 o yd-q4sf16 (fidelidad ≥ 0.996).
- La variante q4 (865 MB) tiene fidelidad 0.969 y velocidad baja en CPU (2,8 runs/s); su tamaño es mayor que q8 (340 MB) pese a ser 4-bit, por lo que puede no ser la opción más eficiente.
- Los grafos float32 de referencia no se publican, lo que limita la verificación independiente de la fidelidad declarada.
- En navegador, el import plano de onnxruntime-web mantiene el proveedor WebGPU antiguo: con él, las capas de 8 bits (yd-q4sf16) no cargan y algunos grafos fp16 dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30+).
- La longitud de contexto no está documentada en la información disponible; conviene consultar la model card del modelo base antes de usarlo con documentos largos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero debe conservarse el aviso de licencia.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones de relevancia poco fiables en dominios muy especializados o idiomas de bajos recursos dentro de la lista de 70+.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Younicorn/gte-multilingual-reranker-base-ONNX
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
