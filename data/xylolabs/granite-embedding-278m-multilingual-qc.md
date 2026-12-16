# Xylolabs/granite-embedding-278m-multilingual-QC

## Resumen

`Xylolabs/granite-embedding-278m-multilingual-QC` es una compilación de binarios de contexto QNN (Qualcomm Neural Network) del modelo de embeddings `ibm-granite/granite-embedding-278m-multilingual`, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. No es un modelo nuevo: es una versión cuantizada y empaquetada para inferencia en hardware Qualcomm, manteniendo la licencia Apache-2.0 del modelo base.

El modelo base es un encoder XLM-RoBERTa multilingüe de 12 capas y 278 millones de parámetros que produce embeddings de 768 dimensiones mediante el token CLS, con una longitud de secuencia configurada de 256 tokens. Esta versión QC lo compila en precisión W8A16 y lo divide en 2 shards, con un tamaño binario conjunto de 126,9 MB.

Su relevancia radica en habilitar búsqueda semántica, RAG y recuperación de información directamente en dispositivos con NPU Qualcomm (por ejemplo, la plataforma DragonWing QCS6490), sin depender de GPU ni de la nube. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), 12 capas |
| Parametros totales | 278 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens (seq_len configurado en esta compilación) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (2 shards, 126,9 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder XLM-RoBERTa de 12 capas y 768 dimensiones de representación, entrenado originalmente por IBM para generar embeddings multilingües. Esta versión QC no modifica la arquitectura: recompila el modelo con cuantización W8A16 para el backend `onnxruntime-qnn`, orientado a la NPU Hexagon (HTP v68) de Qualcomm.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La cuantización W8A16 introduce una pérdida de fidelidad medible: la paridad reportada frente al modelo original es de similitud coseno 0,9213.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones (representación CLS) para tareas de recuperación semántica.
- Extracción de características (`feature-extraction`) orientada a búsqueda y similitud.
- Soporte multilingüe, con énfasis declarado en inglés y coreano.
- Ejecución en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- No incluye generación de texto, razonamiento, tool calling ni capacidades de agentes: es exclusivamente un encoder de embeddings.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en dispositivo: indexar y consultar documentos localmente en hardware con NPU Qualcomm, usando los 256 tokens de ventana para fragmentos de texto cortos y los embeddings de 768 dimensiones para calcular similitud coseno.
- RAG en el borde (edge RAG): generar embeddings de fragmentos y consultas en un dispositivo DragonWing sin conexión a la nube, reduciendo latencia y preservando privacidad de los datos.
- Clasificación y deduplicación de textos: comparar embeddings para agrupar documentos o detectar duplicados en pipelines locales, aprovechando el throughput de 13,93 embeddings por segundo medido en QCS6490.
- Filtrado de contenido en tiempo real: puntuar similitud entre entradas de usuario y listas de referencia en aplicaciones móviles o embebidas con NPU.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores y recuperar los más afines en el propio dispositivo.
- Búsqueda multilingüe en aplicaciones de consumo: cubrir consultas en inglés y coreano con un único encoder, útil en asistentes o bases de conocimiento locales.
- Prototipado de pipelines de recuperación: validar la calidad de recuperación con la paridad coseno de 0,9213 antes de desplegar en producción.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`, 2 shards) | QCS6490 DragonWing | W8A16 | 126,9 MB | 71,78 ms (13,93 emb/s) | cos 0,9213 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing); no está pensado para GPU convencional.
- Tamaño en disco: 126,9 MB en 2 shards QNN, dentro de un repositorio de 0,5 GB.
- No requiere VRAM de GPU; la inferencia se ejecuta en la NPU del SoC.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers` y `huggingface-hub`.
- Latencia medida: 71,78 ms por lote de inferencia con `seq=256`, equivalente a 13,93 embeddings por segundo.
- No se dispone de datos de consumo de memoria RAM ni de requisitos de otros SoC Qualcomm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-278m-multilingual-QC | 278 M | 256 tokens | QNN / ONNX (W8A16) | Apache-2.0 | Hugging Face |
| ibm-granite/granite-embedding-278m-multilingual | 278 M | No disponible | Safetensors (modelo base) | Apache-2.0 | Hugging Face |
| Otros encoders multilingües de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría (encoders multilingües de ~278 M) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el formato de despliegue (QNN para NPU Qualcomm) y la cuantización W8A16, con una paridad coseno de 0,9213.

## Limitaciones y advertencias

- La cuantización W8A16 degrada la fidelidad de los embeddings: la similitud coseno frente al modelo original es 0,9213, lo que puede afectar a tareas sensibles a la precisión.
- La ventana de contexto está fijada en 256 tokens en esta compilación; textos más largos deben fragmentarse.
- El modelo está restringido a hardware Qualcomm Hexagon con `onnxruntime-qnn`; no es portable a GPU o CPU sin recompilación.
- No es un modelo generativo: no sirve para chat, razonamiento ni tool calling.
- Los idiomas declarados son inglés, coreano y multilingüe; el rendimiento en otras lenguas no está verificado en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de recuperaciones erróneas por la pérdida de paridad de la cuantización.
- No se han publicado datos de sesgos del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-278m-multilingual-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio del modelo)
