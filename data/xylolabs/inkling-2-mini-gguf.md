# Xylolabs/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines y distribuida por Xylolabs para su uso con llama.cpp. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.070.390.272 parametros en sus pesos completos, capaz de procesar texto e imagenes (pipeline image-text-to-text) mediante un proyector de vision separado (`mmproj`). La variante principal incluida en el repositorio utiliza cuantizacion NVFP4, mientras que el resto de ficheros emplea cuantizaciones K-quants e I-quants (IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS) generadas con una importance matrix propia y, en el caso de IQ3_XXS, con block GPTQ.

El interes actual de esta ficha radica en que el repositorio permite ejecutar un modelo MoE multimodal de gran tamano en GPUs de consumo: la cuantizacion Q2_K (9.14 GB) cabe en 12 GB de VRAM con 64K de contexto, Q3_K_M (13.63 GB) en 16 GB con 32K, y NVFP4-Lite (17.63 GB) en 24 GB o mas con 256K de contexto. Ademas, el autor publica tablas de divergencia KL y de acuerdo top-1 frente a F32 para cada cuantizacion, lo que permite evaluar la perdida de precision de forma cuantitativa. El repositorio acumula mas de 70.000 descargas y se actualiza regularmente (ultima actualizacion el 28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); proyector de vision separado |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K en configuraciones de 24 GB o mas (32K con 16 GB, 64K con 12 GB) |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite, NVFP4-XL, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS; proyector mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, `thinkingmachines/Inkling-2-Mini`, emplea una arquitectura de mezcla de expertos con 26.070 millones de parametros totales segun los metadatos del Hub. El repositorio no detalla el numero de expertos activos por token ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los ficheros cuantizados se derivan de una version NVFP4 del modelo, cuantizada a su vez con GPTQ por bloques para las variantes mas agresivas.

La innovacion tecnica destacable de esta distribucion es el proceso de cuantizacion: Xylolabs genera las cuantizaciones K-quants e I-quants con una importance matrix propia (los cuatro ficheros `.imatrix` incluidos como sidecars) y aplica GPTQ por bloques con conciencia de bucles ("loop-aware block GPTQ") en IQ3_XXS, reconstruida el 22 de diciembre de 2026 a partir de un texto de calibracion separado. Como resultado, la divergencia KL en WikiText-2 pasa de 0.0232 a 0.0193 tras la reconstruccion. Para el soporte multimodal se requiere un proyector de vision separado (`mmproj-Inkling-2-Mini-Q8_0.gguf`, 345.91 MB, o la variante BF16 de 641.81 MB) que se carga con la opcion `--mmproj` de `llama-server`.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte para plantillas de chat (`--jinja`).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante el proyector de vision.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada; el etiquetado `conversational` sugiere uso dialogico, pero no se documentan capacidades de codigo o matematicas.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Soporte de contexto largo: hasta 256K tokens en configuraciones con 24 GB o mas de VRAM.

## Casos de uso

- Despliegue local de un modelo multimodal en GPU de consumo: con Q2_K (9.14 GB) cabe en una GPU de 12 GB y mantiene un 87.9% de acuerdo top-1 con F32, suficiente para tareas de descripcion de imagenes o asistencia conversacional en portatiles con RTX 3060/4070.
- Atencion al cliente automatizada con imagenes: el modelo acepta texto e imagenes y mantiene hasta 256K tokens de contexto en configuraciones NVFP4-Lite sobre 24 GB, lo que permite conversaciones multi-turno con historial extenso y adjuntos graficos.
- Analisis de documentos escaneados en entornos con restricciones de privacidad: al ejecutarse integramente en llama.cpp sin llamadas a API externas, es adecuado para procesar capturas, formularios o graficos en infraestructura on-premise.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y acuerdo top-1 permiten a equipos de investigacion medir el impacto de la cuantizacion sobre su propio corpus antes de elegir un fichero en produccion.
- Prototipado rapido de asistentes multimodales: la existencia de binarios `llama-server` con `--jinja` y `--mmproj` permite levantar un endpoint HTTP compatible con la mayoria de clientes en pocos minutos.
- Generacion de codigo en produccion: no hay datos que acrediten capacidades de codigo; no se recomienda este caso de uso sin validacion previa.
- Pipelines de agentes y tool calling: no disponible en la documentacion proporcionada; debe validarse experimentalmente antes de integrarlo en flujos de funcionamiento con herramientas.
- Inferencia en servidores con GPUs profesionales (A100, H100): la variante NVFP4 (22.92 GB) o NVFP4-Lite (17.63 GB) ofrece un acuerdo top-1 del 97.5% y 97.4% respectivamente, apta para tareas de vision-texto de mayor exigencia.

## Benchmarks y rendimiento

Los datos publicados en la model card miden la fidelidad de cada cuantizacion frente al modelo en precision F32, no el rendimiento en tareas estandar (MMLU, HumanEval, GSM8K). Se transcriben a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 chat | Held-out KL | Top-1 held-out |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22.92 GB | 0.0023 | 98.0% | 0.0192 | 97.5% | 0.0021 | 98.1% |
| Xylolabs NVFP4-Lite | 17.63 GB | 0.0030 | 97.6% | 0.0164 | 97.4% | 0.0027 | 97.9% |
| Xylolabs NVFP4-XL | 17.61 GB | 0.0026 | 97.8% | 0.0187 | 97.3% | 0.0024 | 97.9% |
| Xylolabs IQ4_XS | 15.73 GB | 0.0037 | 97.4% | 0.0208 | 96.9% | 0.0035 | 97.5% |
| Xylolabs Q3_K_M | 13.63 GB | 0.0153 | 94.9% | 0.0431 | 95.2% | 0.0134 | 95.3% |
| Xylolabs IQ3_XXS | 11.66 GB | 0.0193 | 94.1% | 0.0484 | 94.3% | 0.0154 | 94.9% |
| Xylolabs Q2_K | 9.14 GB | 0.0857 | 87.9% | 0.1436 | 88.8% | 0.0733 | 89.1% |
| Xylolabs IQ2_XXS | 8.49 GB | 0.1086 | 86.2% | 0.1949 | 87.7% | 0.0900 | 87.8% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la tabla de la model card: 12 GB para Q2_K (9.1 GB) con 64K de contexto; 16 GB para Q3_K_M (13.6 GB) con 32K; 24 GB o mas para NVFP4-Lite (17.6 GB) con 256K. Cada cifra incluye KV cache, proyector de vision y 1 GB de buffers.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q2_K; RTX 4080/4090 o tarjetas de 16 GB para Q3_K_M; RTX 4090, A100 o H100 para NVFP4-Lite y NVFP4.
- Cabe en GPU de consumo: si, en configuraciones de 12 GB (Q2_K), 16 GB (Q3_K_M) y 24 GB (NVFP4-Lite).
- Opciones de despliegue: llama.cpp (requiere release `b12611` o posterior; versiones previas ignoran las escalas NVFP4 por experto y producen salidas incorrectas). El repositorio incluye instrucciones para usar `llama-server` con `--mmproj` y `--jinja`. No se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | 26.070.390.272 | no disponible | no disponible | Apache 2.0 + AUP | HF `thinkingmachines/Inkling-2-Mini` |
| Inkling-2-Mini-GGUF | 26.070.390.272 | hasta 256K segun configuracion | GGUF | Apache 2.0 + AUP | HF `Xylolabs/Inkling-2-Mini-GGUF` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (MoE multimodal de ~26B con versiones GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad factual para este modelo.
- Limitaciones de idioma: los idiomas soportados no estan documentados; no se garantiza un rendimiento adecuado en castellano.
- Requisito de version minima de llama.cpp: las versiones anteriores a `b12611` omiten las escalas NVFP4 por experto y generan salidas erroneas con los ficheros NVFP4.
- Ficheros reemplazados: IQ3_XXS se reconstruyo el 22 de diciembre de 2026; las descargas anteriores a esa fecha deben repetirse.
- Divergencia en cuantizaciones agresivas: Q2_K e IQ2_XXS reducen el acuerdo top-1 a 87.9% y 86.2% respectivamente, con KL de 0.0857 y 0.1086; deben evitarse en tareas sensibles a la precision.
- Licencia: Apache 2.0 en el repositorio, pero el uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede restringir usos comerciales concretos.
- Verificacion de capacidades: las capacidades de codigo, tool calling, agentes y multilingue no estan documentadas; requieren validacion experimental antes de su uso en produccion.
- Calibracion: las metricas de Chat KL marcadas con daga en la model card coinciden con aproximadamente un 2% de las ventanas de 48 caracteres del split de chat original, por lo que la evaluacion en chat es menos representativa que en WikiText-2 o held-out.

## Enlaces

- Hugging Face: [Xylolabs/Inkling-2-Mini-GGUF](https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF)
- Modelo base: [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- Guia de ejecucion (Model Zoo): [modelzoo.xylolabs.com/m/inkling-2-mini-gguf/](https://modelzoo.xylolabs.com/m/inkling-2-mini-gguf/)
- Repositorio llama.cpp: [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- Benchmarks completos: [BENCHMARKS.md](https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/BENCHMARKS.md)
- Licencia: [LICENSE](https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/LICENSE)
- Politica de uso aceptable: [thinkingmachines.ai/model-acceptable-use-policy/](https://thinkingmachines.ai/model-acceptable-use-policy/)
- Repositorio Xylolabs de cuantizacion: [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
