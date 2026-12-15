# Xylolabs/bge-large-en-v1.5-QC

## Resumen

bge-large-en-v1.5-QC es una cuantizacion en formato de binarios de contexto QNN del modelo de embeddings BAAI/bge-large-en-v1.5, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un encoder BERT de 24 capas orientado a generacion de embeddings de texto en ingles, y esta variante lo empaqueta en dos shards con cuantizacion W8A16 para el runtime onnxruntime-qnn.

El problema que resuelve es la ejecucion eficiente de un modelo de recuperacion de informacion densa en hardware de borde con NPU Hexagon, sin necesidad de GPU. Con un tamano de binario de 372,8 MB y una latencia de 224,7 ms por lote en un QCS6490 DragonWing, permite desplegar busqueda semantica y RAG en dispositivos empotrados.

Es relevante ahora porque la cuantizacion especifica para aceleradores NPU de Qualcomm sigue siendo poco comun en el ecosistema open source, y esta ficha documenta una alternativa reproducible con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de 24 capas (base: BAAI/bge-large-en-v1.5) |
| Parametros totales | no disponible (el modelo base BGE-large tiene aproximadamente 335 M, dato no explicitado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | seq_len = 256 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn), 2 shards, 372,8 MB |
| Pooling | CLS pooling, dimension de embedding 1024 |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en las pruebas) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder tipo BERT de 24 capas, el mismo del modelo BAAI/bge-large-en-v1.5, especializado en generacion de embeddings de frases y documentos. La variante QC no reentrena el modelo: toma los pesos del checkpoint base (commit `d4aa6901d3a4`) y los convierte a binarios de contexto QNN con cuantizacion W8A16, divididos en dos shards para su carga en la NPU Hexagon.

No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de ajuste del modelo base en la informacion proporcionada. La innovacion tecnica destacable de esta variante es el empaquetado especifico para el runtime onnxruntime-qnn, que permite ejecutar el encoder sobre el Hexagon Tensor Processor (HTP) en modo `burst`, con una paridad de coseno de 0,9711 frente a FP32.

## Capacidades

- Generacion de embeddings de texto en ingles con pooling CLS y dimension de salida 1024.
- Recuperacion semantica y busqueda densa (feature-extraction).
- Ejecucion en NPU Hexagon mediante onnxruntime-qnn, sin GPU.
- Procesamiento de secuencias de hasta 256 tokens.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.
- No dispone de capacidades multilingues (solo ingles).
- No dispone de vision ni audio.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el modelo genera embeddings de 1024 dimensiones con 256 tokens de contexto, adecuado para indexar y consultar documentos en un dispositivo con NPU Hexagon sin conexion a la nube.
- RAG embebido en hardware Qualcomm: integrado en un pipeline de recuperacion local, permite recuperar fragmentos relevantes antes de pasar la consulta a un LLM, con una latencia de 224,7 ms por lote en QCS6490.
- Clasificacion y deduplicacion de textos cortos: los embeddings CLS permiten agrupar o comparar documentos mediante similitud coseno en aplicaciones de moderacion o deduplicacion.
- Recomendacion de contenido: comparando embeddings de consultas y elementos del catalogo se pueden construir sistemas de recomendacion ligeros en dispositivos empotrados.
- Deteccion de similitud entre consultas y FAQs: util para enrutar preguntas a respuestas predefinidas en asistentes locales.
- Filtrado previo en pipelines de recuperacion: como primera etapa de un sistema de busqueda hibrida, reduciendo el numero de candidatos antes de un reranker mas costoso.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| BGE-large (2 shards) | QCS6490 DragonWing | W8A16 | 372,8 MB | 224,7 ms (4,45 emb/s) | 0,9711 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecutarse en NPU Hexagon, no en GPU.
- GPU recomendadas: no aplica para esta variante QNN; para ejecutar el modelo base en GPU se requeriria el checkpoint original de BAAI/bge-large-en-v1.5.
- Cabe en consumer GPU: no aplica a esta variante; el checkpoint base (aproximadamente 335 M de parametros) cabe en cualquier GPU consumer con al menos 4 GB de VRAM.
- Opciones de despliegue: onnxruntime-qnn sobre dispositivos Qualcomm con NPU Hexagon (probado en QCS6490 DragonWing); para el modelo base, ONNX Runtime, Transformers o sentence-transformers.
- Latencia y throughput estimados: 224,7 ms y 4,45 embeddings/s en QCS6490 DragonWing con W8A16.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/bge-large-en-v1.5-QC | no disponible (base ~335 M) | 256 tokens | MIT | Hugging Face | Cuantizado W8A16 para NPU Hexagon |
| BAAI/bge-large-en-v1.5 | ~335 M | 512 tokens | MIT | Hugging Face | Modelo base en FP32, sin cuantizacion NPU |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 tokens | MIT | Hugging Face | Version mas pequena, menor calidad de embedding |
| intfloat/e5-large-v2 | ~335 M | 512 tokens | MIT | Hugging Face | Alternativa de embeddings en ingles |

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para textos en castellano u otros idiomas.
- La longitud de contexto se limita a 256 tokens, inferior a los 512 tokens del modelo base; los textos mas largos deben truncarse o dividirse.
- La cuantizacion W8A16 introduce una perdida de paridad de 0,9711 en similitud coseno frente a FP32, lo que puede afectar a tareas de recuperacion muy sensibles.
- El modelo esta empaquetado exclusivamente para onnxruntime-qnn y NPU Hexagon; no es portable a GPU o CPU sin convertir el modelo base.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero los embeddings pueden producir recuperaciones erroneas en dominios muy especializados.
- La licencia MIT se hereda de BAAI/bge-large-en-v1.5; se debe consultar el archivo NOTICE incluido en el repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/bge-large-en-v1.5-QC
- Modelo base: https://huggingface.co/BAAI/bge-large-en-v1.5/tree/d4aa6901d3a41ba39fb536a557fa166f842b0e09
- Repositorio de assets y proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
