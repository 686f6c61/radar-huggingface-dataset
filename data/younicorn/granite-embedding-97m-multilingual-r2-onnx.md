# Younicorn/granite-embedding-97m-multilingual-r2-ONNX

## Resumen

`Younicorn/granite-embedding-97m-multilingual-r2-ONNX` es una redistribucion en formato ONNX del modelo de embeddings `ibm-granite/granite-embedding-97m-multilingual-r2` de IBM, publicado por el usuario Younicorn. Se trata de un modelo de codificacion de texto (encoder) orientado a generacion de embeddings, no de un modelo generativo: convierte texto en vectores densos utilizables para busqueda semantica, recuperacion de informacion y similitud entre frases.

El modelo base emplea arquitectura ModernBERT con aproximadamente 97 millones de parametros y capacidad multilingue. Esta version ONNX empaqueta el modelo en cinco precisiones distintas (`fp16`, `int16`, `mxfp4`, `q4`, `q4f16`) dentro de un unico repositorio, con pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlo directamente sin depender de PyTorch.

Su relevancia radica en la portabilidad: al ofrecer variantes desde 154 MB (`mxfp4`) hasta 306 MB (`int16`), permite desplegar recuperacion semantica multilingue en GPU de consumo, CPU, WebGPU, WASM y NPU, con perdidas de calidad minimas respecto al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 97 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q4 (4-bit pesos, computo float32), q4f16 (4-bit pesos, computo float16) |
| Idiomas soportados | multilingue (segun nombre del modelo base; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-embedding-97m-multilingual-r2`, un encoder basado en ModernBERT con unos 97 millones de parametros, disenado para producir representaciones vectoriales de texto. No es un modelo generativo ni emplea mezcla de expertos: es un transformer bidireccional puro de codificacion.

Esta redistribucion no reentrena el modelo; genera grafos ONNX a partir de los pesos del modelo base en varias precisiones. Segun la model card, las variantes que perdian calidad o no aportaban ventaja fueron eliminadas, y los grafos float32 de referencia no se publican. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de ajuste (RLHF, DPO) en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y similitud entre frases.
- Recuperacion de informacion (retrieval) evaluada en los pares bitext-fr-en y squad-en.
- Soporte multilingue segun el modelo base (lista de idiomas no disponible).
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y NPU.
- Cuantizacion integrada con cinco precisiones seleccionables segun el equilibrio calidad/velocidad/memoria.
- No soporta generacion de texto, tool calling, agentes ni vision: es un encoder de embeddings.

## Casos de uso

- Busqueda semantica multilingue en aplicaciones web: el modelo indexa documentos y consultas en varios idiomas y devuelve los pasajes mas similares; la variante `q4f16` (155 MB, 2276 queries/s en GPU) permite servir busqueda en tiempo real sobre GPU de consumo.
- Recuperacion aumentada (RAG) en pipelines de LLM: genera embeddings de chunks de documentacion para alimentar un sistema de recuperacion; la precision `fp16` (195 MB) mantiene ndcg10 de 99,17 % en bitext-fr-en.
- Despliegue en navegador con transformers.js o WebGPU: la variante `q4f16` o `fp16` puede ejecutarse en cliente sin servidor, habilitando busqueda semantica offline en aplicaciones web.
- Clasificacion y deduplicacion de contenido: comparando embeddings de pares de textos se detectan duplicados o se agrupan documentos por similitud tematica.
- Ejecucion en CPU para entornos sin GPU: la variante `q4` (292 MB, 129,5 queries/s en CPU Intel i7-8700K) permite recuperacion semantica en servidores modestos o dispositivos embebidos.
- Despliegue en NPU o WebNN: la variante `int16` (A16W8, 306 MB) esta pensada para aceleradores de baja potencia con ndcg10 de 99,17 % en bitext-fr-en y 77,70 % en squad-en.
- Filtrado de candidatos en motores de recomendacion: los embeddings permiten puntuar similitud entre perfiles y elementos con latencia baja en lotes grandes.

## Benchmarks y rendimiento

Datos publicados en la model card (fidelidad medida como similitud coseno frente al grafo float32, y metricas de retrieval):

| Precision | Tamano | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 195 MB | 99,17 % | 77,80 % | 2927,5 queries/s (GPU) | 411 MB |
| int16 | 306 MB | 99,17 % | 77,70 % | no disponible | no disponible |
| mxfp4 | 154 MB | 99,04 % | 77,93 % | no disponible | no disponible |
| q4 | 292 MB | 98,80 % | 76,39 % | 129,5 queries/s (CPU) | 304 MB |
| q4f16 | 155 MB | 99,03 % | 76,98 % | 2276,3 queries/s (GPU) | 359 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: entre 304 MB (`q4`) y 411 MB (`fp16`) en carga ligera; variantes de 154-306 MB en disco.
- GPU recomendadas: cualquier GPU con CUDA para las variantes GPU (`fp16`, `q4f16`); TensorRT para `mxfp4`.
- Cabe en GPU de consumo: si, por ejemplo RTX 4070 Ti (12 GB) segun las mediciones de la model card; el consumo de memoria es inferior a 0,5 GB en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 2927,5 queries/s en GPU con `fp16`; 2276,3 queries/s en GPU con `q4f16`; 129,5 queries/s en CPU con `q4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-embedding-97m-multilingual-r2-ONNX (este) | 97 M | no disponible | ndcg10 99,17 % (bitext-fr-en, fp16) | Apache 2.0 | ONNX en HF |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97 M | no disponible | no disponible | Apache 2.0 | PyTorch/safetensors en HF |
| Alternativas de embeddings multilingues de ~100 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables de terceros; la unica comparacion directa posible es con el modelo base, del que esta redistribucion deriva.

## Limitaciones y advertencias

- Es un encoder de embeddings: no genera texto ni responde preguntas; su uso esta limitado a representaciones vectoriales.
- La lista concreta de idiomas soportados no esta disponible en la informacion proporcionada.
- La longitud de contexto no esta documentada; textos largos pueden requerir truncado o segmentacion.
- Las metricas de calidad solo cubren dos tareas de retrieval (bitext-fr-en y squad-en); el comportamiento en otros dominios o idiomas no esta verificado.
- La variante `q4` muestra la mayor perdida de calidad (ndcg10 76,39 % en squad-en frente a 77,80 % de `fp16`).
- Los graficos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion correspondiente.
- Repositorio con 31 descargas y 0 likes: no hay evidencia de adopcion ni mantenimiento continuado por parte del publicador.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/granite-embedding-97m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
