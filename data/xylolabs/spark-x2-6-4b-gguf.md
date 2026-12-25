# Xylolabs/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la version cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, publicada por Xylolabs para su uso con llama.cpp. El modelo base tiene 4.112.079.360 parametros (aproximadamente 4,1 mil millones) y esta orientado a generacion de texto conversacional. Esta version incluye cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0.

La relevancia de esta publicacion radica en que ofrece un rango amplio de cuantizaciones (18 variantes) con metricas de degradacion (divergencia KL y coincidencia top-1 respecto al BF16 de referencia) sobre WikiText-2 y prosa retenida, lo que permite elegir el compromiso tamano/precision con datos objetivos. Con cuantizaciones de entre 1,22 GB y 4,38 GB, el modelo puede desplegarse en GPUs de 8 GB o mas y en Apple Silicon con contexto de hasta 32K.

La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio acumula 22.544 descargas y el modelo pesa 38,9 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.112.079.360 (aprox. 4,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K (segun la model card, con Q8_0) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base XHToken/Spark-X2.6-4B en la informacion disponible: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica informacion tecnica disponible corresponde al proceso de cuantizacion: las variantes GGUF han sido calibradas con imatrix y se evaluan frente a una referencia BF16 en GGUF midiendo divergencia KL media y coincidencia top-1 en WikiText-2 y en prosa retenida. Los datos muestran que las cuantizaciones de 4 bits o mas mantienen una coincidencia top-1 superior al 80 %, mientras que las de 1 y 2 bits presentan degradaciones severas (coincidencia top-1 inferior al 5 % en IQ1_S e IQ1_M).

## Capacidades

- Generacion de texto conversacional (el tag "conversational" aparece en los metadatos del Hub).
- Compatible con endpoints (tag "endpoints_compatible").
- Ejecucion en llama.cpp y herramientas derivadas.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo o vision.
- No se dispone de informacion sobre capacidades multilingues ni sobre modos especiales (modo think, audio, etc.).

## Casos de uso

- Despliegue local en equipos de desarrollo: con la variante Q4_K_M (2,60 GB) o Q8_0 (4,38 GB) el modelo cabe en GPUs de 8 GB y en Macs Apple Silicon, permitiendo ejecutar generacion de texto conversacional sin conexion a servicios externos.
- Prototipado de chatbots: el tag "conversational" y el pipeline text-generation indican que el modelo base esta orientado a dialogos; las cuantizaciones de 4 bits permiten iterar rapidamente en local con una degradacion controlada (coincidencia top-1 del 81,93 % en WikiText-2 con Q4_K_M).
- Evaluacion de compromisos precision/tamano en experimentos: el conjunto de 18 cuantizaciones con metricas KL y top-1 publicadas sirve como banco de pruebas para estudiar el efecto de la cuantizacion en modelos de 4B.
- Integracion en entornos con memoria limitada: las variantes IQ2_S (1,55 GB) e IQ3_M (2,04 GB) permiten ejecutar el modelo en dispositivos con menos de 4 GB disponibles, aceptando una perdida de precision medible (top-1 del 51,99 % y 72,32 % respectivamente).
- Contexto largo en tareas de resumen o analisis de documentos: la model card indica soporte de hasta 32K de contexto con Q8_0, lo que permite procesar documentos extensos en una sola pasada en hardware de consumo.
- Uso comercial en productos derivados: la licencia Apache 2.0 permite incorporar el modelo a aplicaciones comerciales sin restricciones de atribucion mas alla de las estandar de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,22 GB | 9,633321 | 0,23 % | 9,182147 | 0,95 % |
| IQ1_M | 1,28 GB | 7,078987 | 4,04 % | 6,866544 | 4,06 % |
| IQ2_XXS | 1,39 GB | 5,546814 | 12,87 % | 3,360657 | 23,32 % |
| IQ2_XS | 1,49 GB | 3,553278 | 25,71 % | 1,871828 | 38,86 % |
| IQ2_S | 1,55 GB | 1,304266 | 51,99 % | 0,974922 | 55,00 % |
| IQ2_M | 1,56 GB | 1,554176 | 49,06 % | 0,932782 | 56,27 % |
| Q2_K | 1,79 GB | 1,283776 | 54,22 % | 0,666529 | 61,65 % |
| IQ3_XXS | 1,80 GB | 0,545303 | 68,29 % | 0,360488 | 72,59 % |
| IQ3_S | 1,98 GB | 0,422701 | 71,43 % | 0,269915 | 75,49 % |
| IQ3_M | 2,04 GB | 0,409944 | 72,32 % | 0,236469 | 77,39 % |
| Q3_K_M | 2,17 GB | 0,351744 | 74,03 % | 0,166171 | 80,69 % |
| IQ4_XS | 2,38 GB | 0,155348 | 82,22 % | 0,081670 | 86,33 % |
| Q4_K_S | 2,43 GB | 0,160067 | 82,23 % | 0,073105 | 87,01 % |
| IQ4_NL | 2,48 GB | 0,157363 | 82,08 % | 0,082217 | 86,13 % |
| Q4_K_M | 2,60 GB | 0,167080 | 81,93 % | 0,065449 | 87,63 % |
| Q5_K_M | 2,98 GB | 0,055326 | 89,72 % | 0,022816 | 92,47 % |
| Q6_K | 3,38 GB | 0,021935 | 93,67 % | 0,008554 | 95,48 % |
| Q8_0 | 4,38 GB | 0,005312 | 97,08 % | 0,001999 | 97,79 % |

## Requisitos de hardware

- VRAM estimada: entre 1,22 GB (IQ1_S) y 4,38 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto KV, que crece con la longitud de contexto (hasta 32K segun la model card).
- GPUs recomendadas: la model card afirma que el modelo cabe en GPUs de 8 GB o mas. Con Q8_0 (4,4 GB) y contexto de hasta 32K se necesita margen adicional para el KV cache. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: si, el modelo cabe en GPUs consumer de 8 GB o mas, y tambien en Apple Silicon Macs.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Xylolabs/Spark-X2.6-4B-GGUF:Q4_K_M`), y por extension cualquier runtime compatible con GGUF. La model card menciona tambien un "Model Zoo run guide" de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas de 4B en GGUF). La unica referencia disponible es el propio modelo base XHToken/Spark-X2.6-4B, del que esta publicacion es una cuantizacion.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Spark-X2.6-4B-GGUF (esta publicacion) | 4,1B | hasta 32K | Apache 2.0 | GGUF (18 cuantizaciones) |
| XHToken/Spark-X2.6-4B (modelo base) | 4,1B (mismos pesos) | no disponible | no disponible | no disponible |
| Alternativas de 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS) presentan una degradacion muy severa: coincidencia top-1 inferior al 26 % en WikiText-2. No son adecuadas para produccion.
- Incluso IQ2_S e IQ2_M rondan el 50-56 % de coincidencia top-1, lo que implica una perdida sustancial de fidelidad respecto al BF16.
- Para uso en produccion se recomienda Q4_K_M o superior (coincidencia top-1 superior al 81 %); Q5_K_M y Q6_K ofrecen un compromiso mas seguro (89-95 %).
- No hay informacion publicada sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base XHToken/Spark-X2.6-4B no tiene licencia indicada en esta ficha; conviene verificar la licencia del modelo base antes de usarlo comercialmente.
- El contexto de 32K solo se ha verificado con Q8_0 segun la model card; con cuantizaciones menores o contextos largos el comportamiento no esta documentado.
- No se han publicado benchmarks de calidad del modelo (solo metricas de fidelidad de cuantizacion), por lo que no se puede evaluar su rendimiento en tareas reales frente a otros modelos de 4B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
