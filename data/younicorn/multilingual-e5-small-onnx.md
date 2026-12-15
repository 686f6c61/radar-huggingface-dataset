# Younicorn/multilingual-e5-small-ONNX

## Resumen

Younicorn/multilingual-e5-small-ONNX es una coleccion de grafos ONNX derivados de intfloat/multilingual-e5-small, un modelo de embeddings de texto de la familia E5 de Microsoft. El modelo base es un transformer BERT-like de 118 millones de parametros disenado para generar representaciones vectoriales de frases y parrafos en mas de 100 idiomas, con una ventana de contexto de 512 tokens. Esta variante publicada por Younicorn ofrece el mismo modelo en seis precisiones distintas (fp16, fp8, int16, mxfp4, q8 y yd-q4mf16) dentro de un unico repositorio, cada una en formato ONNX con pesos externos.

La relevancia de esta publicacion radica en la portabilidad: al estar en ONNX, los grafos se pueden cargar directamente desde ONNX Runtime en Python, C++, C#, WebGPU, WASM o transformers.js sin depender de PyTorch. El autor incluye mediciones de fidelidad (similitud coseno frente al grafo fp32 de referencia), velocidad y memoria en una RTX 4070 Ti y un Intel i7-8700K, lo que facilita elegir la precision adecuada para cada despliegue. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-like (modelo de embeddings de la familia E5) |
| Parametros totales | 118 millones (heredados de intfloat/multilingual-e5-small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (modelo base) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (bloques de 32), q8 (int8 dinamico), yd-q4mf16 (4,85 bits de media) |
| Idiomas soportados | no disponible en la model card; el modelo base intfloat/multilingual-e5-small es multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base intfloat/multilingual-e5-small es un transformer encoder de tipo BERT con 118 millones de parametros, entrenado por el equipo de E5 (Microsoft) para tareas de recuperacion y similitud semantica multilingue. La familia E5 se entrena con objetivos contrastivos sobre pares de texto y se utiliza habitualmente para generar embeddings de consultas y documentos en sistemas de recuperacion de informacion (RAG, busqueda semantica, clustering). Esta publicacion no aporta entrenamiento nuevo: es una conversion del modelo base a ONNX en varias precisiones.

La model card de Younicorn documenta el proceso de cuantizacion y las mediciones de fidelidad frente al grafo fp32 de referencia (que no se publica). Las precisiones disponibles son fp16 (float16 en pesos y computo), fp8 (FP8 E4M3 en pesos y activaciones), int16 (activaciones int16 con pesos int8), mxfp4 (pesos de 4 bits en formato float con bloques de 32), q8 (int8 dinamico) y yd-q4mf16 (Youni Dynamic, 4,85 bits de media con computo en float16). Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. No se detalla en la informacion disponible el dataset de entrenamiento del modelo base ni si hubo tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto para frases, parrafos y documentos (modelo de representacion, no generativo).
- Recuperacion de informacion y busqueda semantica: similitud coseno entre vectores de consulta y documento.
- Soporte multilingue heredado del modelo base (mas de 100 idiomas segun la documentacion de intfloat/multilingual-e5-small; no se detalla en esta model card).
- Ejecucion en multiples entornos ONNX Runtime: Python, C++, C#, WebGPU, WASM y transformers.js.
- Seleccion de precision segun el hardware: fp16/fp8 para GPU, int16 para NPU/CPU/WebNN, q8 para CPU/WASM, mxfp4 para TensorRT/CPU, yd-q4mf16 para GPU/CPU/WASM.
- No es un modelo de chat ni de generacion de texto: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Recuperacion aumentada (RAG) en produccion: el modelo genera embeddings de chunks de documentos y de consultas de usuario; con 512 tokens de contexto por fragmento y ejecucion en ONNX Runtime, se puede integrar en un pipeline de busqueda vectorial desplegado en CPU o GPU sin dependencia de PyTorch.
- Busqueda semantica multilingue en aplicaciones web: la variante fp16 o q8 se carga en el navegador via transformers.js o WASM, permitiendo busqueda local sobre un corpus pequeno sin enviar datos al servidor.
- Deduplicacion y agrupamiento de documentos: los embeddings permiten calcular similitud entre textos para detectar duplicados o agrupar noticias, tickets o registros por tematica.
- Clasificacion de texto por similitud: comparar la representacion de un texto con prototipos de cada clase para asignar etiquetas sin entrenar un clasificador especifico.
- Sistemas de recomendacion basados en contenido: representar items y perfiles de usuario como vectores y recuperar los mas similares en un indice vectorial.
- Despliegue en dispositivos con recursos limitados: la variante yd-q4mf16 (79 MB) o q8 (118 MB) cabe en entornos con poca memoria y se ejecuta en CPU o WASM, adecuada para aplicaciones de escritorio o edge.
- Filtrado y moderacion de contenido: comparar textos contra embeddings de referencia para detectar contenido cercano a categorias definidas.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad (similitud coseno frente al grafo fp32 de referencia) y de recuperacion (ndcg10) para dos tareas, ademas de velocidad y memoria medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (retrieval bitext-fr-en / squad-en) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 235 MB | ndcg10 97,17 % / 87,22 % | 3228,2 queries/s (GPU) | 441 MB |
| fp8 | 118 MB | ndcg10 96,66 % / 87,51 % | 3976,3 queries/s | 384 MB |
| int16 | 407 MB | ndcg10 97,30 % / 87,22 % | no disponible | no disponible |
| mxfp4 | 204 MB | ndcg10 97,21 % / 86,74 % | no disponible | no disponible |
| q8 | 118 MB | ndcg10 98,38 % / 85,38 % | 186,2 queries/s | 148 MB |
| yd-q4mf16 | 79 MB | ndcg10 97,32 % / 87,04 % | 2223,9 queries/s (GPU) | 285 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 148 MB (q8 en CPU) y 441 MB (fp16 en GPU) segun la tabla de la model card; el proceso completo en GPU con fp16 ocupa 441 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16/fp8/yd-q4mf16; el autor midio en una NVIDIA RTX 4070 Ti (12 GB). fp8 requiere TensorRT o CUDA con soporte FP8.
- Cabe en GPU consumer: si, con margen amplio; incluso la variante fp16 (441 MB de memoria) cabe en cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), transformers.js; para fp8 y mxfp4 se requiere TensorRT o CUDA; int16 orientado a NPU, CPU y WebNN.
- Latencia y throughput estimados: 3228,2 queries/s en GPU con fp16, 3976,3 queries/s con fp8, 2223,9 queries/s con yd-q4mf16 en GPU, y 186,2 queries/s en CPU con q8. Las celdas vacias de la tabla original no fueron medidas en sus condiciones propias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-small-ONNX | 118 M | 512 tokens | ONNX (6 precisiones) | MIT | Conversion ONNX del E5 small; sin PyTorch |
| intfloat/multilingual-e5-small | 118 M | 512 tokens | PyTorch/safetensors | MIT | Modelo base original |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | PyTorch/safetensors | MIT | Version base de la misma familia, mayor calidad |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 118 M | 128 tokens | PyTorch/safetensors | Apache 2.0 | Embeddings multilingues de contexto mas corto |

La comparativa se basa en las caracteristicas conocidas de los modelos de la familia E5 y de sentence-transformers; no se dispone de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo genera embeddings. No soporta tool calling ni agentes.
- Ventana de contexto limitada a 512 tokens: los documentos mas largos deben fragmentarse antes de generar embeddings.
- La model card no detalla los idiomas exactos soportados en esta conversion; se asume el multilingue del modelo base, pero no esta verificado en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los embeddings pueden producir similitudes enganosas en dominios muy especializados o con textos muy cortos.
- Las metricas de calidad de la model card son de fidelidad frente al grafo fp32 de referencia y de dos tareas de recuperacion concretas; no cubren todos los dominios de uso.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base intfloat/multilingual-e5-small.
- El repositorio tiene solo 34 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.
- La fecha de creacion indicada (2026-12-12) es posterior a la fecha actual; se reproduce tal cual aparece en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-small-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
