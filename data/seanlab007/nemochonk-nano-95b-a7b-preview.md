# seanlab007/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo mixture-of-experts (MoE) publicado por el usuario seanlab007 en Hugging Face, que la model card presenta como "Mistral 5 Nano Preview", parte de la familia NemoChonk y resultado de un preentrenamiento conjunto con NVIDIA a traves de la Nemotron Coalition. El modelo acepta texto e imagen como entrada y genera texto, con un total de 95,2B de parametros y 6,7B activos por token, lo que reduce el coste de inferencia en cargas de alto volumen.

Su rasgo diferencial es la combinacion de una ventana de contexto de 1M de tokens con un esfuerzo de razonamiento configurable por peticion (low, high, max) y un tokenizador n4-v6 de unas 262k entradas de vocabulario. El autor afirma que puede servirse en una sola GPU H100 o H200 en MXFP4/FP8, lo que lo situa en la categoria de modelos fronterizos con huella de hardware reducida.

Es relevante ahora porque compite en el indice de inteligencia de Artificial Analysis v5.0.2 con modelos mucho mayores en parametros activos (por ejemplo, Inkling 2 Small con 17B activos o Qwen3.8-Flash-Next con 6B activos y 125B totales), y porque su licencia, Mistral 5 Ecosystem Open-Weight License, condiciona el uso comercial, por lo que los equipos deben revisarla antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer multimodal texto e imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precision declarada); no disponible el listado completo de formatos |
| Idiomas soportados | ~50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como "other") |
| Formato de pesos | safetensors (63,3 GB de tamano de repo); compatible con vLLM |

Otros datos de la model card: tokenizador n4-v6 (~262k de vocabulario), modalidades texto e imagen de entrada con salida de texto, esfuerzo de razonamiento low/high/max (por defecto high) y hardware recomendado 1x H100 o 1x H200 en FP8.

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de mezcla de expertos con 95,2B de parametros totales y 6,7B activos, preentrenado de forma conjunta con NVIDIA a traves de la Nemotron Coalition. La model card indica que es el primer modelo preentrenado conjuntamente con NVIDIA en ese marco, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el mecanismo de atencion ni si existen innovaciones como decodificacion especulativa.

Se documentan dos elementos tecnicos concretos: el tokenizador n4-v6 con un vocabulario de aproximadamente 262k entradas, y un mecanismo de esfuerzo de razonamiento ajustable por peticion (low, high, max, con high por defecto) que permite intercambiar tiempo de respuesta por precision. Ademas, la modalidad es multimodal de entrada (texto e imagen) con salida solo de texto. El valor de cuantizacion declarado es MXFP4, y el despliegue se recomienda en una unica GPU H100 o H200 en FP8.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo ajustable (low, high, max).
- Procesamiento de imagen como entrada junto con texto (pipeline image-text-to-text).
- Generacion y edicion de codigo, con comportamiento de agente de codificacion evaluado por Artificial Analysis (Terminal-Bench 4.1, SWE-Atlas-QnA-AA, FrontierCode 2.0).
- Flujos agente y multiturno de varios pasos sobre ventanas de 1M de tokens.
- Multilingue: alrededor de 50 idiomas, incluyendo espanol, ingles, frances, aleman, portugues, italiano, chino, japones, coreano, arabe, hindi y lenguas indias como tamil, telugu, kannada, malayo y marati.
- Capacidades de ciberseguridad defensiva segun el Cyber Index preliminary de Artificial Analysis (deteccion y parcheo de debilidades, triaje de hallazgos de escaneres, reproduccion y parcheo de fallos de memoria).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible, aunque las guias de prompting mencionan definir las herramientas que el modelo puede llamar en flujos agente.

## Casos de uso

- Copilotos y chat de alto volumen: con 6,7B de parametros activos el coste por token es bajo, y el ajuste de esfuerzo de razonamiento permite usar "low" en consultas sencillas y "max" en consultas complejas dentro del mismo despliegue.
- Generacion de codigo en pipelines de CI/CD: los resultados en FrontierCode 2.0 (28,2 en el indice de inteligencia, 19,2 en el Coding Agent Index) y Terminal-Bench 4.1 (32,8) lo hacen adecuado para tareas de agente de codificacion en terminal y revision automatizada.
- Analisis de documentos largos: la ventana de 1M de tokens permite procesar informes, contratos o bases de codigo extensas en una sola peticion sin fragmentacion ni recuperacion externa.
- Traduccion y localizacion multilingue: con unos 50 idiomas declarados y el mismo tokenizador compartido, se puede emplear para traducir y adaptar contenido entre idiomas europeos, asiaticos y de India y Oriente Medio.
- Procesamiento de documentos con imagenes: el soporte de entrada de imagen y texto permite extraer y resumir informacion de capturas, formularios y paginas escaneadas en un mismo prompt.
- Asistencia en seguridad defensiva: el Cyber Index preliminar indica que puede usarse para triaje de hallazgos de escaneres de seguridad y parcheo asistido de debilidades en codigo fuente, con revision humana obligatoria.
- Investigacion y fine-tuning local: al caber en una sola H100 o H200 y publicarse con licencia de pesos abiertos, es viable como base para experimentacion academica y ajuste fino en dominios concretos.

## Benchmarks y rendimiento

Artificial Analysis Intelligence Index v5.0.2 (Mistral 5 Nano Preview en modo Max, 95,2B totales / 6,7B activos):

| Benchmark | Mistral 5 Nano Preview | Inkling 2 Small (594B/17B) | Qwen4 35B A3B (xhigh) (35B/3B) | Qwen3.8-Flash-Next (125B/6B) |
|---|---|---|---|---|
| Intelligence Index total | 35,6 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

Artificial Analysis Coding Agent Index v2.1 (mismo harness Mistral Vibe para Nano y GLM-5.3-Flash):

| Benchmark | Nano Preview (Max) 95,2B/6,7B | GLM-5.3-Flash (Max) 320B/18B |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Notas: Artificial Analysis no habia publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next en el momento de la model card. La card indica ademas un Cyber Index preliminar (CWE-Bench-AA, DeepsecBench-AA y CyberGym-E2E-AA) del que no se incluyen cifras completas en la informacion disponible.

## Requisitos de hardware

- Inferencia recomendada: 1x H100 o 1x H200 en FP8, segun la model card; en MXFP4 el peso nominal de 95,2B requeriria aproximadamente 48-50 GB de VRAM, mas la cache KV para 1M de contexto, que puede ser el cuello de botella real.
- El tamano del repositorio es de 63,3 GB, lo que da una referencia del espacio en disco y del peso cuantizado publicado.
- GPU recomendadas: H100 80GB y H200 (141GB) como configuracion de referencia; no se confirma compatibilidad con GPUs de consumo.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en la configuracion documentada, salvo cuantizaciones mas agresivas no publicadas en la informacion disponible.
- Opciones de despliegue: compatible con vLLM (tag oficial), que es el motor indicado para servir el modelo; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El coste energetico y de computo por token se reduce por los 6,7B de parametros activos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento (AA Intelligence Index) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M tokens | 35,6 (Max) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, repo de 63,3 GB, 0 descargas |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B (excluye 20B de embedding n-gram y 2B de cabeza MTP) | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B (excluye 51B de embedding n-gram y 4B de cabeza MTP) | no disponible | 28,2 | no disponible | no disponible |
| GLM-5.3-Flash | 320B / 18B | no disponible | Coding Agent Index 36,8 | no disponible | no disponible |

En terminos de inteligencia agregada, el modelo supera a los tres comparables de Artificial Analysis pese a tener menos parametros activos que Inkling 2 Small y menos totales que Inkling y Qwen3.8-Flash-Next. En tareas de codigo agente, GLM-5.3-Flash queda por delante (36,8 frente a 31,1), aunque el modelo gana en FrontierCode 2.0 (19,2 frente a 18,8). En conocimiento y fatiga de alucinacion, AA-Omniscience Accuracy es mas bajo que Inkling 2 Small (19,7 frente a 33,8), mientras que la tasa de no alucinacion es la mejor del grupo (82,4).

## Limitaciones y advertencias

- La model card advierte explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: la tasa de no alucinacion es alta en AA-Omniscience v1.1 (82,4), pero la precision en conocimiento factual es baja (19,7), inferior a Inkling 2 Small y cercana a modelos mas pequenos; conviene verificar hechos.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo cubre unos 50 idiomas, con calidad no verificada de forma independiente en todos ellos.
- Restriccion de licencia: Mistral 5 Ecosystem Open-Weight License condiciona el uso comercial y la redistribucion; hay que leer el archivo LICENSE.md del repositorio antes de integrar el modelo en produccion.
- Estado "Preview": el nombre indica version preliminar, por lo que caben cambios de API, de tokenizador o retirada del modelo.
- Metodologia de benchmarks: la model card declara que los recuentos de parametros de los comparables son los reportados por sus fabricantes y excluyen componentes como embeddings n-gram y cabezas MTP, lo que complica la comparacion directa.
- Harness de evaluacion: el Coding Agent Index del modelo se ejecuto con Mistral Vibe; los resultados no son comparables con otros harness sin recalibracion.
- Despliegue a 1M de tokens: aunque la ventana es de 1M, la cache KV a esa longitud puede superar la VRAM de una sola H100/H200; no hay datos publicados de rendimiento ni de degradacion de calidad a longitudes extremas.
- Repositorio con 0 descargas y 0 likes: la adopcion y la validacion comunitaria son inexistentes en el momento de la consulta.
- Soporte de tool calling: no se documenta de forma explicita; la guia de prompting para agentes es generica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seanlab007/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/seanlab007
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/seanlab007/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face (citado en la model card): https://huggingface.co/mistralai
- Paper, blog y demo oficiales: no disponible en la informacion proporcionada.
