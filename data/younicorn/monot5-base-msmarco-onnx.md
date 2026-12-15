# Younicorn/monot5-base-msmarco-ONNX

## Resumen

`Younicorn/monot5-base-msmarco-ONNX` es una conversion a formato ONNX del modelo de reranking `castorini/monot5-base-msmarco`, publicado por el usuario Younicorn. Se trata de un modelo T5-base (alrededor de 220 millones de parametros, segun la arquitectura estandar de T5-base) afinado para la tarea de reranking de pasajes en recuperacion de informacion, originalmente entrenado sobre el conjunto MS MARCO. El repositorio no contiene un modelo nuevo, sino los grafos ONNX del modelo base distribuidos en varias precisiones de cuantizacion.

La relevancia de esta publicacion radica en que empaqueta todas las precisiones en un unico repositorio con una nomenclatura uniforme (`onnx/{componente}_{precision}.onnx`), de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js, entre otros) puede cargar los grafos directamente sin necesidad de convertir el modelo. El autor publica metricas de fidelidad y rendimiento medidas sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

El modelo resuelve el problema de puntuar y reordenar candidatos recuperados por un sistema de busqueda (por ejemplo, un retriever BM25 o denso) para mejorar el ranking final. Es un componente tipico de pipelines de busqueda y RAG, donde el coste de inferencia y el tamano del modelo importan en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), segun el modelo base `castorini/monot5-base-msmarco` |
| Parametros totales | no disponible en la informacion proporcionada (T5-base estandar: aproximadamente 220 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3 W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4bf16, q8 (int8 dinamico), yd-q4sbf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponibles |
| Licencia | other (`base-model-licence`, la del modelo base `castorini/monot5-base-msmarco`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `castorini/monot5-base-msmarco`, un T5-base afinado para reranking sobre MS MARCO. La arquitectura es un transformer encoder-decoder estandar de T5; en la practica se usa como modelo de secuencia a secuencia que produce una puntuacion de relevancia para un par consulta-pasaje. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La aportacion de este repositorio es la conversion a ONNX en multiples precisiones. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demas precisiones y que no se publican. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. La fidelidad se mide como similitud coseno entre las salidas de cada grafo y las del grafo float32 sobre entradas reales (1 = identico). Para `fp8` se reporta una fidelidad de 1.000; para el resto de precisiones se reporta la metrica de reranking ndcg10 sobre squad-en, que se mantiene en el rango 95,22-95,99 % frente al 95,74 % de `fp16`.

## Capacidades

- Reranking de pasajes para recuperacion de informacion: puntua pares consulta-pasaje y reordena candidatos.
- Generacion de texto secuencia a secuencia propia de T5, aunque el uso previsto es el reranking.
- Ejecucion en ONNX Runtime en multiples backends: GPU CUDA, CPU, TensorRT, WebGPU, WASM, NPU y WebNN segun la precision.
- Compatibilidad con programas en Python, C++, C# y transformers.js al cargar los grafos ONNX directamente.
- Seleccion de precision segun el compromiso calidad/tamano/velocidad: desde `yd-q4sbf16` (183 MB) hasta `fp16` (772 MB).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reranking en pipelines de busqueda web o corporativa: el modelo reordena los candidatos devueltos por un retriever (BM25 o denso) para mejorar la precision del top-k; su tamano reducido en cuantizacion (`q8` de 273 MB o `yd-q4sbf16` de 183 MB) permite desplegarlo en servidores modestos.
- Segunda etapa en sistemas RAG: tras la recuperacion inicial de fragmentos, el modelo puntua cada fragmento frente a la consulta del usuario para seleccionar el contexto que se pasa al modelo generador, reduciendo ruido en el prompt.
- Busqueda en dispositivos con recursos limitados: las variantes `q8`, `int16` y `mxfp4` estan pensadas para CPU, WASM, NPU o WebNN, lo que permite ejecutar el reranker en navegador o en hardware sin GPU.
- Servicio de reranking de baja latencia en GPU: con `fp16` o `q4bf16` sobre CUDA se obtienen del orden de 10 consultas por segundo en una RTX 4070 Ti (12 GB), adecuado para APIs de busqueda con trafico moderado.
- Evaluacion y prototipado de sistemas de recuperacion: al estar todas las precisiones en un mismo repositorio, se puede comparar el impacto de la cuantizacion en la calidad del ranking (ndcg10) antes de fijar una configuracion de produccion.
- Integracion en aplicaciones .NET o C++: al distribuirse como grafos ONNX con pesos externos, se carga directamente desde ONNX Runtime en entornos donde no se dispone de PyTorch.

## Benchmarks y rendimiento

Las metricas publicadas corresponden a la calidad del reranking (ndcg10 sobre squad-en) y a la fidelidad respecto al grafo float32, medidas por el autor del repositorio:

| Precision | Tamano | Calidad (ndcg10 squad-en) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 772 MB | 95,74 % | 10,3 consultas/s (GPU) | 1.045 MB |
| fp8 | 206 MB | fidelidad a float32: 1.000 | 10,8 consultas/s | 843 MB |
| int16 | 423 MB | 95,92 % | no disponible | no disponible |
| mxfp4 | 317 MB | 95,71 % | no disponible | no disponible |
| q4bf16 | 225 MB | 95,59 % | 10,0 consultas/s | 461 MB |
| q8 | 273 MB | 95,99 % | 0,25 consultas/s | 291 MB |
| yd-q4sbf16 | 183 MB | 95,22 % | 10,0 consultas/s | 417 MB |

Notas del autor: las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la GPU con CUDA y la CPU para las precisiones disenadas para ella. La velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. No existe `encoder_model` en `fp8`: debe usarse el de `fp16`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 291 MB (`q8`) y 1.045 MB (`fp16`) de memoria de proceso a carga ligera, segun las mediciones del autor; un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: el autor midio sobre una RTX 4070 Ti (12 GB); por el tamano de los grafos, cabe holgadamente en cualquier GPU consumer con CUDA (por ejemplo, RTX 3060 o superiores).
- Cabe en GPU consumer: si, en todas las precisiones; las variantes `q8`, `int16`, `mxfp4` y `fp16` tambien estan pensadas para CPU, WASM, NPU o WebNN.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) en CUDA, CPU, TensorRT, WebGPU, WASM, NPU y WebNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 10,0-10,8 consultas/s en GPU (RTX 4070 Ti) para `fp16`, `fp8`, `q4bf16` y `yd-q4sbf16`; 0,25 consultas/s en CPU para `q8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reranking | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/monot5-base-msmarco-ONNX | no disponible (T5-base, aprox. 220 M) | no disponible | ndcg10 95,22-95,99 % (squad-en) | other (`base-model-licence`) | ONNX, 7 precisiones |
| castorini/monot5-base-msmarco | no disponible (T5-base, aprox. 220 M) | no disponible | modelo de referencia del anterior | other (`base-model-licence`) | pesos originales |
| Otras alternativas de reranking | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de modelos comparables de la misma categoria; la unica comparacion posible es con el modelo base del que deriva, `castorini/monot5-base-msmarco`, que es la referencia float32 no publicada en este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado nuevo: es una conversion a ONNX del modelo base, por lo que hereda sus sesgos y limitaciones.
- Riesgo de alucinacion: al ser un modelo de reranking, su salida es una puntuacion de relevancia; no debe usarse como generador de texto sin evaluar su calidad en esa tarea.
- La licencia es `other` (`base-model-licence`), la del modelo base; debe revisarse el enlace de licencia de `castorini/monot5-base-msmarco` antes de cualquier uso comercial.
- No se documentan idiomas soportados; las metricas de calidad publicadas son sobre squad-en (ingles), por lo que el rendimiento en castellano no esta verificado.
- No se publica el grafo float32 de referencia, solo las precisiones cuantizadas; no existe `encoder_model` en `fp8` y debe usarse el de `fp16`.
- Las mediciones de velocidad y memoria son del autor en un hardware concreto (RTX 4070 Ti e i7-8700K) y a carga ligera; en produccion con lotes mayores o pools de memoria por defecto seran superiores.
- El modelo tiene 31 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/monot5-base-msmarco-ONNX
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco
- Licencia del modelo base: https://huggingface.co/castorini/monot5-base-msmarco
