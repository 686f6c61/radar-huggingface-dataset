# Xylolabs/snowflake-arctic-embed-s-QC

## Resumen

`snowflake-arctic-embed-s-QC` es una versión cuantizada del modelo de embeddings de recuperación `Snowflake/snowflake-arctic-embed-s`, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. La publica el usuario Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y su propósito es ejecutar el codificador de embeddings en hardware Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing) mediante `onnxruntime-qnn` en lugar de en CPU o GPU convencional.

El modelo base es un codificador transformer compacto de 12 capas con dimensión oculta de 384 y una longitud de secuencia de 256 tokens, con pooling CLS, orientado a tareas de recuperación de texto en inglés. La versión QC mantiene la arquitectura y aplica cuantización W8A16, produciendo un binario de 40,9 MB que alcanza 39,6 ms por secuencia de 256 tokens (25,29 embeddings por segundo) en el HTP v68 con una paridad de 0,9662 de similitud coseno frente a FP32.

Su relevancia radica en que permite desplegar búsqueda semántica y RAG en dispositivos con NPU Hexagon de bajo consumo, un nicho poco cubierto por los formatos habituales (GGUF, safetensors). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 12 capas, pooling CLS (modelo base `snowflake-arctic-embed-s`) |
| Parametros totales | no disponible (dimensión oculta 384; el binario cuantizado ocupa 40,9 MB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (secuencia de entrada del encoder) |
| Tipos de cuantizacion | W8A16 (pesos en 8 bits, activaciones en 16 bits) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN para Hexagon NPU, ejecutados con `onnxruntime-qnn` (repositorio en formato ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo base `Snowflake/snowflake-arctic-embed-s` es un codificador transformer de 12 capas con dimensión oculta de 384, entrenado por Snowflake para tareas de recuperación de texto (embeddings densos con pooling CLS). Esta versión QC no reentrena el modelo: toma el checkpoint `e596f5074675` del modelo base y lo convierte en binarios de contexto QNN para la NPU Hexagon, con cuantización W8A16.

La innovación técnica de esta ficha es el propio proceso de cuantización y empaquetado para QNN: el resultado es un artefacto de 40,9 MB que se ejecuta sobre el HTP v68 en modo `burst` de la plataforma QCS6490 DragonWing, con una latencia de 39,6 ms por secuencia de 256 tokens y una fidelidad de 0,9662 de similitud coseno respecto a FP32. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (pipeline `feature-extraction`).
- Codificación de secuencias de hasta 256 tokens con pooling CLS.
- Búsqueda semántica y similitud entre consultas y documentos en inglés.
- Ejecución en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- No soporta tool calling ni function calling (es un modelo de embeddings, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Búsqueda semántica en dispositivos edge: el modelo genera embeddings de consultas y documentos en la NPU Hexagon de un dispositivo con QCS6490, con 39,6 ms por secuencia de 256 tokens, lo que permite indexar y recuperar localmente sin depender de la nube.
- RAG en dispositivos de bajo consumo: integrado en un pipeline de recuperación aumentada en un dispositivo embebido, el codificador produce los vectores de los fragmentos de documento y de la consulta del usuario para seleccionar los pasajes relevantes antes de pasarlos a un LLM local.
- Duplicados y clustering de documentos: al generar embeddings de 384 dimensiones, se pueden agrupar noticias, tickets o registros por similitud coseno en un flujo offline ejecutado sobre la NPU.
- Filtrado previo en pipelines de moderación o clasificación: los embeddings permiten comparar el texto entrante con prototipos de categorías y descartar o enrutar casos antes de un modelo más costoso.
- Búsqueda dentro de aplicaciones móviles o industriales: la ventana de 256 tokens encaja con consultas cortas y fragmentos de documento breves, típicos de búsqueda por palabras clave o preguntas frecuentes.
- Evaluación de paridad de cuantización: el artefacto sirve como referencia para validar que una cuantización W8A16 en QNN mantiene una similitud coseno de 0,9662 frente a FP32 antes de desplegar en producción.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`) | QCS6490 DragonWing | W8A16 | 40,9 MB | 39,6 ms (25,29 emb/s) | 0,9662 cos vs FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para ejecutarse en NPU Hexagon. El binario cuantizado ocupa 40,9 MB.
- GPU recomendadas: no aplica; el artefacto está orientado a NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Cabe en consumer GPU: no está diseñado para GPU; para ejecución en CPU/GPU habría que usar el modelo base `Snowflake/snowflake-arctic-embed-s` en otro formato.
- Opciones de despliegue: `onnxruntime` con el proveedor `onnxruntime-qnn` (requiere `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,6 ms por secuencia de 256 tokens y 25,29 embeddings por segundo en QCS6490 DragonWing con W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/snowflake-arctic-embed-s-QC` | no disponible (binario 40,9 MB, W8A16) | 256 tokens | 39,6 ms/seq en QCS6490, 0,9662 cos vs FP32 | Apache-2.0 | Hugging Face, formato QNN |
| `Snowflake/snowflake-arctic-embed-s` (base) | no disponible | 256 tokens | no disponible en esta ficha | Apache-2.0 | Hugging Face, safetensors/ONNX |
| Otros modelos de embeddings en inglés de tamaño similar | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo en inglés; no cubre otros idiomas.
- Ventana de contexto de 256 tokens, insuficiente para documentos largos sin troceado previo.
- La cuantización W8A16 introduce una pérdida de fidelidad medida de 0,9662 de similitud coseno frente a FP32; en tareas sensibles a la precisión del ranking conviene validar el impacto.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El artefacto está atado a la NPU Hexagon y al runtime QNN; no es portable a GPU o CPU sin usar el modelo base en otro formato.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio.
- Riesgo de alucinación no aplica directamente al ser un codificador, pero sí el riesgo de recuperar pasajes irrelevantes si los embeddings cuantizados degradan la separación semántica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/snowflake-arctic-embed-s-QC
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-s
- Checkpoint base referenciado: https://huggingface.co/Snowflake/snowflake-arctic-embed-s/tree/e596f507467533e48a2e17c007f0e1dacc837b33
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
