# Younicorn/ettin-reranker-150m-v1-ONNX

## Resumen

`Younicorn/ettin-reranker-150m-v1-ONNX` es una conversion a ONNX del cross-encoder `cross-encoder/ettin-reranker-150m-v1`, un modelo de reranking de 150 millones de parametros basado en la arquitectura ModernBERT. El modelo original puntua pares consulta-documento para reordenar resultados de recuperacion, una pieza clave en pipelines RAG y motores de busqueda. Esta version empaqueta el grafo en multiples precisiones (fp16, fp8, int16, q8, q4, q4f16, mxfp4 y una cuantizacion dinamica propia llamada `yd-q4sf16`) dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime puede cargarlas directamente en Python, C++, C#, navegador (WebGPU/WASM) o NPU.

La relevancia practica de esta ficha radica en que permite ejecutar un reranker de calidad casi identica a fp32 en entornos muy restringidos: desde 94 MB (`yd-q4sf16`) hasta 300 MB (`fp16`), con velocidades de entre 15 y 26 consultas por segundo en una RTX 4070 Ti. El autor publica metricas de fidelidad (similitud coseno frente al grafo fp32) y de calidad de reranking (nDCG@10 en SQuAD-en), lo que facilita elegir la precision adecuada segun el presupuesto de memoria y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, encoder transformer) |
| Parametros totales | 150 M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8 dinamico, q4, q4f16, mxfp4, yd-q4sf16 (4,5 bits de media) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |
| Tamano del repositorio | 1,6 GB |
| Pipeline | text-ranking |
| Modelo base | cross-encoder/ettin-reranker-150m-v1 |
| Dataset / perdida declarados | dataset_size: 143.393.475; MSELoss |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT, una familia de encoders transformer con mejoras de eficiencia (atencion con rotacion posicional y kernels optimizados) disenada para tareas de comprension y ranking. Al ser un cross-encoder, recibe conjuntamente la consulta y el documento y produce una puntuacion de relevancia, lo que suele ofrecer mayor precision que los bi-encoders a costa de un coste de inferencia mayor por par.

Los metadatos de la model card indican un entrenamiento con `MSELoss` sobre un conjunto de 143.393.475 ejemplos, aunque no se detalla la composicion del dataset, el numero de tokens ni si hubo etapas de RLHF o DPO. La innovacion principal de esta publicacion no esta en el entrenamiento sino en la distribucion: el autor genera grafos ONNX en ocho precisiones, elimina las variantes que pierden calidad o no aportan ganancia, y publica metricas de fidelidad frente al grafo fp32 de referencia (que no se distribuye). Destaca la cuantizacion propietaria `yd-q4sf16` ("Youni Dynamic", 4,5 bits de media con computo en float16) y el soporte de MXFP4 en bloques de 32 con escala compartida (formato OCP Microscaling).

## Capacidades

- Reranking de pares consulta-documento (pipeline `text-ranking`), devolviendo una puntuacion de relevancia.
- Integracion en pipelines RAG y motores de busqueda para reordenar candidatos recuperados por un retriever.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js y navegador.
- Soporte de WebGPU y WASM en navegador con `onnxruntime-web` 1.30 o superior.
- Precisiones optimizadas para distintos hardware: GPU (fp16, fp8, q4f16, yd-q4sf16), CPU (q8, q4), NPU/WebNN (int16) y TensorRT (fp8, mxfp4).
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un modelo de ranking.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los 50-100 documentos mas relevantes con un retriever vectorial, el cross-encoder reordena los 10-20 mejores antes de pasarlos al LLM generador, mejorando la precision de las respuestas con un coste adicional de milisegundos por consulta.
- Busqueda empresarial en navegador: la variante `yd-q4sf16` (94 MB) o `q4f16` (141 MB) puede ejecutarse en WebGPU dentro de una aplicacion web sin servidor, ofreciendo reranking local para busquedas sobre documentacion interna o bases de conocimiento.
- Reranking en CPU para entornos sin GPU: las variantes `q8` (150 MB, 0,19 consultas/s) y `q4` (214 MB, 0,15 consultas/s) permiten desplegar el reranker en servidores modestos o contenedores sin acelerador, adecuadas para cargas de baja concurrencia.
- Motores de busqueda de codigo o documentacion tecnica: al ser un cross-encoder entrenado para ranking en ingles, puede reordenar resultados de busqueda sobre repositorios, wikis o manuales tecnicos en ingles con alta precision (nDCG@10 de 97,4 % en SQuAD-en para fp16).
- Filtrado de candidatos en sistemas de recomendacion de contenido textual: puntuar pares usuario-articulo o consulta-articulo para seleccionar los mejores resultados antes de mostrarlos.
- Evaluacion offline de sistemas de recuperacion: usar el modelo como juez de relevancia para calcular metricas de calidad (nDCG, MRR) sobre conjuntos de evaluacion en ingles.
- Despliegue en dispositivos edge con NPU: la variante `int16` (267 MB, A16W8) esta pensada para NPU, WebNN y WASM, permitiendo reranking local en portatiles o dispositivos con acelerador neuronal.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card (calidad = nDCG@10 en SQuAD-en, %; fidelidad = similitud coseno frente al grafo fp32; medidas en una NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Plataformas | Calidad (nDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 300 MB | GPU, CPU, WebGPU, WASM | 97,41 | 15,4 consultas/s (GPU) | 547 MB |
| fp8 | 151 MB | TensorRT, CUDA | 97,26 | 26,1 consultas/s | 407 MB |
| int16 | 267 MB | NPU, CPU, WebNN, WASM | 97,14 | no disponible | no disponible |
| q8 | 150 MB | CPU, WASM | 95,74 | 0,19 consultas/s | 170 MB |
| yd-q4sf16 | 94 MB | GPU, CPU, WebGPU, WASM | 97,07 | 15,8 consultas/s (GPU) | 305 MB |
| q4f16 | 141 MB | GPU, CPU, WebGPU, WASM | 97,26 | 15,5 consultas/s (GPU) | 345 MB |
| q4 | 214 MB | CPU, WASM | 97,53 | 0,15 consultas/s | 231 MB |
| mxfp4 | 137 MB | TensorRT, CPU | 96,79 | no disponible | no disponible |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; la calidad de `mxfp4` se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no tiene kernel para FP4 en la maquina de pruebas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 170 MB (q8 en CPU) y 547 MB (fp16 en GPU) segun la precision; en GPU las variantes fp16, q4f16 y yd-q4sf16 requieren entre 305 y 547 MB de memoria de proceso.
- GPU recomendadas: cualquier GPU con CUDA para fp16/fp8/q4f16/yd-q4sf16; TensorRT para fp8 y mxfp4. El autor midio con una RTX 4070 Ti (12 GB), pero el modelo cabe sobradamente en GPUs consumer mucho menores.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 1 GB de VRAM libre; tambien en iGPU via WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU/WASM, version 1.30 o superior), transformers.js, TensorRT, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: 15,4-15,8 consultas/s en GPU (fp16, q4f16, yd-q4sf16), 26,1 consultas/s con fp8 en TensorRT, y 0,15-0,19 consultas/s en CPU con q4/q8, segun las mediciones del autor en RTX 4070 Ti + i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ettin-reranker-150m-v1-ONNX (este) | 150 M | no disponible | nDCG@10 97,41 % (fp16, SQuAD-en) | Apache 2.0 | ONNX, 8 precisiones |
| cross-encoder/ettin-reranker-150m-v1 | 150 M | no disponible | referencia fp32 del original | Apache 2.0 | PyTorch/safetensors |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22 M | no disponible | no disponible | Apache 2.0 | PyTorch/ONNX |

La comparativa con otros rerankers de la misma categoria (por ejemplo, la familia BGE reranker o MiniLM cross-encoders) no esta disponible en la informacion proporcionada; los datos de calidad solo son comparables dentro de las propias precisiones de este repositorio.

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y etiquetado solo para ingles (`language: ["en"]`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan analisis de sesgos en la model card; como cualquier modelo entrenado sobre datos web, puede heredar sesgos de su corpus.
- Alucinacion: al ser un cross-encoder de ranking no genera texto, pero puede asignar puntuaciones altas a documentos irrelevantes o adversariales; conviene calibrar umbrales en produccion.
- Contexto: la longitud maxima de contexto no se especifica en la informacion disponible, lo que impide garantizar el comportamiento con documentos muy largos.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base.
- Caveats de produccion: el grafo fp32 de referencia no se publica; las variantes `mxfp4` no tienen kernel nativo en ONNX Runtime 1.29 (solo para GPUs con computo FP4); en navegador es obligatorio `onnxruntime-web` 1.30 o superior para WebGPU, ya que el import antiguo no carga `yd-q4sf16` y puede dar salidas incorrectas con algunos grafos `fp16`.
- Las metricas de velocidad y memoria corresponden a un unico entorno (RTX 4070 Ti + i7-8700K) y a cargas ligeras; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio pesa 1,6 GB porque incluye todas las precisiones; en despliegue conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-150m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
