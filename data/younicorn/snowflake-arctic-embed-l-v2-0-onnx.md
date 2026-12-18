# Younicorn/snowflake-arctic-embed-l-v2.0-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados de Snowflake/snowflake-arctic-embed-l-v2.0, un modelo de embeddings de texto basado en arquitectura XLM-RoBERTa desarrollado originalmente por Snowflake. Esta variante, publicada por el usuario Younicorn, empaqueta el modelo base en el formato ONNX con multiples precisiones (fp16, fp8, int16, q8, q4, q4f16, yd-q4sf16) en un unico repositorio, permitiendo su ejecucion en ONNX Runtime desde Python, C++, C#, transformers.js o el navegador via WebGPU y WASM.

El modelo resuelve tareas de sentence-similarity y recuperacion de informacion (retrieval) multilingue, con soporte para mas de 90 idiomas segun las etiquetas del repositorio. Su relevancia actual radica en que ofrece una via de despliegue ligera y portable del modelo original, con tamanos que van desde 355 MB (yd-q4sf16) hasta 1.363 MB (int16), lo que facilita su integracion en entornos con recursos limitados, navegadores o dispositivos edge.

El repositorio ocupa 7,4 GB e incluye todos los grafos y sus pesos externos (`*.onnx_data`). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, fp8 (E4M3 W8A8), int16 (A16W8), q8 (int8 dinamico), q4f16, q4, yd-q4sf16 (4,5 bits promedio) |
| Idiomas soportados | af, ar, az, be, bg, bn, ca, ceb, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, pa, pl, pt, qu, ro, ru, si, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Snowflake/snowflake-arctic-embed-l-v2.0 emplea una arquitectura XLM-RoBERTa, un transformer encoder multilingue disenado para generar representaciones vectoriales de texto (embeddings). Esta variante ONNX no modifica la arquitectura: exporta los grafos del modelo original a formato ONNX en distintas precisiones, manteniendo la fidelidad respecto al grafo float32 de referencia (medida como similitud coseno de las salidas).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable de esta variante es la cuantizacion dinamica propietaria "Youni Dynamic" (yd-q4sf16, 4,5 bits promedio con computo float16), que segun la model card mantiene o mejora la calidad de recuperacion respecto a fp16 en las metricas medidas (ndcg10 de 100,00 % en bitext-fr-en y 87,03 % en squad-en).

## Capacidades

- Generacion de embeddings de texto para tareas de sentence-similarity y recuperacion de informacion (retrieval).
- Soporte multilingue en mas de 90 idiomas, incluyendo castellano, ingles, frances, aleman, chino, arabe, hindi y la mayoria de lenguas europeas y asiaticas principales.
- Ejecucion en multiples entornos: Python, C++, C#, transformers.js, navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior).
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica multilingue: el modelo genera embeddings normalizados que permiten indexar documentos en mas de 90 idiomas y recuperar los mas relevantes por similitud coseno, con calidad medida en tareas de retrieval (ndcg10 de 87,73 % en squad-en con fp16).
- RAG (retrieval-augmented generation) en produccion: se usa como encoder de consultas y pasajes dentro de un pipeline RAG, con la ventaja de que la variante q8f16 (851 MB) mantiene ndcg10 de 87,99 % en squad-en y corre a 1.232 queries/s en GPU.
- Despliegue en navegador: la precision yd-q4sf16 (355 MB) o q4f16 (700 MB) permite ejecutar el modelo en WebGPU o WASM dentro de una aplicacion web, habilitando busqueda semantica local sin servidor.
- Clasificacion y deduplicacion de documentos: comparando embeddings de pares de textos se pueden detectar duplicados, agrupar documentos por tematica o filtrar contenido similar en corpus multilingues.
- Sistemas de recomendacion basados en contenido: los embeddings de descripciones de productos o articulos permiten calcular similitud entre items y generar recomendaciones sin depender de metadatos estructurados.
- Moderacion y clustering de contenido: agrupando embeddings de mensajes o publicaciones se pueden identificar temas recurrentes, detectar campanas coordinadas o clasificar tickets de soporte por similitud semantica.
- Busqueda en dispositivos edge: la precision q8 (569 MB, 333 MB de memoria en carga ligera) o q4 (1.220 MB) permite ejecutar el modelo en CPU sin GPU, adecuado para entornos con recursos muy limitados.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card corresponden a mediciones en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La calidad se mide como ndcg10 en dos tareas de retrieval:

| Precision | Tamano | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.134 MB | 99,88 % | 87,73 % | 1.363,6 queries/s (GPU) | 1.293 MB |
| q8f16 | 851 MB | 99,88 % | 87,99 % | 1.232,2 queries/s (GPU) | 1.033 MB |
| fp8 | 569 MB | 99,88 % | 86,86 % | 1.796,7 queries/s | 1.007 MB |
| int16 | 1.363 MB | 99,88 % | 87,78 % | no disponible | no disponible |
| q8 | 569 MB | 99,88 % | 85,39 % | 18,9 queries/s (CPU) | 333 MB |
| yd-q4sf16 | 355 MB | 100,00 % | 87,03 % | 1.246,9 queries/s (GPU) | 561 MB |
| q4f16 | 700 MB | 100,00 % | 87,09 % | 1.270,3 queries/s (GPU) | 889 MB |
| q4 | 1.220 MB | 99,88 % | 86,95 % | 11,5 queries/s (CPU) | 1.201 MB |

Nota: la velocidad y memoria de fp8 corresponden a la ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. Los grafos float32 de referencia no se publican.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 333 MB (q8 en CPU) y 1.293 MB (fp16 en GPU) en carga ligera, segun la tabla de la model card. Un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia), cualquier GPU con CUDA para fp16, q8f16, fp8, q4f16 y yd-q4sf16; TensorRT para fp8.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM para las precisiones cuantizadas en GPU (q4f16, yd-q4sf16, q8f16, fp16).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, version 1.30 o superior para WebGPU), transformers.js, text-embeddings-inference, endpoints de Hugging Face, TensorRT (para fp8).
- Latencia y throughput: 1.363,6 queries/s en GPU con fp16; 1.796,7 queries/s con fp8 en TensorRT; 18,9 queries/s en CPU con q8; 11,5 queries/s en CPU con q4.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/snowflake-arctic-embed-l-v2.0-ONNX | XLM-RoBERTa (ONNX cuantizado) | no disponible | 90+ | Apache 2.0 | ONNX | Hugging Face |
| Snowflake/snowflake-arctic-embed-l-v2.0 | XLM-RoBERTa | no disponible | 90+ | Apache 2.0 | safetensors (original) | Hugging Face |
| BAAI/bge-m3 | XLM-RoBERTa | 8.192 tokens (segun documentacion publica del modelo) | 100+ | MIT | safetensors, ONNX | Hugging Face |
| intfloat/multilingual-e5-large | XLM-RoBERTa | 512 tokens | 100+ | MIT | safetensors | Hugging Face |

La ventaja principal de esta variante frente al modelo original es la disponibilidad de grafos ONNX en multiples precisiones listos para ONNX Runtime y navegador, sin necesidad de exportar. Frente a bge-m3 y multilingual-e5-large, comparte la base XLM-RoBERTa y el enfoque multilingue, pero se distingue por el empaquetado especifico en ONNX con cuantizacion dinamica yd-q4sf16.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede responder preguntas ni generar texto.
- La longitud de contexto no se especifica en la informacion disponible; no se debe asumir un valor concreto sin consultar la model card del modelo base.
- La cuantizacion q8 en CPU reduce la calidad de retrieval en squad-en a 85,39 % frente al 87,73 % de fp16; para tareas sensibles a la precision conviene usar fp16, q8f16 o yd-q4sf16.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente la linea base de fidelidad.
- En navegador, la importacion estandar de onnxruntime-web mantiene el proveedor WebGPU antiguo: las capas de 8 bits (q8f16, yd-q4sf16) no cargan y algunos grafos fp16 dan salidas incorrectas; es necesario importar onnxruntime-web/webgpu 1.30 o superior.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del modelo original Snowflake.
- Riesgo de sesgos y alucinacion: no se documentan en la informacion disponible; al ser un encoder de embeddings, el riesgo de alucinacion se manifiesta como recuperacion de pasajes irrelevantes, no como texto inventado.
- El repositorio ocupa 7,4 GB por incluir todas las precisiones; en produccion conviene descargar solo los ficheros de la precision elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/snowflake-arctic-embed-l-v2.0-ONNX
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- transformers.js: https://github.com/huggingface/transformers.js
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
