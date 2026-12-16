# Xylolabs/KURE-v1-QC

## Resumen

KURE-v1-QC es una compilación cuantizada del modelo de embeddings densos nlpai-lab/KURE-v1, distribuida por Xylolabs como context binaries de QNN para la NPU Hexagon de Qualcomm. Se trata de un encoder XLM-RoBERTa de 24 capas orientado a feature extraction, con una longitud de secuencia fija de 256 tokens y una salida de embedding de 1024 dimensiones obtenida del token CLS. El modelo base está pensado para coreano y multilingüe, y esta variante mantiene esa orientación.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: pesos cuantizados en W8A16 compilados en dos shards para ejecutarse sobre Hexagon HTP v68 mediante onnxruntime-qnn. El repositorio ocupa 0,9 GB y el binario del encoder pesa 372,8 MB.

Su interés práctico es permitir inferencia de embeddings en hardware de borde con NPU Qualcomm, con una latencia medida de 227,51 ms por lote de 256 tokens (4,40 embeddings por segundo) en un QCS6490 DragonWing, manteniendo una paridad de coseno de 0,9934 frente al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa encoder, 24 capas, salida CLS de 1024 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Coreano (ko), ingles (en), multilingue |
| Licencia | MIT |
| Formato de pesos | Context binaries QNN para onnxruntime-qnn (ONNX), 2 shards, 372,8 MB |

## Arquitectura y entrenamiento

El modelo subyacente es nlpai-lab/KURE-v1, un encoder XLM-RoBERTa de 24 capas que produce embeddings densos de 1024 dimensiones a partir del token CLS, con una ventana de 256 tokens. La variante KURE-v1-QC no aporta entrenamiento adicional: es una conversión del checkpoint `713cb98d2021` a context binaries de QNN para la NPU Hexagon de Qualcomm, compilada en precisión W8A16 y dividida en dos shards.

La innovación técnica de esta distribución es el propio pipeline de cuantización y compilación para Hexagon HTP v68, que permite ejecutar el encoder en modo `burst` sobre onnxruntime-qnn. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados, ni si se aplicaron técnicas de ajuste como RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Extracción de características y generación de embeddings densos de 1024 dimensiones (pipeline `feature-extraction`).
- Codificación de texto en coreano, inglés y otros idiomas multilingües heredados del modelo base XLM-RoBERTa.
- Ejecución en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con soporte de modo `burst`.
- Ventana de contexto fija de 256 tokens, adecuada para frases, párrafos cortos y documentos fragmentados.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: el modelo genera embeddings de 1024 dimensiones en la NPU Hexagon de un QCS6490, lo que permite indexar y recuperar documentos localmente sin depender de la nube, con 4,40 embeddings por segundo.
- Clasificación de texto en coreano e inglés: los embeddings CLS pueden alimentar un clasificador ligero para moderación de contenido, enrutamiento de tickets o etiquetado de documentos en aplicaciones embebidas.
- Deduplicación y agrupación de documentos: la similitud coseno entre embeddings permite detectar duplicados o agrupar noticias y registros en pipelines locales con latencia de 227,51 ms por lote.
- Recuperación aumentada en asistentes locales: integrar el encoder en un sistema RAG sobre hardware Qualcomm para recuperar fragmentos relevantes de una base documental antes de pasarlos a un modelo generativo.
- Filtrado previo en pipelines de datos: calcular embeddings en el borde para descartar o priorizar muestras antes de enviarlas a un servidor, reduciendo el ancho de banda consumido.
- Sistemas de recomendación basados en contenido: representar ítems textuales (títulos, descripciones) como vectores y calcular recomendaciones por similitud en tiempo real sobre el dispositivo.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`, 2 shards) | QCS6490 DragonWing | W8A16 | 372,8 MB | 227,51 ms (4,40 emb/s) | cos 0,9934 |

Los datos proceden de la model card y se midieron en modo `burst` sobre Hexagon HTP v68. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, probado en QCS6490 DragonWing.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el binario del encoder ocupa 372,8 MB y el repositorio completo 0,9 GB.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU Qualcomm, no para GPU NVIDIA o AMD.
- Cabe en hardware de borde Qualcomm (QCS6490 y plataformas compatibles con HTP v68); no está pensado para GPU de consumo.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn, junto con numpy, tokenizers y huggingface-hub. El script de ejemplo incluido es `run_bge_m3_qc.py --bench --iters 30`.
- Latencia y throughput medidos: 227,51 ms por lote de 256 tokens, equivalente a 4,40 embeddings por segundo en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KURE-v1-QC | no disponible | 256 tokens | 227,51 ms/lote en QCS6490, cos 0,9934 | MIT | Hugging Face, ONNX/QNN |
| nlpai-lab/KURE-v1 | no disponible | 256 tokens | no disponible | MIT | Hugging Face |
| XLM-RoBERTa base (referencia de arquitectura) | no disponible | 512 tokens | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y a la arquitectura de referencia; no se dispone de datos de rendimiento de los alternativas en la información proporcionada.

## Limitaciones y advertencias

- La ventana de contexto está fija en 256 tokens; textos más largos deben fragmentarse antes de la codificación.
- El artefacto está compilado específicamente para Hexagon HTP v68 y onnxruntime-qnn; no es portable a GPU ni a CPU sin reconversión.
- La paridad de coseno de 0,9934 implica una pérdida mínima pero no nula respecto al modelo original en precisión completa.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación no aplica directamente al ser un encoder de embeddings, pero los embeddings pueden reflejar sesgos del corpus de entrenamiento del modelo base.
- La licencia MIT permite uso comercial, siempre que se respete el aviso de NOTICE y las marcas registradas de Qualcomm.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm Incorporated.
- No se dispone de información sobre el dataset de entrenamiento ni sobre evaluaciones en tareas downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KURE-v1-QC
- Modelo base: https://huggingface.co/nlpai-lab/KURE-v1/tree/713cb98d2021
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio del modelo)
- Aviso legal: NOTICE (referenciado en la model card, dentro del repositorio del modelo)
