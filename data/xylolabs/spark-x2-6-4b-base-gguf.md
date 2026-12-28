# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen
Spark-X2.6-4B-Base-GGUF es la colección de cuantizaciones en formato GGUF del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo base cuenta con 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) y está orientado a generación de texto conversacional.

El repositorio ofrece versiones cuantizadas calibradas con matriz de importancia (imatrix) desde IQ1_S (1,22 GB) hasta Q8_0 (4,38 GB), lo que permite desplegar el modelo en hardware muy limitado, incluidos equipos de consumo, manteniendo un control explícito del compromiso entre tamaño y fidelidad respecto a la referencia BF16. La licencia es Apache 2.0, lo que facilita el uso comercial y la integración en productos.

Su relevancia actual radica en la disponibilidad de cuantizaciones de baja precisión (Q2 a Q4) con métricas de fidelidad publicadas (KL y top-1 contra referencia BF16 en WikiText-2 y prosa reservada), algo poco habitual en modelos de este tamaño y que permite elegir la cuantización según presupuesto de VRAM con datos objetivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.112.079.360 (aprox. 4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (el autor indica que Q8_0 cabe en GPU de 8 GB con contexto de 32K) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); matriz de importancia .imatrix incluida |

## Arquitectura y entrenamiento
La model card del repositorio GGUF no describe la arquitectura del modelo base XHToken/Spark-X2.6-4B-Base ni sus datos de entrenamiento, número de tokens, composición del dataset o técnicas de alineación (RLHF/DPO). Tampoco se documentan innovaciones técnicas del modelo base.

La contribución de Xylolabs es la cuantización del modelo base (commit `ec7af5e1`) mediante cuantizadores de llama.cpp calibrados con una matriz de importancia (imatrix) propia, disponible como `Spark-X2.6-4B-Base-imat.imatrix`. Las cuantizaciones abarcan desde IQ1_S hasta Q8_0, con tamaños de 1,22 GB a 4,38 GB, y se publica curvatura de fidelidad (KL medio y acuerdo top-1) frente al GGUF BF16 de referencia sobre WikiText-2 y prosa reservada. El pipeline es text-generation y el modelo está etiquetado como conversacional y compatible con endpoints.

## Capacidades
- Generación de texto en formato conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Ejecución local con llama.cpp, incluida la carga directa desde el Hub con `llama-cli -hf Xylolabs/Spark-X2.6-4B-Base-GGUF:Q4_K_M`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingüe: no disponible (no se listan idiomas).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Visión, audio o modo "thinking": no disponible.

## Casos de uso
- Inferencia local en equipos de consumo: cargar Q3_K_M (2,17 GB) o Q4_K_M (2,60 GB) con llama.cpp en una GPU de 6-8 GB o en CPU con suficiente RAM; es el escenario natural para un modelo de 4,1B cuantizado.
- Prototipado rápido de chatbots: usar la cuantización Q4_K_M vía `llama-cli` o el servidor de llama.cpp para conversaciones multi-turno; la etiqueta `conversational` y la licencia Apache 2.0 lo hacen adecuado para demos y pruebas de concepto.
- Despliegue en servidores con VRAM limitada: el autor indica que Q8_0 (4,38 GB) cabe en una GPU de 8 GB con contexto de 32K, lo que permite servir el modelo en tarjetas de gama media con fidelidad alta.
- Investigación sobre cuantización: el repositorio publica KL y top-1 para 18 niveles de cuantización, útil para estudiar el compromiso entre tamaño y calidad o para validar pipelines de cuantización con imatrix.
- Ajuste fino posterior al cuantizado y evaluación: partir del base model Spark-X2.6-4B-Base y comparar comportamiento frente a las versiones cuantizadas en tareas de generación.
- Integración en aplicaciones de escritorio o embebidas: las variantes IQ2/IQ3 (1,39-2,04 GB) permiten incluir el modelo en aplicaciones con presupuesto de memoria reducido, aceptando la pérdida de fidelidad documentada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización respecto al GGUF BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,22 GB | 4,099004 | 17,57% | 4,895818 | 10,64% |
| IQ1_M | 1,28 GB | 2,994779 | 28,91% | 2,730368 | 24,28% |
| IQ2_XXS | 1,39 GB | 1,264873 | 51,68% | 1,279886 | 48,22% |
| IQ2_XS | 1,49 GB | 0,732392 | 62,47% | 0,767531 | 59,72% |
| IQ2_S | 1,55 GB | 0,473658 | 69,50% | 0,503036 | 67,25% |
| IQ2_M | 1,64 GB | 0,339654 | 73,36% | 0,336274 | 72,43% |
| Q2_K | 1,79 GB | 0,342462 | 73,60% | 0,327963 | 72,89% |
| IQ3_XXS | 1,80 GB | 0,190407 | 79,71% | 0,168019 | 80,67% |
| IQ3_S | 1,98 GB | 0,129571 | 83,03% | 0,107366 | 84,42% |
| IQ3_M | 2,04 GB | 0,111013 | 84,41% | 0,092525 | 85,75% |
| Q3_K_M | 2,17 GB | 0,086883 | 86,20% | 0,073539 | 86,87% |
| IQ4_XS | 2,38 GB | 0,039405 | 90,56% | 0,031179 | 91,35% |
| Q4_K_S | 2,43 GB | 0,037025 | 90,67% | 0,031269 | 91,32% |
| IQ4_NL | 2,48 GB | 0,037388 | 90,72% | 0,030466 | 91,49% |
| Q4_K_M | 2,60 GB | 0,032443 | 91,21% | 0,026768 | 92,02% |
| Q5_K_M | 2,98 GB | 0,010625 | 94,84% | 0,007802 | 95,36% |
| Q6_K | 3,38 GB | 0,005166 | 96,63% | 0,002594 | 97,25% |
| Q8_0 | 4,38 GB | 0,001883 | 98,44% | 0,000674 | 98,93% |

## Requisitos de hardware
- VRAM estimada según cuantización: desde ~1,2 GB (IQ1_S) hasta ~4,4 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV, que depende del contexto.
- El autor indica que Q8_0 cabe en una GPU de 8 GB con contexto de 32K.
- Cabe en GPU de consumo: las variantes Q4_K_M (2,60 GB) y Q5_K_M (2,98 GB) son apropiadas para tarjetas de 6-8 GB; las variantes Q6_K y Q8_0 para tarjetas de 8 GB o más.
- Despliegue: llama.cpp (llama-cli, llama-server), y cualquier herramienta compatible con GGUF derivada de llama.cpp; dispone de guía en Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles.
- El repositorio ocupa 39,0 GB (incluye todas las cuantizaciones, imatrix y artefactos), por lo que conviene descargar solo la cuantización necesaria.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada; no obstante, por tamaño (4,1B) los candidatos habituales serían familias de 3-4B como Llama 3.2 3B, Qwen2.5 3B o Gemma 2 2B. La model card no incluye comparaciones y la información disponible no permite verificarlas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-Base-GGUF | 4,11B | no disponible (el autor menciona 32K para Q8_0) | Apache-2.0 | Hugging Face (GGUF) |
| Modelos comparables de 3-4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Al ser un modelo base cuantizado y etiquetado como conversacional, no se documenta alineación (RLHF/DPO); puede producir salidas incoherentes o con sesgos no mitigados.
- Las cuantizaciones por debajo de Q3 (IQ1_S, IQ1_M, IQ2_XXS) muestran una fidelidad muy baja: top-1 de 17,57% y 10,64% en IQ1_S, lo que las hace inadecuadas para producción.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones de seguridad publicadas.
- Idiomas soportados: no disponible; no se garantiza comportamiento multilingüe.
- Longitud de contexto: no disponible de forma explícita; el dato de 32K proviene de una nota sobre Q8_0 en GPU de 8 GB y no debe tomarse como especificación oficial.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base XHToken/Spark-X2.6-4B-Base.
- El modelo base no está documentado en esta ficha; para detalles de arquitectura y entrenamiento hay que consultar su repositorio.
- Repositorio de 39 GB: el espacio en disco puede ser un problema si se descarga completo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Matriz de importancia: ./Spark-X2.6-4B-Base-imat.imatrix (en el repositorio)
- Benchmarks: ./BENCHMARKS.md (en el repositorio)
