# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Xylolabs/Llama-3.2-3B-GGUF es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo base meta-llama/Llama-3.2-3B, publicado por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una distribucion de pesos cuantizados que abarca desde Q2_K hasta Q8_0, pensada para facilitar el despliegue del modelo de 3.212.749.888 parametros en hardware de consumo y estaciones de trabajo.

El modelo base Llama 3.2 3B es un transformer denso de Meta con 3.200 millones de parametros, disenado para generacion de texto y casos de uso ligeros. Esta version GGUF incorpora calibracion imatrix para mejorar la fidelidad de las cuantizaciones de baja precision, con evaluacion de divergencia KL frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

La relevancia de esta publicacion radica en su enfoque empirico: cada nivel de cuantizacion incluye metricas de KL y acuerdo top-1, lo que permite elegir el compromiso entre tamano y calidad con datos concretos. El repositorio ocupa 31,0 GB e incluye todos los niveles de cuantizacion, lo que lo convierte en una opcion practica para quien necesite desplegar Llama 3.2 3B en entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de Meta con 3.212.749.888 parametros. Esta publicacion no entrena el modelo: aplica cuantizacion GGUF con calibracion imatrix sobre el checkpoint `13afe512` de meta-llama/Llama-3.2-3B. La calibracion imatrix utiliza estadisticas de activacion para ponderar la cuantizacion, lo que mejora la fidelidad en niveles de baja precision respecto a la cuantizacion sin calibrar.

La model card no proporciona detalles sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion debe consultarse en la model card original de Meta. La innovacion tecnica destacable de esta publicacion es la evaluacion sistematica de cada nivel de cuantizacion mediante divergencia KL media y acuerdo top-1 frente a la referencia BF16, sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida de calidad de forma objetiva.

## Capacidades

- Generacion de texto: el modelo base es un modelo de lenguaje autoregresivo para generacion de texto general.
- Razonamiento y matematicas: capacidades propias del modelo base Llama 3.2 3B (no detalladas en esta model card).
- Codigo: capacidades propias del modelo base (no detalladas en esta model card).
- Tool calling / function calling: no documentado en esta model card; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no documentadas; esta publicacion es solo texto.

## Casos de uso

- Despliegue en GPU de consumo: con Q4_K_M (2,02 GB) el modelo cabe en GPUs con 8 GB o menos de VRAM, permitiendo generacion de texto local en equipos de gama media.
- Prototipado rapido en portatiles: Q2_K (1,36 GB) o Q3_K_M (1,69 GB) permiten ejecutar el modelo en CPU o GPUs integradas para pruebas de concepto y demos.
- Inferencia de alta fidelidad en estaciones de trabajo: Q8_0 (3,42 GB) con contexto de 32K en RTX 4090, RTX 5090 o H100, segun la tabla de hardware de la model card, para tareas que requieren maxima calidad.
- Generacion de texto por lotes en servidores: el formato GGUF con llama.cpp permite servir el modelo con bajo consumo de memoria en pipelines de generacion masiva.
- Aplicaciones de escritorio y edge: la escalera de cuantizaciones permite empaquetar el modelo en aplicaciones locales con requisitos de memoria ajustados.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar el nivel de cuantizacion optimo para un presupuesto de memoria dado en investigacion aplicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,345659 | 73,42% | 0,450136 | 67,64% |
| Q3_K_M | 1,69 GB | 0,070606 | 87,19% | 0,077884 | 85,46% |
| IQ4_XS | 1,83 GB | 0,031852 | 91,07% | 0,035228 | 90,12% |
| Q4_K_S | 1,93 GB | 0,027127 | 92,01% | 0,030037 | 90,61% |
| Q4_K_M | 2,02 GB | 0,024528 | 92,65% | 0,025705 | 91,30% |
| Q5_K_M | 2,32 GB | 0,009271 | 95,47% | 0,009340 | 94,67% |
| Q6_K | 2,64 GB | 0,004323 | 96,89% | 0,004459 | 96,25% |
| Q8_0 | 3,42 GB | 0,000677 | 98,68% | 0,000849 | 98,21% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,5 GB (Q2_K) hasta aproximadamente 3,5 GB (Q8_0) solo para pesos; anadir memoria para el contexto KV segun la longitud de contexto utilizada.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si; Q4_K_M (2,02 GB) y Q5_K_M (2,32 GB) son adecuados para GPUs de 8-12 GB; Q8_0 (3,42 GB) cabe en GPUs de 8 GB o mas con contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato, herramientas que consumen GGUF como Ollama o interfaces basadas en llama.cpp. La model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ejemplo de ejecucion de la model card: `llama-cli -hf Xylolabs/Llama-3.2-3B-GGUF:Q4_K_M`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-GGUF | 3.212.749.888 | 32K | GGUF (Q2_K a Q8_0) | llama3.2 | Cuantizaciones imatrix con metricas KL publicadas |
| meta-llama/Llama-3.2-3B | 3.212.749.888 | 32K (segun model card del base) | safetensors | llama3.2 | Modelo base original de Meta |
| Otras cuantizaciones GGUF de Llama-3.2-3B | 3.212.749.888 | 32K | GGUF | llama3.2 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de tareas para comparar con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta model card; heredados del modelo base Llama 3.2 3B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado en esta publicacion.
- Limitaciones de contexto o idioma: la lista de idiomas no esta disponible; el contexto maximo documentado es 32K.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y de redistribucion; debe revisarse antes de uso en produccion.
- Caveat de cuantizacion: las cuantizaciones de baja precision (Q2_K, Q3_K_M) muestran una degradacion notable (top-1 de 73,42% y 87,19% en WikiText-2); para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene muy pocas descargas (13) y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- No se han publicado benchmarks de tareas estandar, por lo que el rendimiento real en MMLU, HumanEval o GSM8K no esta verificado en esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
