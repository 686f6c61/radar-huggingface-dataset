# Xylolabs/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la version cuantizada en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines y convertido por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con 26.070.390.272 parametros totales, disenado para tareas de image-text-to-text, es decir, procesamiento conjunto de imagenes y texto. Esta ficha se centra en la distribucion GGUF, que incluye un proyector de vision separado (`mmproj-Inkling-2-Mini-Q8_0.gguf`) para habilitar la entrada multimodal.

La relevancia de esta version radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo y en entornos de produccion con llama.cpp, mediante cuantizaciones que van desde NVFP4 (22,92 GB) hasta IQ2_XXS (8,49 GB). El repositorio acumula 84.649 descargas, lo que indica una adopcion significativa en la comunidad de inferencia local. La licencia es Apache 2.0, con sujecion adicional a la Model Acceptable Use Policy de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer; multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite, NVFP4-XL, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS (mezcla de tipos por tensor, con importance matrix y block GPTQ en IQ3_XXS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp), con sidecar `mmproj-Inkling-2-Mini-Q8_0.gguf` para vision |

## Arquitectura y entrenamiento

El modelo base, `thinkingmachines/Inkling-2-Mini`, emplea una arquitectura MoE (Mixture of Experts), segun las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de expertos, la dimension del modelo, el numero de capas ni la composicion del dataset de entrenamiento en la informacion proporcionada. Tampoco se documenta si hubo fases de RLHF, DPO u otro tipo de alineacion.

La conversion a GGUF realizada por Xylolabs parte de un fichero NVFP4 y aplica cuantizacion con tipos mixtos por tensor, usando una importance matrix propia (`Inkling-2-Mini-IQ3_XXS.imatrix`, `Inkling-2-Mini-chat3.imatrix`, `Inkling-2-Mini-mixed.imatrix`) y block GPTQ en la variante IQ3_XXS. El soporte multimodal se implementa mediante un proyector de vision separado (`mmproj-Inkling-2-Mini-Q8_0.gguf`, 345,91 MB) que se carga junto al modelo principal en llama.cpp. Es necesario usar la release `b12611` o posterior de llama.cpp, ya que versiones anteriores omiten las escalas NVFP4 por experto y producen salidas incorrectas.

## Capacidades

- Generacion de texto conversacional en formato chat (etiquetas think no mencionadas en la informacion disponible).
- Procesamiento multimodal image-text-to-text mediante el proyector de vision `mmproj`.
- Razonamiento y generacion de codigo: no documentado explicitamente en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo texto unicamente: posible omitiendo `--mmproj` y el fichero del proyector.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imagenes junto con prompts de texto y generar respuestas conversacionales, gracias al proyector de vision Q8_0 y al soporte de llama-server con `--jinja`. Es adecuado para despliegues en estaciones de trabajo sin conexion a la nube.
- Analisis de documentos con imagenes: en pipelines de extraccion de informacion de capturas, diagramas o formularios, el modelo procesa la imagen y el texto asociado en una sola pasada, con cuantizaciones IQ4_XS o Q3_K_M que caben en GPUs de consumo.
- Prototipado de aplicaciones de vision-lenguaje: los desarrolladores pueden validar flujos image-text-to-text con llama.cpp antes de escalar a un servicio en la nube, usando las variantes NVFP4-XL o IQ4_XS con perdida minima de precision (top-1 de 97,8% y 97,4% frente a F32 en WikiText-2).
- Despliegue en entornos con VRAM limitada: las variantes Q2_K (9,14 GB) e IQ2_XXS (8,49 GB) permiten ejecutar el modelo en GPUs de 12 GB o incluso 8 GB, a costa de una caida de precision (top-1 de 87,9% y 86,2% en WikiText-2 respectivamente).
- Servidor de inferencia compatible con OpenAI: el tag `endpoints_compatible` y el uso de `llama-server --jinja` permiten exponer el modelo como endpoint HTTP para integrarlo en aplicaciones existentes que consumen APIs de chat.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a F32 en WikiText-2, chat y held-out, lo que facilita elegir el compromiso tamano/precision adecuado para cada escenario de produccion.
- Uso solo texto en pipelines de generacion: omitiendo el proyector de vision se obtiene un modelo de chat MoE de 26.000 millones de parametros totales, util para tareas conversacionales en entornos con recursos moderados.

## Benchmarks y rendimiento

Precision de las cuantizaciones frente a F32 (datos de la model card):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0023 | 98,0% | 0,0219 | 97,4% | 0,0021 | 98,1% |
| NVFP4-Lite | 17,63 GB | 0,0030 | 97,6% | 0,0194 | 97,3% | 0,0027 | 97,9% |
| NVFP4-XL | 17,61 GB | 0,0026 | 97,8% | 0,0214 † | 97,2% | 0,0024 | 97,9% |
| IQ4_XS | 15,73 GB | 0,0037 | 97,4% | 0,0232 † | 96,9% | 0,0035 | 97,5% |
| Q3_K_M | 13,63 GB | 0,0153 | 94,9% | 0,0450 † | 95,1% | 0,0134 | 95,3% |
| IQ3_XXS | 11,66 GB | 0,0232 | 93,5% | 0,0473 | 94,7% | 0,0172 | 94,5% |
| Q2_K | 9,14 GB | 0,0857 | 87,9% | 0,1470 † | 88,8% | 0,0733 | 89,1% |
| IQ2_XXS | 8,49 GB | 0,1086 | 86,2% | 0,1962 † | 87,9% | 0,0900 | 87,8% |

† El texto de calibracion de estos ficheros comparte fraseo con el texto de prueba de chat (aproximadamente el 2% de sus ventanas de 48 caracteres), por lo que su KL de chat resulta baja; deben compararse en WikiText-2 y held-out.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,49 GB (IQ2_XXS) y 22,92 GB (NVFP4) solo para los pesos; hay que anadir el proyector de vision (345,91 MB) y la memoria de contexto KV.
- GPU recomendadas: para NVFP4 y NVFP4-Lite, GPUs con 24 GB o mas (RTX 4090, A100 40GB, H100); para IQ4_XS y Q3_K_M, GPUs de 16-24 GB; para IQ3_XXS, Q2_K e IQ2_XXS, GPUs de 12 GB o incluso 8 GB.
- Cabe en GPU de consumo: si, en RTX 4090 con NVFP4-XL o IQ4_XS; en RTX 3080/4070 (12 GB) con IQ3_XXS o Q2_K; en GPUs de 8 GB con IQ2_XXS, con perdida notable de precision.
- Opciones de despliegue: llama.cpp (release `b12611` o posterior), `llama-server` con `--jinja` y `--mmproj` para multimodal; `hf download` para obtener los ficheros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El repositorio referencia un fichero `BENCHMARKS.md` con "all files and rivals", pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-GGUF (esta ficha) | 26.070.390.272 totales (MoE) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, pero el uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede imponer condiciones adicionales al uso comercial.
- Caveat critico de version: es obligatorio usar llama.cpp `b12611` o posterior; versiones anteriores omiten las escalas NVFP4 por experto y producen salidas incorrectas.
- Caveat de evaluacion: las metricas de chat KL marcadas con † estan sesgadas a la baja por solapamiento entre calibracion y prueba; usar WikiText-2 y held-out para comparar cuantizaciones.
- Las cuantizaciones Q2_K e IQ2_XXS reducen la precision de forma significativa (top-1 inferior al 90% en WikiText-2), por lo que no se recomiendan para tareas sensibles a la exactitud.
- Para uso multimodal es imprescindible cargar el sidecar `mmproj-Inkling-2-Mini-Q8_0.gguf`; omitirlo deshabilita la entrada de imagenes.
- No se documentan capacidades de tool calling, agentes ni multilingueismo; no asumirlas en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/inkling-2-mini-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/BENCHMARKS.md
