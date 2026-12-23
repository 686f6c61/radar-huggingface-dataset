# software-mansion/multi-qa-mpnet-base-dot-v1-ExecuTorch

## Resumen

`software-mansion/multi-qa-mpnet-base-dot-v1-ExecuTorch` es la exportación a ExecuTorch del modelo de recuperación de frases `multi-qa-mpnet-base-dot-v1` de sentence-transformers, publicada por Software Mansion para su uso en la librería React Native ExecuTorch. El modelo original es un encoder tipo MPNet (variante de transformer con preentrenamiento enmascarado y permutado) afinado para similitud semántica con producto escalar, orientado a recuperación de pasajes y preguntas-respuestas. La relevancia de esta versión radica en que distribuye los pesos como programas `.pte` listos para ejecutarse en dispositivo (móvil y edge), con variantes para los backends Vulkan y XNNPACK en precisión fp32, fp16, int8 y 8da4w.

El repositorio no contiene un modelo generativo: es un encoder de embeddings que produce representaciones vectoriales para búsqueda semántica, re-ranking y sistemas de QA extractiva. El tamaño del repositorio es de 3,3 GB, aunque los ficheros individuales `.pte` van de 69,1 MB (8da4w) a 416 MB (fp32).

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados en la documentación proporcionada; el modelo base MPNet suele rondar los 110 millones de parámetros, pero ese dato no figura en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MPNet (transformer con preentrenamiento enmascarado y permutado), exportado a ExecuTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int8 (8da8w), 8da4w (int4 con group size 32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.pte` (ExecuTorch), con tokenizer en `tokenizer.json` |

Variantes incluidas en el repositorio:

| Ruta | Backend | Precisión | Tamano |
|---|---|---|---|
| `vulkan/multi_qa_mpnet_base_dot_v1_vulkan_fp16.pte` | Vulkan | fp16 | 208 MB |
| `vulkan/multi_qa_mpnet_base_dot_v1_vulkan_int8.pte` | Vulkan | int8 | 127 MB |
| `xnnpack/multi_qa_mpnet_base_dot_v1_xnnpack_8da4w.pte` | XNNPACK | 8da4w (int4, group 32) | 69,1 MB |
| `xnnpack/multi_qa_mpnet_base_dot_v1_xnnpack_fp32.pte` | XNNPACK | fp32 | 416 MB |
| `xnnpack/multi_qa_mpnet_base_dot_v1_xnnpack_int8.pte` | XNNPACK | int8 (8da8w) | 105 MB |

## Arquitectura y entrenamiento

El modelo subyacente es `multi-qa-mpnet-base-dot-v1` de sentence-transformers, un encoder MPNet afinado para similitud de frases con producto escalar como función de similitud. MPNet combina el enmascaramiento de tokens de BERT con la predicción de tokens permutados de XLNet, lo que permite capturar dependencias bidireccionales sin el desajuste entre preentrenamiento y ajuste fino. La versión exportada conserva la arquitectura del encoder y añade el pipeline de exportación de ExecuTorch para ejecución en dispositivo.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Las cuantizaciones se aplican sobre las capas Linear: XNNPACK int8 usa activaciones dinámicas int8 y pesos int8 por canal (8da8w), mientras que 8da4w usa pesos int4 con group size 32; ambas variantes mantienen la tabla de embeddings en int8. La innovación destacable de esta publicación es la exportación multi-backend (Vulkan para GPU móvil y XNNPACK para CPU) con compatibilidad declarada para ExecuTorch v1.4.1.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica mediante producto escalar.
- Recuperación de pasajes (passage retrieval) para sistemas de pregunta-respuesta.
- Búsqueda semántica y re-ranking de candidatos en pipelines de RAG.
- Ejecución en dispositivo (on-device) en móviles y entornos edge mediante ExecuTorch.
- Soporte de dos backends de ejecución: Vulkan (GPU) y XNNPACK (CPU).
- Cuantización a int8 y 8da4w para reducir el tamaño en memoria y el consumo.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales (visión o audio), al tratarse de un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: el modelo genera embeddings de consultas y documentos en el propio dispositivo, permitiendo búsqueda local sin enviar datos a un servidor; la variante 8da4w (69,1 MB) es adecuada para dispositivos con memoria limitada.
- RAG on-device: se usa para recuperar pasajes relevantes de una base documental local antes de pasarlos a un modelo generativo, reduciendo la latencia y preservando la privacidad.
- Atención al cliente en apps móviles: emparejamiento de preguntas de usuarios con respuestas de una FAQ mediante similitud de embeddings, con el backend XNNPACK int8 para CPU.
- Re-ranking en pipelines de búsqueda: se puntúan candidatos recuperados por un índice léxico usando el producto escalar de los embeddings del modelo.
- Clasificación y agrupamiento de textos cortos: los embeddings sirven para clustering de tickets, detección de duplicados o enrutamiento de consultas.
- Sistemas de QA extractiva en edge: dado un conjunto de pasajes, se selecciona el más relevante para una pregunta antes de aplicar un extractor de respuestas.
- Filtrado de contenido en tiempo real en el dispositivo: comparación de mensajes contra una lista de referencias mediante similitud semántica.

## Benchmarks y rendimiento

La model card proporciona resultados de recuperación de pasajes en SQuAD v1.1 dev (2000 preguntas contra sus 315 párrafos), con producto escalar:

| Precisión | top-1 | MRR |
|---|---|---|
| fp32 | 64,60 | 0,7645 |
| int8 | 65,00 | 0,7671 |
| 8da4w | 63,80 | 0,7578 |

La cuantización int8 mantiene el rendimiento respecto a fp32 (incluso ligeramente superior en top-1), mientras que 8da4w pierde aproximadamente 0,8 puntos de top-1 y 0,007 de MRR. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 69,1 MB (8da4w) y 416 MB (fp32) de pesos, más el overhead del runtime de ExecuTorch y del tokenizer.
- GPU recomendadas: cualquier GPU compatible con Vulkan en móvil (Adreno, Mali) para las variantes `vulkan/*.pte`; en escritorio, GPUs con soporte Vulkan.
- CPU: las variantes XNNPACK están pensadas para CPU ARM/x86; la variante 8da4w es la más adecuada para dispositivos con poca memoria.
- Cabe en GPU consumer y en móviles de gama media gracias a las variantes int8 y 8da4w.
- Opciones de despliegue: runtime ExecuTorch v1.4.1 y la librería React Native ExecuTorch; no se indica soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato `.pte` es específico de ExecuTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multi-qa-mpnet-base-dot-v1-ExecuTorch | no disponible | no disponible | `.pte` (ExecuTorch) | apache-2.0 | Hugging Face, React Native ExecuTorch |
| multi-qa-mpnet-base-dot-v1 (sentence-transformers) | no disponible | no disponible | safetensors/PyTorch | apache-2.0 | Hugging Face |
| Otros encoders de sentence-transformers (p. ej. all-mpnet-base-v2) | no disponible | no disponible | safetensors/PyTorch | apache-2.0 | Hugging Face |

La diferencia principal frente al modelo original de sentence-transformers es el formato de despliegue: esta versión está optimizada para ejecución en dispositivo con ExecuTorch y cuantizaciones específicas, mientras que el original está orientado a inferencia en servidor con PyTorch. No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder de embeddings: no genera texto ni mantiene conversaciones; no sirve para tareas generativas.
- No se dispone de información sobre sesgos conocidos ni sobre idiomas soportados; el modelo base está entrenado principalmente en inglés, pero ese dato no figura en la información disponible.
- Riesgo de alucinación no aplica directamente, pero la recuperación puede devolver pasajes irrelevantes si el corpus no se ajusta al dominio.
- La compatibilidad está garantizada solo con ExecuTorch v1.4.1; versiones anteriores o posteriores pueden fallar al cargar los `.pte`, ya que ExecuTorch no garantiza compatibilidad hacia adelante.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de sentence-transformers.
- El repositorio ocupa 3,3 GB en total; en producción conviene descargar solo la variante necesaria.
- No se dispone de información sobre longitud máxima de secuencia; secuencias más largas de lo esperado pueden truncarse o fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/multi-qa-mpnet-base-dot-v1-ExecuTorch
- Modelo base: https://huggingface.co/sentence-transformers/multi-qa-mpnet-base-dot-v1/tree/main
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de React Native ExecuTorch: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
