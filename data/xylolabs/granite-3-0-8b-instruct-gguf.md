# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

Granite-3.0-8b-instruct-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo ibm-granite/granite-3.0-8b-instruct, publicada por Xylolabs. El modelo base lo desarrolla IBM y es un transformer decoder-only de 8.170.848.256 parámetros (aproximadamente 8,17 mil millones) orientado a generación de texto e instrucciones. Esta versión concreta no aporta pesos nuevos, sino una escalera de cuantizaciones calibradas con imatrix para su uso con llama.cpp, desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B con licencia Apache 2.0 en hardware de consumo, manteniendo una calidad medible frente a la referencia BF16. El autor publica métricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y un corpus held-out, lo que facilita elegir el nivel de cuantización en función del compromiso entre tamaño y fidelidad.

El modelo base Granite 3.0 está pensado para tareas conversacionales y de instrucciones, con soporte declarado de contexto de 32K en las configuraciones de hardware de la model card. Esta distribución GGUF está etiquetada como compatible con endpoints y con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0) |
| Parametros totales | 8.170.848.256 (8,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Tamano del repo | 53,9 GB |
| Modelo base | ibm-granite/granite-3.0-8b-instruct (commit 5af56291) |
| Calibracion | imatrix |

## Arquitectura y entrenamiento

Esta publicación no entrena un modelo nuevo: es una conversión y cuantización del modelo base ibm-granite/granite-3.0-8b-instruct. La arquitectura subyacente es un transformer decoder-only de 8,17B parámetros, del que la model card de esta distribución no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO. Esos datos corresponden al modelo original de IBM y no se reproducen aquí.

La innovación técnica de esta ficha está en el proceso de cuantización: el autor aplica calibración con imatrix (importance matrix) para generar la escalera de cuantizaciones, y publica una evaluación de fidelidad frente a la referencia BF16 en formato GGUF. Se reportan dos métricas: divergencia KL media y acuerdo top-1 de token, medidas sobre WikiText-2 y sobre un corpus de prosa held-out. Por ejemplo, Q4_K_M alcanza una KL de 0,031078 y un acuerdo top-1 del 93,16% en WikiText-2, mientras que Q8_0 baja a 0,001120 de KL y 98,54% de acuerdo top-1.

## Capacidades

- Generación de texto e instrucciones: el modelo base está afinado para seguir instrucciones y mantener conversaciones multi-turno.
- Conversacional: etiquetado como pipeline text-generation y con el tag conversational en la ficha de Hugging Face.
- Compatible con llama.cpp: todas las cuantizaciones se ejecutan con llama-cli y el resto de la cadena de herramientas de llama.cpp.
- Compatible con endpoints: la ficha incluye el tag endpoints_compatible.
- Contexto largo: la tabla de hardware de la model card indica soporte de 32K de contexto con las cuantizaciones Q8_0.
- Capacidades específicas del modelo base (código, matemáticas, tool calling, agentes, multilingüismo) no están documentadas en la información proporcionada; consultar la model card del modelo original de IBM.

## Casos de uso

- Despliegue local en estación de trabajo: usar Q4_K_M (4,94 GB) con llama.cpp para tener un asistente de instrucciones en una RTX 4090 o 3090 sin agotar los 24 GB de VRAM, reservando el resto para el contexto.
- Prototipado rápido en portátil: emplear Q2_K (3,10 GB) o Q3_K_M (4,00 GB) para pruebas de integración de pipelines conversacionales donde la fidelidad exacta no es crítica (KL de 0,305592 y 0,109187 respectivamente en WikiText-2).
- Servicio de generación de texto con máxima fidelidad: elegir Q8_0 (8,68 GB) en una H100 o RTX 6000 Ada para conservar un 98,54% de acuerdo top-1 frente a BF16, adecuado cuando se comparan salidas con la referencia.
- Evaluación de cuantizaciones: usar la escalera completa para medir el impacto de la cuantización en una tarea concreta antes de fijar un nivel en producción, apoyándose en las métricas KL y top-1 publicadas.
- Asistente conversacional autoalojado: integrar el GGUF en una aplicación de chat con llama.cpp o un servidor compatible con endpoints, aprovechando la licencia Apache 2.0 para uso comercial.
- Experimentación académica reproducible: el autor documenta el commit del modelo base (5af56291) y las métricas de fidelidad, lo que permite reproducir la comparación BF16 frente a cuantizado en WikiText-2.
- Inferencia en Apple Silicon: la model card cita Mac Studio M5 Max con 128 GB para ejecutar Q8_0 con 32K de contexto, útil para entornos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,305592 | 79,98% | 0,365238 | 73,28% |
| Q3_K_M | 4,00 GB | 0,109187 | 87,59% | 0,112910 | 84,87% |
| IQ4_XS | 4,43 GB | 0,043943 | 92,06% | 0,040426 | 90,65% |
| Q4_K_S | 4,69 GB | 0,036546 | 92,34% | 0,036182 | 90,89% |
| Q4_K_M | 4,94 GB | 0,031078 | 93,16% | 0,030345 | 91,63% |
| Q5_K_M | 5,80 GB | 0,011178 | 95,78% | 0,011061 | 94,98% |
| Q6_K | 6,71 GB | 0,003906 | 97,45% | 0,004314 | 96,75% |
| Q8_0 | 8,68 GB | 0,001120 | 98,54% | 0,001423 | 98,40% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,10 GB (Q2_K) y 8,68 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV para el contexto elegido.
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí, con Q8_0 en una RTX 4090 o 3090 (24 GB) según la tabla del autor; las cuantizaciones menores dejan margen adicional para contexto y otros procesos.
- Apple Silicon: Mac Studio M5 Max con 128 GB ejecutando Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli y herramientas asociadas); la ficha está etiquetada como endpoints_compatible. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-GGUF | 8,17B | 32K | GGUF (Q2_K–Q8_0) | Apache 2.0 | Cuantizaciones imatrix con métricas KL publicadas |
| ibm-granite/granite-3.0-8b-instruct | 8,17B | no disponible en esta ficha | safetensors (BF16) | Apache 2.0 | Modelo base original de IBM |
| Otras cuantizaciones GGUF de Granite 3.0 8B | 8,17B | variable | GGUF | Apache 2.0 | No se dispone de datos concretos en la información proporcionada |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación aportada, por lo que la comparación se limita al modelo base y a otras distribuciones GGUF del mismo modelo, sin datos numéricos de estas últimas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; dependen del modelo base de IBM.
- Riesgo de alucinación: no cuantificado en la model card; es un riesgo inherente a los modelos de lenguaje de 8B.
- Idiomas soportados: no disponibles en la ficha de esta distribución; hay que consultar la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los datos de entrenamiento originales.
- Fidelidad de cuantización: las cuantizaciones bajas degradan la calidad de forma apreciable; Q2_K baja al 79,98% de acuerdo top-1 en WikiText-2 (frente al 98,54% de Q8_0), por lo que no es recomendable para producción sensible a la fidelidad.
- Contexto: el valor de 32K aparece en la tabla de hardware para Q8_0; no se detalla si otras cuantizaciones mantienen el mismo contexto efectivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa de estas cuantizaciones.
- Fecha de creación declarada (2026-12-03): verificar la coherencia temporal antes de citar el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de llama.cpp: no incluida en la información proporcionada.
