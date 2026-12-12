# Younicorn/pplx-embed-v2-late-0.6b-ONNX

## Resumen

pplx-embed-v2-late-0.6b-ONNX es una distribucion en formato ONNX del modelo de embeddings perplexity-ai/pplx-embed-v2-late-0.6b, publicado por el usuario Younicorn. No se trata de un modelo nuevo, sino de una conversion multprecision del modelo base de Perplexity AI, empaquetada en un unico repositorio que contiene todos los grafos ONNX en distintas precisiones (fp16, fp8, int16, int8, mxfp4, q4, q4f16, q8, q8f16 y yd-q4sf16), con los pesos externos en ficheros `*.onnx_data` adyacentes.

El modelo base es un encoder de aproximadamente 600 millones de parametros (0,6b) orientado a la generacion de embeddings y al reranking, con arquitectura de la familia Qwen3.5 segun la etiqueta `qwen3_5` del repositorio. La relevancia de esta distribucion radica en que permite ejecutar el modelo en practicamente cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, TensorRT, NPU) sin necesidad de convertir pesos manualmente, eligiendo la precision adecuada al hardware disponible.

Las mediciones de calidad publicadas por el autor se centran en tareas de reranking sobre los conjuntos bitext-fr-en y squad-en, con valores de ndcg10 superiores al 96 % en todos los casos, lo que sugiere una fidelidad alta respecto al grafo float32 de referencia. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Qwen3.5, segun etiqueta `qwen3_5`) |
| Parametros totales | aproximadamente 0,6 mil millones (0,6b, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q4 (pesos 4 bits, computo float32), q4f16, q8 (int8 dinamico), q8f16, yd-q4sf16 (4,5 bits de media, computo float16) |
| Idiomas soportados | no disponible (los benchmarks publicados incluyen frances-ingles y ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta `qwen3_5`, que lo situa en la familia Qwen3.5 de Alibaba. Por el nombre y el uso (embeddings y reranking), se trata de un encoder transformer de aproximadamente 600 millones de parametros, probablemente derivado de un modelo decoder de esa familia y adaptado a tareas de representacion densa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste contrastivo.

La aportacion tecnica de este repositorio concreto es la conversion multprecision a ONNX. El autor genera todos los grafos a partir de un grafo float32 de referencia que no publica, y elimina las variantes que pierden calidad. Cada grafo se publica con sus pesos externos, de modo que cualquier programa que use ONNX Runtime puede cargarlos directamente. Destaca la variante propietaria `yd-q4sf16` ("Youni Dynamic"), que promedia 4,5 bits con computo en float16 y que, segun las mediciones del autor, mantiene la calidad del resto de variantes con el menor consumo de VRAM registrado (3.877 MB).

## Capacidades

- Generacion de embeddings densos de texto, orientados a busqueda semantica y recuperacion de informacion.
- Reranking de pares consulta-documento, con calidad medida mediante ndcg10.
- Soporte multilingue parcial: los benchmarks publicados cubren pares frances-ingles y consultas en ingles; no se detalla la cobertura completa de idiomas.
- Ejecucion en multiples backends: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU en navegador; TensorRT; NPU; CPU; wasm.
- Seleccion de precision segun hardware: GPU (fp16, q4f16, q8f16, yd-q4sf16), CPU (q4, q8), NPU (int16, int8), TensorRT (fp8, int8, mxfp4) y compiladores (mxfp4).
- No se documentan capacidades de tool calling, agentes, vision ni audio; el modelo es un encoder de embeddings, no un modelo generativo de proposito general.

## Casos de uso

- Busqueda semantica en produccion: el modelo genera embeddings de documentos y consultas para un indice vectorial; la variante q8 (496 MB) permite indexar en CPU a bajo coste y la fp16 (989 MB) en GPU para maximizar calidad.
- Reranking de resultados de recuperacion: tras una primera fase de recuperacion, el modelo reordena los candidatos; los ndcg10 publicados (96,6-99,8 %) lo hacen adecuado como segunda etapa en pipelines RAG.
- RAG en aplicaciones con requisitos de privacidad: al poder ejecutarse en local con ONNX Runtime y CPU (q4, q8), permite desplegar recuperacion semantica sin enviar datos a servicios externos.
- Inferencia en navegador: las variantes q4f16, q8f16 y yd-q4sf16 funcionan con WebGPU y wasm, lo que habilita busqueda semantica del lado del cliente en aplicaciones web sin backend dedicado.
- Despliegue en dispositivos de borde y NPU: las variantes int16 e int8 estan pensadas para NPU, utiles en entornos con aceleradores dedicados y consumo energetico restringido.
- Servicios de clasificacion y similitud de textos: los embeddings permiten agrupar, deduplicar o clasificar documentos por similitud coseno, con la ventaja de disponer de una unica distribucion ONNX para todos los entornos.
- Deduplicacion y clustering de corpus multilingues: el rendimiento medido en bitext-fr-en sugiere utilidad en alineamiento y comparacion de textos entre frances e ingles.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de reranking (ndcg10) y mediciones de velocidad y VRAM realizadas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA.

| Precision | Tamano | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 989 MB | 99,38 % | 96,65 % | 7,1 items/s | 5.201 MB |
| fp8 | 497 MB | 99,45 % | 96,89 % | no disponible | no disponible |
| int16 | 1.260 MB | 99,82 % | 96,85 % | no disponible | no disponible |
| int8 | 1.260 MB | 99,46 % | 97,04 % | no disponible | no disponible |
| mxfp4 | 638 MB | 99,63 % | 96,66 % | no disponible | no disponible |
| q4 | 1.146 MB | 99,82 % | 96,98 % | no disponible | no disponible |
| q4f16 | 645 MB | 99,82 % | 96,65 % | 7,3 items/s | 4.064 MB |
| q8 | 496 MB | 99,45 % | 96,78 % | no disponible | no disponible |
| q8f16 | 764 MB | 99,38 % | 96,65 % | 7,3 items/s | 4.013 MB |
| yd-q4sf16 | 565 MB | 99,45 % | 96,61 % | 7,5 items/s | 3.877 MB |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas del reranking (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un encoder de embeddings).

## Requisitos de hardware

- VRAM estimada: entre 3.877 MB (yd-q4sf16) y 5.201 MB (fp16) en las variantes medidas en GPU; las variantes CPU (q4, q8) no requieren VRAM dedicada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; la RTX 4070 Ti (12 GB) es la referencia medida por el autor. Para fp8 y mxfp4 se requiere hardware con soporte FP8 o FP4 (TensorRT).
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; las variantes q4f16, q8f16 y yd-q4sf16 reducen el consumo a unos 4 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT, NPU y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles de forma nativa con este formato.
- Latencia y throughput: 7,1 items/s en fp16, 7,3 items/s en q4f16 y q8f16, y 7,5 items/s en yd-q4sf16, medidos en una RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pplx-embed-v2-late-0.6b-ONNX (este) | ~0,6b | no disponible | ONNX multprecision | MIT | Hugging Face |
| perplexity-ai/pplx-embed-v2-late-0.6b (base) | ~0,6b | no disponible | safetensors (presumiblemente) | MIT | Hugging Face |
| Alternativas de embeddings de ~0,6b | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables directos en la informacion proporcionada mas alla del modelo base del que deriva esta conversion.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de las metricas del autor.
- El autor no publica el grafo float32 de referencia, por lo que la fidelidad declarada ("cosine similarity al float32") no es verificable de forma externa.
- Las mediciones de velocidad y VRAM solo cubren las variantes probadas en GPU; para mxfp4, fp8 e int16 no se aportan datos de rendimiento.
- No se detalla la cobertura de idiomas; los benchmarks se limitan a frances-ingles y a consultas en ingles, por lo que el rendimiento en castellano no esta documentado.
- La longitud de contexto maxima no se especifica, lo que impide planificar el troceado de documentos con precision.
- Es un modelo de embeddings y reranking: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse con benchmarks generativos.
- Riesgo de sesgos y alucinacion en las representaciones: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- La licencia MIT permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del modelo original de Perplexity AI antes de desplegarlo.
- La fecha de creacion del repositorio (2026-12-12) es posterior a la fecha habitual de consulta; conviene confirmar la vigencia de los enlaces y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/pplx-embed-v2-late-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
