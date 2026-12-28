# Xylolabs/Llama-3.2-3B-Instruct-GGUF

## Resumen

Llama-3.2-3B-Instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo base es un transformer denso de 3.212.749.888 parametros (~3,2 mil millones) afinado para instrucciones y conversacion, desarrollado por Meta dentro de la familia Llama 3.2. Resuelve el problema de ejecutar un modelo instructivo de calidad en hardware modesto, ofreciendo desde variantes de ~0,87 GB hasta 3,42 GB.

La relevancia de esta publicacion radica en que las cuantizaciones estan calibradas con una matriz de importancia (imatrix), lo que mejora la fidelidad frente a cuantizaciones genericas en rangos bajos (IQ1 a Q4). El autor publica metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y texto reservado, permitiendo evaluar el compromiso tamano/calidad de forma cuantitativa.

El repositorio tiene 29,9 GB y 32.294 descargas, con pipeline de text-generation, etiquetas llama.cpp, quantized, imatrix y conversational, y es compatible con endpoints. La licencia es la Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (autoregresivo, familia Llama 3.2) |
| Parametros totales | 3.212.749.888 (~3,2 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K indicado en la model card para Q8_0; longitud oficial del modelo base no detallada en la informacion disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q2_K, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (todos GGUF calibrados con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del checkpoint meta-llama/Llama-3.2-3B-Instruct (revision `0cb88a4f`), afinado por Meta para instrucciones. Xylolabs no ha reentrenado el modelo: ha convertido los pesos a GGUF y los ha cuantizado. La innovacion tecnica principal de esta publicacion es el uso de una matriz de importancia (importancia de pesos derivada de calibracion) para guiar la cuantizacion, lo que reduce la divergencia respecto al modelo original en cuantizaciones de baja precision.

Los datos de entrenamiento (numero de tokens, composicion del corpus, si hubo RLHF/DPO) corresponden al modelo base de Meta y no se detallan en la informacion proporcionada. El modelo incluye tags de llama.cpp, quantized e imatrix; la model card menciona unicamente el proceso de conversion y cuantizacion y una actualizacion del 2026-12-27 en la que se sustituyo Q2_K por una version con menor divergencia KL media (de 0,4082 a 0,2006).

## Capacidades

- Generacion de texto autoregresiva orientada a instrucciones y conversacion (tag conversational).
- Razonamiento de proposito general y tareas de lenguaje natural del modelo base Llama-3.2-3B-Instruct.
- Soporte en llama.cpp, lo que habilita integracion en aplicaciones locales y endpoints compatibles.
- Multiples niveles de cuantizacion que permiten ajustar calidad frente a huella de memoria.
- Capacidades de tool calling, agentes, codigo, matematicas, vision o modo de razonamiento (etiquetas think) del modelo base: no confirmadas de forma explicita en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatil o equipo de escritorio: con la variante Q4_K_M (~2,02 GB) el modelo cabe en GPUs de consumo y permite asistentes conversacionales sin conexion.
- Prototipado rapido de chatbots: la variante IQ1_M (~0,92 GB) ofrece un punto de partida para pruebas de integracion en entornos con recursos muy limitados.
- Pipelines de generacion en CPU: al estar en formato GGUF, se ejecuta con llama.cpp en servidores sin GPU para tareas de generacion por lotes.
- Despliegue en contenedores de bajo coste: la variante Q8_0 (3,42 GB) cabe en una GPU de 12 GB con contexto de 32K, segun la model card.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 permiten a un investigador medir el compromiso precision/tamano antes de desplegar.
- Aplicaciones de asistente integrado en herramientas de desarrollador: el modelo puede servir como backend de texto en complementos locales compatibles con endpoints.
- Sistemas de resumen o reescritura sobre documentos de longitud moderada: la ventana de contexto disponible (segun la model card, hasta 32K en Q8_0) permite procesar entradas extensas.

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL media y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y en texto reservado (held-out), por cuantizacion:

| Cuantizacion | Tamano | KL WikiText-2 | top-1 WikiText-2 | KL held-out | top-1 held-out |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 0,87 GB | 2,506769 | 34,17% | 3,022378 | 23,54% |
| IQ1_M | 0,92 GB | 1,566647 | 48,55% | 2,053456 | 36,45% |
| IQ2_XXS | 1,02 GB | 0,850036 | 60,91% | 1,262626 | 49,00% |
| IQ2_XS | 1,10 GB | 0,559438 | 67,37% | 0,839047 | 58,93% |
| IQ2_S | 1,15 GB | 0,428586 | 70,57% | 0,611968 | 64,08% |
| IQ2_M | 1,23 GB | 0,336567 | 74,09% | 0,448477 | 68,84% |
| IQ3_XXS | 1,35 GB | 0,171614 | 81,09% | 0,267422 | 75,87% |
| Q2_K | 1,36 GB | 0,158182 | 81,64% | 0,242965 | 76,89% |
| IQ3_S | 1,54 GB | 0,102076 | 85,58% | 0,162659 | 81,03% |
| IQ3_M | 1,60 GB | 0,072011 | 87,55% | 0,109943 | 84,41% |
| Q3_K_M | 1,69 GB | 0,059207 | 88,29% | 0,090798 | 84,63% |
| IQ4_XS | 1,83 GB | 0,026521 | 91,81% | 0,041784 | 89,55% |
| IQ4_NL | 1,92 GB | 0,025938 | 91,86% | 0,040365 | 89,72% |
| Q4_K_S | 1,93 GB | 0,022471 | 92,53% | 0,033763 | 90,36% |
| Q4_K_M | 2,02 GB | 0,020474 | 92,72% | 0,031131 | 90,67% |
| Q5_K_M | 2,32 GB | 0,007542 | 95,61% | 0,012022 | 94,28% |
| Q6_K | 2,64 GB | 0,003542 | 97,02% | 0,005878 | 95,75% |
| Q8_0 | 3,42 GB | 0,000587 | 98,68% | 0,001137 | 98,23% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- Huella de pesos segun cuantizacion: de 0,87 GB (IQ1_S) a 3,42 GB (Q8_0), tal como figura en la model card.
- Q8_0 cabe en una GPU de 12 GB con contexto de 32K, segun la model card.
- Cabe en GPU de consumo: las variantes hasta Q8_0 (~3,42 GB de pesos) dejan margen en tarjetas consumer con 8-12 GB o superiores; las variantes Q4_K_M (~2,02 GB) son adecuadas para tarjetas de 6-8 GB.
- Despliegue recomendado con llama.cpp (`llama-cli -hf Xylolabs/Llama-3.2-3B-Instruct-GGUF:Q4_K_M`); tambien compatible con endpoints y el ecosistema llama.cpp/Ollama por formato GGUF.
- Latencia y throughput concretos: no disponibles en la informacion proporcionada; dependen de la cuantizacion elegida y del hardware.
- En CPU, las cuantizaciones mas pequenas (IQ1-IQ2) reducen el requisito de memoria y permiten inferencia sin GPU, a costa de una mayor divergencia KL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-GGUF (esta ficha) | 3,2 B | 32K indicado (model card) | Metricas KL/top-1 frente a BF16; mayor fidelidad al aumentar la cuantizacion | Llama 3.2 Community License | Hugging Face, 32.294 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | No detallado aqui | Referencia BF16 para las metricas KL | Llama 3.2 Community License | Hugging Face (modelo oficial) |
| Otras cuantizaciones GGUF de Llama-3.2-3B-Instruct | 3,2 B | No detallado | No disponible | Llama 3.2 Community License | No disponible en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria (por ejemplo, otros modelos de ~3 B). La comparativa se limita al modelo base y a variantes de cuantizacion del mismo.

## Limitaciones y advertencias

- Al ser una cuantizacion, la calidad decrece de forma marcada en los rangos bajos: IQ1_S presenta top-1 del 34,17% en WikiText-2, muy lejos de la referencia BF16, frente al 98,68% de Q8_0.
- Riesgo de alucinacion propio de un modelo de ~3 B, mayor que en modelos de mayor tamano; la cuantizacion puede amplificarlo en rangos bajos.
- Idiomas soportados no confirmados en esta ficha; el modelo base de Meta esta orientado a ingles y multilingue de forma limitada, pero no se detalla en la informacion disponible.
- Restricciones de licencia: Llama 3.2 Community License, sujeta a la Politica de Uso Aceptable incluida en `USE_POLICY.md`; es necesario revisar los terminos antes de uso comercial.
- Cambio de archivo reciente: el 2026-12-27 se sustituyo Q2_K por una version con menor divergencia KL (0,4082 a 0,2006); las descargas anteriores pueden contener la version antigua.
- La model card no detalla el contexto maximo oficial del modelo base; el dato de 32K se refiere al ajuste en GPU de 12 GB con Q8_0.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada, por lo que no se puede verificar el rendimiento en tareas especificas.
- La ficha se basa en datos de la model card del autor y metadatos del Hub; no se ha verificado el modelo base de Meta en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Matriz de importancia: ./Llama-3.2-3B-Instruct-imat.imatrix
- Benchmarks del autor: ./BENCHMARKS.md
- Licencia: ./LICENSE.txt
- Politica de uso aceptable: ./USE_POLICY.md
- Aviso de conversion: ./NOTICE
