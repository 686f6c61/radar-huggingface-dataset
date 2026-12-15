# Younicorn/Qwen3-Embedding-0.6B-ONNX

## Resumen

Younicorn/Qwen3-Embedding-0.6B-ONNX es una conversión a formato ONNX del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba. El repositorio empaqueta en un único lugar varias precisiones del grafo ONNX (fp16, int16, q4, q4f16 y q8f16), junto con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, etc.) pueda cargarlas directamente.

El modelo base es un transformer de 0,6 mil millones de parámetros especializado en generación de embeddings de texto, pensado para tareas de recuperación (retrieval), búsqueda semántica y ranking. La conversión a ONNX y la cuantización permiten desplegar el modelo en entornos donde PyTorch no está disponible o donde se necesita reducir el consumo de memoria y latencia, incluyendo GPU de consumo, CPU, WebGPU, WASM y NPU.

La relevancia de esta ficha radica en que ofrece alternativas cuantizadas con calidad medida frente al grafo float32 de referencia (similitud coseno y métricas ndcg10 en dos conjuntos de retrieval), lo que facilita la elección de precisión según el hardware y el requisito de fidelidad. La licencia Apache 2.0 del modelo base se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings, base Qwen3-Embedding-0.6B) |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tamaños y precisión publicados por el autor:

| Precision | Tamano | Ejecuta en | Calidad (retrieval bitext-fr-en / squad-en, ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.193 MB | GPU, CPU, WebGPU, WASM | 99,71 % / 85,87 % | 756,4 queries/s (GPU) | 1.361 MB |
| int16 | 1.066 MB | NPU, CPU, WebNN, WASM | 99,69 % / 85,61 % | no disponible | no disponible |
| q4 | 857 MB | CPU, WASM | 99,46 % / 83,66 % | 6,0 queries/s | 884 MB |
| q4f16 | 560 MB | GPU, CPU, WebGPU, WASM | 99,75 % / 84,49 % | 679,8 queries/s (GPU) | 761 MB |
| q8f16 | 780 MB | GPU, CPU, WASM | 99,71 % / 85,61 % | 691,3 queries/s (GPU) | 1.055 MB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-Embedding-0.6B es un transformer de 0,6B de parámetros orientado a la producción de representaciones vectoriales de texto. Esta ficha corresponde a una conversión y cuantización del grafo, no a un entrenamiento nuevo: el autor exporta el modelo a ONNX en varias precisiones y elimina las variantes que perdían calidad o no aportaban ventaja.

Las precisiones disponibles se diferencian en el tipo de pesos y el tipo de cómputo: `fp16` usa pesos y cómputo en float16; `int16` emplea activaciones int16 con pesos int8 (A16W8); `q4` usa pesos de 4 bits con cómputo float32; `q4f16` usa pesos de 4 bits con cómputo float16; y `q8f16` usa pesos de 8 bits con cómputo float16. Los grafos float32 de referencia no se publican. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de embeddings de texto para recuperación y búsqueda semántica.
- Ranking de documentos y cálculo de similitud entre consultas y pasajes.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y NPU.
- Selección de precisión según hardware y requisito de fidelidad (fp16, int16, q4, q4f16, q8f16).
- Evaluación de calidad publicada en dos tareas de retrieval: bitext-fr-en y squad-en (métrica ndcg10).
- Soporte multilingüe: no disponible en la información proporcionada (el conjunto bitext-fr-en sugiere evaluación en francés-inglés, pero no se detalla la cobertura de idiomas).
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles; se trata de un modelo de embeddings, no de generación conversacional.

## Casos de uso

- Búsqueda semántica en aplicaciones web: el modelo genera embeddings de consultas y documentos para un índice vectorial; la variante `q4f16` (560 MB) permite ejecutarlo en el navegador con WebGPU o WASM sin servidor dedicado.
- Recuperación aumentada (RAG) en pipelines de Python: se carga el grafo `fp16` con ONNX Runtime para indexar fragmentos de documentación y recuperar los pasajes más relevantes en cada consulta, con una calidad ndcg10 de 85,87 % en squad-en.
- Ranking de resultados en motores de búsqueda internos: se usa `q8f16` o `fp16` para recalcular la relevancia de los candidatos devueltos por un buscador léxico, aprovechando el throughput de ~690-756 queries/s en GPU.
- Clasificación y deduplicación de contenido: se calculan embeddings de documentos y se agrupan por similitud coseno para detectar duplicados o categorizar tickets de soporte.
- Despliegue en dispositivos sin PyTorch: la variante `int16` está pensada para NPU, CPU, WebNN y WASM, lo que permite integrar el modelo en aplicaciones de escritorio o entornos embebidos donde no hay runtime de PyTorch.
- Evaluación de calidad en entornos con recursos limitados: la variante `q4` (857 MB, 6 queries/s en CPU) sirve para prototipos o pruebas en máquinas sin GPU, aceptando una pérdida moderada de ndcg10 (83,66 % en squad-en).
- Servicio de embeddings en C++ o C#: al ser grafos ONNX con pesos externos, se integran directamente en aplicaciones nativas sin dependencias de Python.

## Benchmarks y rendimiento

El autor publica métricas de calidad (ndcg10) y velocidad para cada precisión, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Retrieval bitext-fr-en (ndcg10) | Retrieval squad-en (ndcg10) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| fp16 | 99,71 % | 85,87 % | 756,4 queries/s | 1.361 MB |
| int16 | 99,69 % | 85,61 % | no disponible | no disponible |
| q4 | 99,46 % | 83,66 % | 6,0 queries/s (CPU) | 884 MB |
| q4f16 | 99,75 % | 84,49 % | 679,8 queries/s | 761 MB |
| q8f16 | 99,71 % | 85,61 % | 691,3 queries/s | 1.055 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 761 MB (`q4f16`) y 1.361 MB (`fp16`) según la memoria de proceso medida por el autor en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; cualquier GPU con soporte CUDA y al menos ~2 GB de VRAM libre debería poder ejecutar las variantes fp16, q4f16 y q8f16.
- Cabe en GPU de consumo: sí, todas las precisiones caben en GPUs de gama media y baja; `q4f16` (560 MB) es la opción más ligera para GPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: ~756 queries/s en GPU con `fp16`, ~680 queries/s con `q4f16`, ~691 queries/s con `q8f16`; en CPU, `q4` rinde ~6 queries/s en un Intel i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/Qwen3-Embedding-0.6B-ONNX | 0,6B | no disponible | ndcg10 99,71 % / 85,87 % (fp16, bitext-fr-en / squad-en) | Apache 2.0 | ONNX (5 precisiones) |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (formato original) |
| Otras alternativas de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base Qwen/Qwen3-Embedding-0.6B, del que esta ficha es una conversión cuantizada a ONNX. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto ni responde preguntas directamente; debe usarse para representar y comparar textos.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente la fidelidad frente al original en formato float32.
- La variante `q4` pierde calidad de forma apreciable en squad-en (83,66 % frente a 85,87 % en fp16) y su rendimiento en CPU es bajo (~6 queries/s).
- La memoria medida corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- No se detalla la cobertura de idiomas ni la longitud de contexto del modelo base en la información disponible.
- Riesgo de sesgos y alucinación: no evaluado en la información proporcionada; al ser un modelo de embeddings, el riesgo se traslada a sesgos en la recuperación y el ranking.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-Embedding-0.6B.
- Repositorio con pocas descargas (32) y sin likes: no hay evidencia comunitaria de validación independiente de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-Embedding-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
