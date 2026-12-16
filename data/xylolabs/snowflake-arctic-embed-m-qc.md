# Xylolabs/snowflake-arctic-embed-m-QC

## Resumen

Xylolabs/snowflake-arctic-embed-m-QC es una compilación cuantizada en formato QNN context binary del modelo de embeddings de recuperación densa Snowflake/snowflake-arctic-embed-m, optimizada para ejecutarse en la NPU Hexagon de Qualcomm. Se trata de un encoder BERT de 12 capas en inglés que produce vectores de 768 dimensiones (representación CLS) con una longitud de secuencia de 256 tokens, compilado en precisión W8A16 para el backend onnxruntime-qnn.

El modelo resuelve el problema de ejecutar búsqueda semántica y recuperación de información en dispositivos con aceleradores Qualcomm (por ejemplo, plataformas DragonWing como la QCS6490 con Hexagon HTP v68), donde no es viable cargar el modelo original en FP32. Al estar cuantizado a W8A16 y empaquetado como binarios de contexto QNN, reduce el peso a unos 126,6 MB y permite inferencia en el NPU con una latencia medida de 70,59 ms por secuencia de 256 tokens (14,17 embeddings por segundo) y una paridad coseno de 0,9875 frente al modelo de referencia.

Es relevante ahora porque la recuperación aumentada por generación (RAG) y la búsqueda semántica embebida en dispositivos (edge) requieren encoders ligeros y acelerados por hardware. Este artefacto es un proyecto comunitario independiente, no afiliado a Qualcomm, y hereda la licencia Apache-2.0 del modelo base de Snowflake.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 12 capas (encoder transformer), representacion CLS de 768 dimensiones |
| Parametros totales | no disponible (el repo ocupa 0,2 GB; el binario W8A16 del encoder mide 126,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en QNN context binary |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (Qualcomm Hexagon), ejecutables con onnxruntime-qnn; libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo base Snowflake/snowflake-arctic-embed-m es un encoder BERT de 12 capas orientado a recuperacion densa en ingles, que genera un vector de 768 dimensiones a partir del token CLS con una ventana de 256 tokens. Esta version QC no reentrena el modelo: toma los pesos del checkpoint `fc74610d1846` de Snowflake y los compila a binarios de contexto QNN en precision W8A16 para el Hexagon NPU de Qualcomm.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si hubo fases de ajuste con datos de recuperacion o destilacion. La innovacion tecnica destacable de este artefacto es la compilacion a QNN con cuantizacion W8A16, que permite ejecutar el encoder en el Hexagon HTP v68 en modo `burst` manteniendo una paridad coseno de 0,9875 respecto al modelo original.

## Capacidades

- Generacion de embeddings de texto en ingles para recuperacion densa (feature-extraction).
- Representacion vectorial de 768 dimensiones por secuencia, utilizable para similitud coseno y busqueda semantica.
- Ventana de contexto de 256 tokens por documento o consulta.
- Ejecucion acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es exclusivamente un encoder de embeddings.
- No dispone de tool calling, function calling ni capacidades de agente.
- Soporte multilingue limitado al ingles.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en dispositivos edge: el encoder se ejecuta en la NPU Hexagon de plataformas Qualcomm (por ejemplo, QCS6490) para indexar y consultar documentos localmente sin depender de la nube, con 14,17 embeddings por segundo.
- RAG embebido en aplicaciones moviles o IoT: generacion de embeddings de fragmentos de hasta 256 tokens para alimentar un indice vectorial local y recuperar contexto antes de invocar a un LLM.
- Deduplicacion y agrupacion de documentos: calculo de similitud coseno entre embeddings de 768 dimensiones para detectar textos duplicados o casi duplicados en pipelines de datos en ingles.
- Clasificacion y enrutamiento de consultas: uso del vector CLS como caracteristica para clasificadores ligeros que dirigen peticiones a distintos servicios o categorias.
- Filtrado previo en motores de busqueda: reordenacion (reranking) aproximada de candidatos recuperados por un indice lexico, aprovechando la baja latencia de 70,59 ms por secuencia en el NPU.
- Deteccion de similitud en sistemas de recomendacion de contenido: comparacion de embeddings de titulos y descripciones en ingles para sugerir articulos o productos relacionados.
- Monitorizacion de calidad de datos: generacion masiva de embeddings en lotes para analizar la coherencia semantica de corpus en ingles.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
| --- | --- | --- | ---: | --- | ---: |
| Encoder (`seq=256`) | QCS6490 DragonWing | W8A16 | 126,6 MB | 70,59 ms (14,17 emb/s) | cos 0,9875 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) para este artefacto cuantizado. El autor remite a BENCHMARKS.md para el desglose completo de precisiones y detalles.

## Requisitos de hardware

- VRAM/RAM estimada: el binario del encoder W8A16 ocupa 126,6 MB; el repositorio completo ocupa 0,2 GB.
- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing), con soporte para binarios de contexto QNN.
- No esta disenado para GPU convencionales (A100, H100, RTX 4090); requiere el backend onnxruntime-qnn y hardware Qualcomm compatible.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers y huggingface-hub. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 70,59 ms por secuencia de 256 tokens y 14,17 embeddings por segundo en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/snowflake-arctic-embed-m-QC | no disponible (binario 126,6 MB) | 256 tokens | 70,59 ms/seq en QCS6490; cos 0,9875 | Apache-2.0 | Hugging Face, onnxruntime-qnn |
| Snowflake/snowflake-arctic-embed-m | no disponible | 512 tokens (modelo base) | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otros encoders BERT en ingles | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables para establecer una comparativa cuantitativa mas alla de la paridad coseno reportada frente al modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para recuperacion multilingue.
- Ventana de contexto limitada a 256 tokens, inferior a la del modelo base, lo que puede truncar documentos largos.
- La cuantizacion W8A16 introduce una perdida de paridad (cos 0,9875) respecto al modelo original; en aplicaciones sensibles a la precision conviene validar el impacto.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero los embeddings pueden producir recuperaciones erroneas en dominios muy especializados.
- Requiere hardware Qualcomm Hexagon compatible y el runtime onnxruntime-qnn; no es portable a GPU o CPU convencionales sin reconversion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base, con restricciones de atribucion segun el archivo NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/snowflake-arctic-embed-m-QC
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m
- Checkpoint base referenciado: https://huggingface.co/Snowflake/snowflake-arctic-embed-m/tree/fc74610d1846
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/snowflake-arctic-embed-m-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/snowflake-arctic-embed-m-QC/blob/main/NOTICE
