# Xylolabs/all-MiniLM-L6-v2-QC

## Resumen

all-MiniLM-L6-v2-QC es una versión cuantizada del codificador de frases sentence-transformers/all-MiniLM-L6-v2, publicada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un transformer MiniLM de 6 capas que genera embeddings de 384 dimensiones mediante mean pooling, con una longitud de secuencia fija de 256 tokens. Esta variante mantiene esa arquitectura y la empaqueta para ejecución en onnxruntime-qnn con cuantización W8A16.

El interés de esta ficha radica en que permite ejecutar un modelo de embeddings ampliamente utilizado en hardware móvil y de borde con aceleración NPU, algo relevante para aplicaciones de búsqueda semántica, RAG o clasificación en dispositivos con SoC Qualcomm. El binario ocupa 20,4 MB y, según el autor, alcanza 18,2 ms por inferencia (55,08 embeddings por segundo) en un QCS6490 DragonWing con Hexagon HTP v68 en modo burst.

La información disponible es limitada: el repositorio figura con 0 GB de tamaño y 0 descargas, y no se detallan los datos de entrenamiento ni el proceso de cuantización más allá de la precisión W8A16 declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM de 6 capas (encoder de frases) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (ONNX) |

## Arquitectura y entrenamiento

El modelo base, all-MiniLM-L6-v2, es un encoder transformer MiniLM de 6 capas que produce embeddings de 384 dimensiones mediante mean pooling sobre la salida del encoder. Esta variante QC conserva esa arquitectura y la compila como binarios de contexto QNN para la NPU Hexagon de Qualcomm, con cuantización W8A16 (pesos en 8 bits, activaciones en 16 bits) y una longitud de secuencia fija de 256 tokens.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens utilizados, ni sobre si hubo etapas de ajuste fino o destilación. Tampoco se documenta el procedimiento exacto de cuantización (calibración, método de cuantización de pesos y activaciones) más allá de la precisión declarada. La innovación principal de esta publicación es el empaquetado para ejecución en NPU Qualcomm mediante onnxruntime-qnn, no cambios en la arquitectura del modelo.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para tareas de similitud semántica y recuperación.
- Extracción de características (pipeline feature-extraction) sobre textos en inglés.
- Ejecución acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Longitud de secuencia fija de 256 tokens, adecuada para frases y párrafos cortos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente un encoder de embeddings.
- Soporte multilingüe no disponible: solo inglés.

## Casos de uso

- Búsqueda semántica en dispositivos móviles: el modelo genera embeddings de 384 dimensiones en 18,2 ms por inferencia en QCS6490, lo que permite indexar y consultar documentos localmente sin conexión a la nube.
- RAG en el borde: integrado en un pipeline de recuperación aumentada, el encoder vectoriza fragmentos de texto en la NPU del dispositivo para recuperar contexto antes de invocar a un LLM local o remoto.
- Deduplicación y agrupamiento de textos: los embeddings permiten calcular similitud coseno para detectar duplicados o agrupar noticias y tickets de soporte en inglés.
- Clasificación de intenciones en asistentes de voz: el encoder alimenta un clasificador ligero que categoriza consultas de usuario en tiempo real en hardware Qualcomm.
- Filtrado de contenido y moderación: comparación de embeddings contra un conjunto de referencias para detectar textos similares a patrones conocidos.
- Recomendación de contenido: vectorización de títulos y descripciones para sugerir artículos o productos similares en aplicaciones móviles con recursos limitados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| MiniLM-L6 (seq=256) | QCS6490 DragonWing | W8A16 | 20,4 MB | 18,2 ms (55,08 emb/s) | 0,9483 cos (EN 0,76 vs -0,02) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. El único dato de calidad es la similitud coseno de 0,9483 frente al modelo de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para NPU Hexagon. El binario ocupa 20,4 MB.
- GPU recomendadas: no aplica; el despliegue objetivo es la NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing).
- Cabe en hardware de borde: sí, en SoC Qualcomm compatibles con onnxruntime-qnn.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers y huggingface-hub, según el script run_minilm_qc.py incluido en el repositorio.
- Latencia y throughput estimados: 18,2 ms por inferencia y 55,08 embeddings por segundo en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/all-MiniLM-L6-v2-QC | no disponible | 256 tokens | 18,2 ms / 55,08 emb/s en QCS6490 (W8A16) | Apache-2.0 | Hugging Face (0 descargas) |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible | 256 tokens | no disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base ampliamente usado) |
| Otros encoders de frases cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Longitud de contexto fija de 256 tokens; textos más largos requieren truncado o fragmentación.
- Es un encoder de embeddings, no un modelo generativo: no puede responder preguntas ni generar texto.
- La cuantización W8A16 introduce una pérdida de paridad frente al modelo original (similitud coseno de 0,9483), lo que puede afectar a tareas sensibles a la precisión.
- Dependencia de hardware Qualcomm Hexagon y de onnxruntime-qnn; no es directamente ejecutable en GPU o CPU sin conversión.
- El repositorio figura con 0 GB de tamaño y 0 descargas, lo que sugiere que los binarios pueden no estar subidos o que el modelo es muy reciente; conviene verificar la disponibilidad real de los archivos.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar el archivo NOTICE para obligaciones de atribución.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero la calidad de los embeddings puede degradarse en dominios muy alejados de los datos de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/all-MiniLM-L6-v2-QC
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/all-MiniLM-L6-v2-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/all-MiniLM-L6-v2-QC/blob/main/NOTICE
