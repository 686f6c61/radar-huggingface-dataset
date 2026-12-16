# Xylolabs/BGE-m3-ko-QC

## Resumen

BGE-m3-ko-QC es una versión cuantizada del modelo de embeddings densos BGE-m3-ko, publicada por Xylolabs para su ejecución en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN. El modelo base, dragonkue/BGE-m3-ko, es un encoder XLM-RoBERTa de 24 capas orientado a la generación de representaciones vectoriales densas para coreano y contextos multilingües, derivado de la familia BGE-M3.

El artefacto distribuye contextos binarios QNN compilados en precisión W8A16 y divididos en dos shards, con una longitud de secuencia fija de 256 tokens y una salida CLS de 1024 dimensiones. Su relevancia radica en que permite ejecutar un encoder de embeddings multilingüe en hardware Qualcomm Hexagon (por ejemplo, plataformas QCS6490 DragonWing) sin depender de GPU, lo que facilita despliegues en dispositivos de borde para búsqueda semántica, recuperación y clasificación.

El repositorio ocupa aproximadamente 0,9 GB y se publica bajo licencia Apache-2.0 heredada del modelo base. No es un modelo generativo: su pipeline es feature-extraction y su función es producir embeddings, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa de 24 capas (encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija de compilación) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | coreano (ko), ingles (en), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Contextos binarios QNN para ONNX Runtime QNN (no safetensors ni GGUF) |

Datos adicionales: dimension de embedding de 1024 (salida CLS), compilado en 2 shards, tamano del binario del encoder 372,8 MB, tamano total del repositorio 0,9 GB, libreria onnxruntime, modelo base dragonkue/BGE-m3-ko (revision 7074d66aa465).

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa de 24 capas que produce un vector denso de 1024 dimensiones a partir del token CLS. La variante QC no reentrena el modelo: toma los pesos de dragonkue/BGE-m3-ko y los compila para la NPU Hexagon de Qualcomm usando ONNX Runtime con el proveedor QNN, en precisión W8A16 y con una longitud de secuencia fija de 256 tokens. La compilación se reparte en dos shards de contexto QNN.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; estos datos corresponden al modelo original BGE-M3-ko y no se detallan en la información proporcionada. La innovación técnica destacable de esta versión es la compilación específica para Hexagon HTP (v68 en el caso medido) con cuantización W8A16, que mantiene una paridad de coseno de 0,9926 respecto al modelo de referencia.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para textos en coreano, inglés y multilingüe.
- Recuperación semántica y búsqueda vectorial (dense retrieval).
- Similitud semántica entre pares de textos y clustering.
- Clasificación de textos mediante representaciones vectoriales.
- Extracción de características (pipeline feature-extraction).
- Ejecución en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: el modelo genera embeddings de 1024 dimensiones con secuencia de 256 tokens, adecuado para indexar y consultar documentos cortos en hardware Qualcomm sin GPU.
- Recuperación aumentada (RAG) en coreano: al estar especializado en coreano y multilingüe, permite construir índices vectoriales para bases documentales en coreano con latencia de 227 ms por lote en QCS6490.
- Clasificación de textos en producción: los embeddings CLS pueden alimentar clasificadores ligeros para moderación, enrutamiento de tickets o etiquetado automático.
- Deduplicación y clustering de contenidos: la similitud coseno entre embeddings permite agrupar noticias, reseñas o consultas repetidas.
- Sistemas de recomendación basados en contenido: representar ítems y usuarios como vectores para recuperación por similitud.
- Detección de similitud entre consultas y respuestas FAQ: comparar la consulta del usuario con una base de preguntas frecuentes mediante embeddings.
- Despliegue en dispositivos IoT o embedded con NPU Hexagon: al compilarse en contextos QNN W8A16 de 372,8 MB, cabe en plataformas con memoria limitada.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256, 2 shards) | QCS6490 DragonWing | W8A16 | 372,8 MB | 227,06 ms (4,40 emb/s) | cos 0,9926 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible. Los únicos datos de rendimiento son los de latencia y paridad coseno indicados.

## Requisitos de hardware

- VRAM/RAM estimada: el binario del encoder ocupa 372,8 MB en W8A16; el repositorio completo ocupa 0,9 GB.
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 medido en QCS6490 DragonWing).
- No está pensado para GPU convencional: el formato son contextos binarios QNN, no safetensors ni GGUF.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` (paquetes `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`).
- Latencia medida: 227,06 ms por lote de secuencia 256 en QCS6490, equivalente a 4,40 embeddings por segundo.
- No cabe en GPU consumer en el sentido habitual porque el artefacto está compilado para QNN; para ejecución en GPU habría que usar el modelo base dragonkue/BGE-m3-ko en otro formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BGE-m3-ko-QC (este) | no disponible | 256 tokens | QNN (ONNX Runtime QNN) | Apache-2.0 | Hugging Face, para NPU Hexagon |
| dragonkue/BGE-m3-ko | no disponible | no disponible (modelo base) | safetensors (modelo base) | Apache-2.0 | Hugging Face |
| BGE-M3 (original) | no disponible | hasta 8192 tokens en el original | safetensors / ONNX | MIT (original) | Hugging Face |

La comparativa se limita al modelo base y a la familia BGE-M3; no se dispone de datos de benchmarks comparativos en la información proporcionada. La diferencia clave de la variante QC es el formato QNN y la compilación para Hexagon, con secuencia reducida a 256 tokens y cuantización W8A16.

## Limitaciones y advertencias

- Longitud de contexto fija de 256 tokens: textos más largos deben truncarse o dividirse, lo que puede degradar la calidad de los embeddings.
- Es un modelo de embeddings, no generativo: no produce texto ni responde preguntas directamente.
- La cuantización W8A16 introduce una pérdida de paridad (coseno 0,9926), aceptable pero no idéntica al modelo en precisión completa.
- El artefacto está compilado específicamente para NPU Qualcomm Hexagon; no es portable a GPU o CPU sin recompilar o usar el modelo base.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento de BGE-M3-ko, no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso NOTICE del modelo base.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se han publicado benchmarks estándar de calidad de recuperación (MTEB u otros) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/BGE-m3-ko-QC
- Modelo base: https://huggingface.co/dragonkue/BGE-m3-ko
- Revision del modelo base: https://huggingface.co/dragonkue/BGE-m3-ko/tree/7074d66aa465
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card, dentro del repositorio)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
