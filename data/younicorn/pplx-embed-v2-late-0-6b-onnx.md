# Younicorn/pplx-embed-v2-late-0.6b-ONNX

## Resumen

pplx-embed-v2-late-0.6b-ONNX es una conversion a formato ONNX del modelo de embeddings perplexity-ai/pplx-embed-v2-late-0.6b, un encoder de 0,6 miles de millones de parametros orientado a generacion de embeddings de frases y reranking. Lo publica el usuario Younicorn y empaqueta, en un unico repositorio de 9,5 GB, todas las precisiones disponibles (fp16, int16, int8, q8, yd-q4sf16, q4f16, q4 y mxfp4) con pesos externos en ficheros `*.onnx_data`.

El modelo resuelve tareas de similitud semantica, recuperacion de informacion (retrieval) y reordenacion de resultados, con soporte multilingue y evaluacion sobre MTEB. La relevancia de esta version es que permite ejecutar el encoder fuera del ecosistema PyTorch: ONNX Runtime en Python, C++, C#, transformers.js, y tambien en navegador mediante onnxruntime-web 1.30 o superior con los proveedores WebGPU y WASM, con tablas de calidad, velocidad y memoria medidas por el autor.

Su arquitectura se corresponde con la del modelo base de Perplexity AI (etiquetado como Qwen3.5 en el repositorio), con 0,6 B de parametros. La licencia MIT se hereda del modelo original, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (etiqueta `qwen3_5` en los tags del repositorio) |
| Parametros totales | 0,6 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits medios, computo fp16), q4f16, q4, mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | Multilingue (sin listado detallado en la informacion disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no documenta detalles del entrenamiento: no se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF/DPO o ajuste contrastivo especifico. Lo unico que se conoce sobre la arquitectura es la etiqueta `qwen3_5` del modelo base, que apunta a una familia transformer de tipo Qwen con encoder de 0,6 B de parametros destinado a extraccion de caracteristicas (`feature-extraction`) y similitud de frases.

La innovacion tecnica principal de esta publicacion es el empaquetado multi-precision: los grafos ONNX de cada componente se almacenan con el patron `onnx/{component}_{precision}.onnx`, de modo que el mismo repositorio cubre desde ejecucion en GPU (fp16, q4f16, yd-q4sf16) hasta CPU, NPU, WebNN y WASM (int8, q8, q4, int16). El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican.

## Capacidades

- Extraccion de embeddings de texto (pipeline `feature-extraction`).
- Similitud semantica entre frases y documentos.
- Reranking de resultados y evaluacion de recuperacion (medido con ndcg10 en los conjuntos bitext-fr-en y squad-en).
- Uso multilingue declarado en la model card, aunque sin listado explicito de idiomas.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM en navegador.
- No soporta generation de texto, tool calling, agentes ni capacidades multimodales: es un encoder de embeddings.
- No se menciona soporte de contexto extendido ni mecanismos de thinking.

## Casos de uso

- Busqueda semantica en aplicaciones RAG: el modelo genera embeddings de consultas y fragmentos de documentos para indexar y recuperar por similitud coseno, con coste de memoria inferior a 1 GB en fp16 (989 MB de pesos).
- Reranking de candidatos en pipelines de recuperacion: los resultados de ndcg10 medidos (99,38 % en bitext-fr-en y 96,65 % en squad-en con fp16) indican que es adecuado como segunda etapa sobre un retriever rapido.
- Clustering y deduplicacion de documentos: los embeddings permiten agrupar contenido semanticamente proximo sin necesidad de GPU, usando las variantes q8 (496 MB) o q4f16 (645 MB).
- Busqueda dentro del navegador: con onnxruntime-web 1.30 o superior y el proveedor WebGPU, el modelo se ejecuta en cliente para recomendaciones o busqueda semantica sin enviar datos a servidor (la variante q4f16 y fp16 funcionan en WebGPU; yd-q4sf16 requiere la importacion `onnxruntime-web/webgpu`).
- Clasificacion y moderacion de contenido por similitud: comparar un texto nuevo con prototipos ya etiquetados aprovechando la cuantizacion int8 (fidelidad 0,997 frente a float32) para minimizar perdida de calidad.
- Despliegue en dispositivos de borde: las variantes pensadas para CPU, NPU, TensorRT, WebNN y WASM (int8, q8, int16) permiten integraciones en dispositivos sin GPU discreta.
- Sistemas de recomendacion basados en contenido: calcular embeddings de catalogo y usuario para ordenar resultados por afinidad semantica.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre similitud coseno frente al grafo float32 (fidelidad), ndcg10 en dos tareas de reranking, velocidad en ejecuciones por segundo y memoria del proceso, sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 989 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en ndcg10 99,38 %; squad-en ndcg10 96,65 % | 38,6 runs/s (GPU) | 1.325 MB |
| int16 | 1.260 MB | NPU, CPU, WebNN, WASM | bitext-fr-en 99,82 %; squad-en 96,85 % | no disponible | no disponible |
| int8 | 1.260 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad a float32: 0,997 | 6,0 runs/s (CPU) | 1.282 MB |
| q8 | 496 MB | CPU, WASM | bitext-fr-en 99,45 %; squad-en 96,78 % | 5,1 runs/s | 294 MB |
| yd-q4sf16 | 565 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 99,45 %; squad-en 96,61 % | 38,2 runs/s (GPU) | 867 MB |
| q4f16 | 645 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 99,82 %; squad-en 96,65 % | 36,9 runs/s (GPU) | 935 MB |
| q4 | 1.146 MB | CPU, WASM | bitext-fr-en 99,82 %; squad-en 96,98 % | 5,0 runs/s | 1.151 MB |
| mxfp4 | 638 MB | TensorRT, CPU | bitext-fr-en 99,63 %; squad-en 96,66 % | no disponible | no disponible |

Notas: una "run" es una llamada a todos los componentes sobre las entradas registradas. La calidad de mxfp4 se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no tiene kernels que calculen 4-bit float en la maquina de pruebas. La memoria es la del proceso con carga ligera. Los grafos float32 de referencia no se publican.

## Requisitos de hardware

- VRAM/peso para inferencia: entre 496 MB (q8) y 1,26 GB (int8, int16) de pesos; el proceso ocupa entre 294 MB (q8) y 1.325 MB (fp16) en carga ligera.
- GPU recomendadas: cualquier GPU con CUDA capaz de cargar 1 hasta 2 GB; la medicion del autor usa una RTX 4070 Ti. Para mxfp4 se orienta a GPU con computo FP4 (TensorRT) o CPU.
- Consumer GPU: si, cabe con holgura en cualquier GPU consumer con 4 GB o mas de VRAM, y tambien en NPU/CPU para las variantes int8, int16, q8 y q4.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30+ con los proveedores WebGPU y WASM; las variantes int8 estan pensadas tambien para TensorRT y NPU.
- Latencia y throughput: 38,6 runs/s en GPU con fp16, 36,9 runs/s con q4f16, 38,2 runs/s con yd-q4sf16; en CPU 5 a 6 runs/s con q8, q4 e int8. Batch mayores aumentan la memoria del proceso.
- Caveats de navegador: el proveedor WebGPU antiguo de la importacion simple de `onnxruntime-web` no carga las capas de 8 bits (yd-q4sf16) y da salidas incorrectas en algunos grafos fp16; hay que usar onnxruntime-web 1.30 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizaciones | Licencia | Tarea |
|---|---|---|---|---|---|
| pplx-embed-v2-late-0.6b-ONNX | 0,6 B | ONNX | fp16, int16, int8, q8, yd-q4sf16, q4f16, q4, mxfp4 | MIT | Embeddings, reranking |
| perplexity-ai/pplx-embed-v2-late-0.6b | 0,6 B | no disponible | no disponible | MIT | Embeddings, reranking |
| Otros encoders multilingues de tamanio ~0,6 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables alternativos en la informacion proporcionada. La unica comparacion inequivoca es con el propio modelo base: este repositorio anade formatos ONNX de baja precision y portabilidad sin cambiar el modelo.

## Limitaciones y advertencias

- No se documentan sesgos del modelo en la informacion disponible; al ser un encoder entrenado por Perplexity AI, hereda las caracteristicas y sesgos del modelo base.
- Riesgo de alucinacion no aplica en sentido generativo: produce vectores, no texto, pero puede devolver similitudes erroneas en dominios muy especificos.
- La longitud de contexto no estatica no esta indicada; conviene verificarla en la model card del modelo base antes de pasar fragmentos largos.
- Listado de idiomas no detallado: solo consta la etiqueta "multilingual".
- Algunas variantes no tienen velocidad o memoria medidas (int16 y mxfp4).
- mxfp4 no se puede evaluar en rendimiento en ONNX Runtime 1.29 por falta de kernels FP4 en la maquina de pruebas.
- En navegador, las versiones de onnxruntime-web anteriores a 1.30 dan resultados erroneos con fp16 y no cargan yd-q4sf16.
- El repositorio pesa 9,5 GB por incluir todas las precisiones; no es necesario descargar todo el conjunto para desplegar una variante concreta.
- No esta pensado para generacion de texto, tool calling ni agentes: usarlo para esas tareas requeriria un modelo distinto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/pplx-embed-v2-late-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- No se han encontrado otros enlaces (paper, blog o demo) en la informacion disponible.
