# Younicorn/gte-multilingual-reranker-base-ONNX

## Resumen

`Younicorn/gte-multilingual-reranker-base-ONNX` es una conversión a formato ONNX del reranker multilingüe `Alibaba-NLP/gte-multilingual-reranker-base`, publicada por el usuario Younicorn. El modelo original lo desarrolla Alibaba-NLP (grupo de investigación de Alibaba) y su tarea es el reordenamiento (reranking) de pares consulta-documento: recibe una consulta y una lista de candidatos y devuelve una puntuación de relevancia por candidato, lo que permite refinar los resultados de una primera fase de recuperación en sistemas RAG y motores de búsqueda. La tarea declarada en el pipeline de Hugging Face es `text-ranking`, con etiqueta secundaria `text-classification`.

La aportación de esta ficha no es un modelo nuevo, sino un repositorio que empaqueta el mismo grafo en múltiples precisiones ONNX (`fp16`, `int16`, `int8`, `q8`, `yd-q4sf16`, `q4f16`, `q4`) para poder ejecutarlo con cualquier runtime compatible con ONNX (Python, C++, C#, `transformers.js` y navegador mediante WebGPU o WASM). El repositorio ocupa 7,0 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo.

Es relevante ahora porque ofrece una vía práctica de desplegar un reranker multilingüe cubriendo desde GPUs de consumo hasta CPU y navegador sin salir del ecosistema ONNX, con métricas de fidelidad frente al grafo float32 publicadas por el autor. No se proporciona el número de parámetros del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (modelo base: `Alibaba-NLP/gte-multilingual-reranker-base`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4sf16 (Youni Dynamic, 4,5 bits de media con cómputo fp16), q4f16, q4 |
| Idiomas soportados | 70 códigos declarados en la model card: af, ar, az, be, bg, bn, ca, ceb, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, no, pa, pl, pt, qu, ro, ru, si, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`onnx/{componente}_{precision}.onnx` y `*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base, más allá de su nombre (`gte-multilingual-reranker-base`) y de que pertenece a la familia GTE (General Text Embeddings) de Alibaba-NLP. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card de este repositorio describe únicamente el proceso de conversión a ONNX y el empaquetado de los grafos en distintas precisiones.

Las innovaciones técnicas documentadas son de tipo despliegue y cuantización: el repositorio publica grafos por componente y precisión, con pesos externos adjuntos, y descarta variantes que «perdieron calidad o no aportaron nada». Se define una precisión propia, `yd-q4sf16` (Youni Dynamic), de 4,5 bits de media con cómputo en float16, y se especifica que las capas de 8 bits (`yd-q4sf16`) requieren `onnxruntime-web` 1.30 o superior con el proveedor WebGPU nuevo; con el import antiguo `onnxruntime-web` esas capas no cargan y algunos grafos `fp16` producen salidas incorrectas. Los grafos float32, referencia a partir de la cual se construyen las demás precisiones, no se publican.

## Capacidades

- Reranking de pares consulta-documento: puntuación de relevancia para ordenar una lista de candidatos recuperados.
- Clasificación de texto (etiqueta `text-classification` en los tags del repositorio).
- Soporte multilingüe amplio: 70 códigos de idioma declarados, entre ellos español, inglés, francés, alemán, árabe, hindi, chino, japonés, coreano, ruso, turco, vietnamita, tailandés y varios idiomas africanos e indios.
- Ejecución en múltiples runtimes: cualquier programa de ONNX Runtime (Python, C++, C#) y `transformers.js`.
- Ejecución en navegador mediante WebGPU (proveedor WebGPU de ONNX Runtime, `onnxruntime-web` 1.30 o posterior) y WASM.
- Compatibilidad con `text-embeddings-inference` y `endpoints_compatible`, según los tags del repositorio.
- Requiere `custom_code` según los tags del repositorio.

## Casos de uso

- Segunda fase de un pipeline RAG: tras recuperar, por ejemplo, 50 documentos con un modelo de embeddings, se puntúan todos con este reranker para quedarse con los 5 más relevantes antes de pasarlos al generador. La naturaleza multilingüe del modelo permite que la consulta y los documentos estén en idiomas distintos.
- Búsqueda empresarial interna multilingüe: ordenar resultados de un índice documental en 70 idiomas, aprovechando que un único modelo cubre consultas en español, inglés, alemán, japonés, árabe y demás, en lugar de mantener un reranker por idioma.
- Atención al cliente y FAQ: puntuar respuestas candidatas de una base de conocimiento frente a la pregunta del usuario y seleccionar la más pertinente antes de mostrarla o de alimentar un agente.
- Reranking en el cliente (navegador): desplegar el grafo `yd-q4sf16` (209 MB) o `q4f16` (466 MB) vía WebGPU con `onnxruntime-web` 1.30+ para reordenar resultados de búsqueda localmente sin enviar la consulta ni los documentos a un servidor; según las mediciones del autor rinde unas 150 llamadas por segundo en una RTX 4070 Ti.
- Despliegue en CPU sin GPU: usar `q8` (340 MB, 3,8 llamadas por segundo en un Intel i7-8700K según el autor) o `q4` para entornos donde no hay acelerador disponible y el tráfico es moderado, eligiendo `q8` por su mayor fidelidad (0,996 frente a 0,969 de `q4`).
- Aceleración en NPU o TensorRT: emplear `int16` (A16W8) o `int8` (W8A8) cuando el destino es un NPU, WebNN o TensorRT, con `int8` midiendo una fidelidad de 0,965 frente al float32.
- Limpieza de datasets de instrucciones o pares pregunta-respuesta: puntuar miles de pares para filtrar candidatos poco relevantes antes del entrenamiento.
- Deduplicación semántica y ordenación de formularios: dado que la tarea es de ranking, puede ordenar respuestas candidatas en encuestas o clasificaciones abiertas por relevancia a una consulta dada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica métricas de fidelidad y rendimiento de las precisiones ONNX medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29; una ejecución («run») es una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 629 MB | GPU, CPU, WebGPU, WASM | 1,000 | 180,6 runs/s (GPU) | 927 MB |
| `int16` | 917 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 917 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,965 | 3,0 runs/s (CPU) | 1.004 MB |
| `q8` | 340 MB | CPU, WASM | 0,996 | 3,8 runs/s | 422 MB |
| `yd-q4sf16` | 209 MB | GPU, CPU, WebGPU, WASM | 0,999 | 153,6 runs/s (GPU) | 527 MB |
| `q4f16` | 466 MB | GPU, CPU, WebGPU, WASM | 0,995 | 151,6 runs/s (GPU) | 767 MB |
| `q4` | 865 MB | CPU, WASM | 0,969 | 2,8 runs/s | 921 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). La memoria indicada es la que consume el proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Los huecos de velocidad y memoria en `int16` no se midieron en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM y memoria según precisión: 927 MB de proceso con `fp16`, 767 MB con `q4f16`, 527 MB con `yd-q4sf16`, 422 MB en CPU con `q8`, 921 MB en CPU con `q4`, 1.004 MB en CPU con `int8`. Son cifras medidas por el autor en carga ligera, no cotas teóricas.
- Cabe en cualquier GPU de consumo reciente: el autor midió 180,6 runs/s con `fp16` y 153,6 runs/s con `yd-q4sf16` en una RTX 4070 Ti (12 GB). No se publican mediciones para A100, H100 otros modelos; por tamaño de peso, cualquier GPU con al menos 1 GB de VRAM libre debería poder cargar las variantes cuantizadas.
- En CPU: 3,0 runs/s con `int8`, 3,8 runs/s con `q8` y 2,8 runs/s con `q4` sobre un Intel i7-8700K.
- Aceleración: NPU y WebNN con las variantes `int16` e `int8`; TensorRT con `int8`; WebGPU y WASM en navegador.
- Opciones de despliegue: cualquier runtime de ONNX Runtime (Python, C++, C#), `transformers.js` y `onnxruntime-web` (con el proveedor WebGPU en la versión 1.30 o posterior). Los tags del repositorio indican compatibilidad con `text-embeddings-inference` y con endpoints. No se mencionan despliegues con vLLM ni Ollama, que no aplican a un modelo de ranking de este formato.
- Latencia y throughput: los valores anteriores (runs/s) son la única referencia publicada; no se proporcionan latencias por petición ni cifras con lotes grandes.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/gte-multilingual-reranker-base-ONNX | Reranking (text-ranking) | no disponible | no disponible | 70 códigos | apache-2.0 | ONNX, múltiples precisiones, 126 descargas, 0 likes |
| Alibaba-NLP/gte-multilingual-reranker-base | Reranking | no disponible | no disponible | no disponible en esta ficha | apache-2.0 | Modelo base original, referencia de calidad float32 |
| Rerankers multilingües alternativos (p. ej. familia BGE-reranker) | Reranking | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La única comparación con datos solidos es frente al modelo base `Alibaba-NLP/gte-multilingual-reranker-base`, del que este repositorio es una conversión ONNX cuantizada con licencia heredada apache-2.0. No hay datos de comparación de precisión frente a otros rerankers en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde preguntas, solo puntúa pares consulta-documento. No debe usarse como sustituto de un LLM.
- Riesgo de alucinación: no aplica en el sentido clásico, pero el ranking puede ser incorrecto si la consulta o el documento están fuera del dominio de entrenamiento del modelo base; no hay evaluación de precisión publicada en esta ficha.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento y de sus 70 idiomas con volúmenes de datos muy desiguales.
- Limitaciones de contexto e idioma: no se indica la longitud máxima de entrada. Los idiomas con menos datos (por ejemplo, `ceb`, `ht`, `qu`, `yo`, `lo`, `my`) pueden rendir peor que los mayoritarios.
- Restricciones de licencia: apache-2.0, que permite uso comercial con las obligaciones de la licencia (incluir el aviso de licencia y el de copyright). No se añaden restricciones específicas en la model card.
- Caveat de despliegue en navegador: las capas de 8 bits de `yd-q4sf16` no cargan con el import antiguo `onnxruntime-web`; algunos grafos `fp16` dan salidas incorrectas con el proveedor WebGPU antiguo. Hay que usar `onnxruntime-web` 1.30 o posterior con `onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`.
- Requiere `custom_code` según los tags, lo que implica revisar el código personalizado antes de confiar en el repositorio en producción.
- El repositorio ocupa 7,0 GB porque incluye todas las precisiones; conviene descargar solo los archivos de la precisión elegida.
- Los grafos float32 no se publican, por lo que no se puede reproducir localmente la referencia de calidad.
- La memoria publicada es en carga ligera; con lotes grandes o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- Fidelidad de `int8` (0,965) y `q4` (0,969) por debajo de las demás: evaluar si la degradación es aceptable para el caso de uso antes de desplegarlas.
- El repositorio tiene 126 descargas y 0 likes; no hay evidencia de comunidad ni mantenimiento continuado más allá de la última actualización registrada el 2026-12-27.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/gte-multilingual-reranker-base-ONNX
- Modelo base original: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- ONNX Runtime Web (documentación de WebGPU): no se proporciona enlace en la información disponible
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
