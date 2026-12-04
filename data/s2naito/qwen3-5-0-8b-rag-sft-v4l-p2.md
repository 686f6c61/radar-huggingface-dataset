# s2naito/qwen3.5-0.8b-rag-sft-v4l-p2

## Resumen

`s2naito/qwen3.5-0.8b-rag-sft-v4l-p2` es un ajuste fino mediante LoRA del modelo base `Qwen/Qwen3.5-0.8B`, desarrollado por el usuario s2naito. El modelo está especializado en respuesta corta a preguntas (short-answer QA) sobre un pipeline de generación aumentada por recuperación (RAG) construido sobre Wikipedia en japonés. No se trata de un modelo de propósito general, sino de un componente final de un sistema RAG concreto y reproducible: recibe un contexto recuperado y debe extraer la respuesta breve correcta.

El ajuste se realizó sobre el adaptador del modelo previo `s2naito/qwen3.5-0.8b-rag-sft-v4e`, continuando el entrenamiento durante una época adicional con tasa de aprendizaje 5e-05 sobre el mismo conjunto de datos (receta "Plan C"), incluyendo 115 preguntas de validación previamente reservadas y 400 preguntas de dos saltos (2-hop) construidas mecánicamente. El resultado es un modelo de 873 millones de parámetros (0,87B) con licencia Apache-2.0 y pesos en formato safetensors.

Su relevancia es acotada pero clara: demuestra cómo un modelo pequeño (~0,8B) puede especializarse en una tarea RAG muy concreta mediante LoRA y un pipeline de recuperación bien definido, lo que abarata el despliegue en producción para QA sobre Wikipedia japonesa. No obstante, su ámbito lingüístico se limita al japonés y su uso fuera de ese pipeline pierde sentido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atención no disponibles en la informacion proporcionada) |
| Parametros totales | 873.438.784 (~0,87B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`) y se ajusta mediante LoRA con `target_modules="all-linear"`, es decir, se aplican adaptadores de bajo rango a todas las capas lineales del transformer. El entrenamiento es una continuación del adaptador de `s2naito/qwen3.5-0.8b-rag-sft-v4e` durante 1 época con tasa de aprendizaje 5e-05, semilla 42, sobre el conjunto de datos de la receta SFT v4e más 115 preguntas de validación que antes estaban reservadas y 400 preguntas de dos saltos concatenadas mecánicamente (sin generación de texto, solo emparejamiento por coincidencia de cadenas y limpieza de comillas y puntuación).

Los datos de entrenamiento combinan JEMHopQA, NIILC QA y JSQuAD/JGLUE (todos CC BY-SA 4.0), además de `cl-nagoya/auto-wiki-qa` y los fragmentos de Wikipedia japonesa de `bumbuboon/llm-course-final-2026`. Los contextos de entrenamiento se construyen con el mismo pipeline de recuperación de producción: RRF a 4 vías con top-100, reranker Ruri, 2-hop basado en reglas, selección de artículo mediante `s2naito/qwen3.5-0.8b-rag-selector-v2` y `rerank_title_tail`, con `CONTEXT_TOP_K=5`. No se documenta el uso de RLHF ni DPO; el entrenamiento es SFT supervisado.

## Capacidades

- Respuesta corta a preguntas (short-answer QA) en japonés sobre contextos recuperados de Wikipedia.
- Extracción de respuestas breves a partir de un contexto de hasta 5 fragmentos (`CONTEXT_TOP_K=5`).
- Manejo de preguntas de dos saltos (2-hop) gracias a los 400 ejemplos añadidos en esta iteración.
- Integración con un pipeline RAG específico (RRF, reranker Ruri, selector de artículo, `rerank_title_tail`).
- Generación de texto en japonés (heredada del modelo base, aunque el ajuste la orienta a QA).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- QA sobre Wikipedia japonesa en producción: el modelo recibe los 5 fragmentos recuperados por el pipeline y devuelve una respuesta corta, lo que encaja con el formato exacto con el que fue entrenado y minimiza el riesgo de desviación.
- Sistemas de búsqueda con respuesta directa: integrado tras el recuperador y el reranker, permite ofrecer una respuesta concisa al usuario en lugar de una lista de enlaces, con un coste de inferencia muy bajo por el tamaño del modelo.
- Preguntas de dos saltos: los 400 ejemplos 2-hop añadidos permiten resolver preguntas que requieren combinar información de dos artículos, un caso habitual en asistentes de conocimiento enciclopédico.
- Despliegue en entornos con recursos limitados: con 0,87B de parámetros, el modelo cabe en GPUs de consumo y en CPU con cuantización, lo que facilita prototipos y despliegues de bajo coste.
- Evaluación de pipelines RAG: al estar entrenado con un pipeline reproducible y versiones fijas de cada componente, sirve como referencia para medir el impacto de cambios en el recuperador, el reranker o el selector de artículo.
- Generación de conjuntos de datos de QA en japonés: puede usarse para preanotar respuestas cortas sobre contextos recuperados y acelerar la creación de datos de entrenamiento para modelos mayores.
- Investigación sobre ajuste fino eficiente: el uso de LoRA con `all-linear` sobre un modelo de 0,8B constituye un caso de estudio de bajo coste para experimentar con recetas SFT y contextos RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,7-1,8 GB solo para pesos; en BF16 similar; en cuantización de 8 bits, en torno a 0,9-1 GB; en 4 bits, en torno a 0,5-0,6 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque para este tamaño las consumer son suficientes.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas con 4 GB o más de VRAM; también es viable en CPU con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF, no publicada), Ollama (previa conversión) y transformers con PEFT para cargar el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia baja en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| s2naito/qwen3.5-0.8b-rag-sft-v4l-p2 | 0,87B | No disponible | Japones | Apache-2.0 | QA corta sobre RAG de Wikipedia japonesa |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | Multilingue | Apache-2.0 | Propósito general |
| s2naito/qwen3.5-0.8b-rag-sft-v4e (predecesor) | ~0,8B | No disponible | Japones | Apache-2.0 | QA corta sobre RAG; sin los 400 ejemplos 2-hop ni las 115 preguntas de validación |
| s2naito/qwen3.5-0.8b-rag-selector-v2 | ~0,8B | No disponible | Japones | Apache-2.0 | Selección de artículo dentro del pipeline RAG |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ámbito lingüístico restringido al japonés: el ajuste y los datos son exclusivamente japoneses, por lo que el rendimiento en otros idiomas no está garantizado.
- Dependencia del pipeline: el modelo fue entrenado con un pipeline de recuperación concreto (RRF, reranker Ruri, selector v2, `CONTEXT_TOP_K=5`); usarlo con otro recuperador o con contextos distintos puede degradar la calidad de forma notable.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas no respaldadas por el contexto recuperado, especialmente si el contexto no contiene la respuesta.
- Sesgos: no se documentan análisis de sesgo; los datos provienen de Wikipedia japonesa y de conjuntos CC BY-SA 4.0, con los sesgos propios de esas fuentes.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datos de entrenamiento son CC BY-SA 4.0 (JEMHopQA, JSQuAD/JGLUE, NIILC QA, auto-wiki-qa, Wikipedia japonesa); conviene revisar las obligaciones de atribución y compartir-igual si se redistribuyen derivados de esos datos.
- Contexto máximo no documentado: no se especifica la longitud de contexto soportada, lo que impide planificar con precisión el tamaño de los fragmentos en producción.
- Sin benchmarks publicados: no hay métricas de calidad (EM, F1, exactitud) que permitan comparar objetivamente con alternativas.
- Modelo de nicho con pocas descargas (29) y sin likes: no cuenta con validación comunitaria amplia.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no debe asumirse que las herede del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4l-p2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Predecesor: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4e
- Selector de artículo: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-selector-v2
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset de fragmentos de Wikipedia: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
