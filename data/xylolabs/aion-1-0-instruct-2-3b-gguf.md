# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-GGUF es la version cuantizada en formato GGUF del modelo Aion-1.0-Instruct-2.3B de Microsoft, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 2.288.831.488 parametros (aproximadamente 2,3B) afinado para instrucciones y conversacion, con soporte para ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.

La relevancia de esta publicacion radica en que permite ejecutar un modelo instructivo de 2,3B en hardware de consumo mediante cuantizacion GGUF, con una ventana de contexto configurable de hasta 32.768 tokens segun los comandos de ejemplo de la model card. El repositorio incluye ocho niveles de cuantizacion (desde Q8_0 de 2,44 GB hasta Q2_K de 1,01 GB) con metricas de divergencia KL y acuerdo top-1 frente a una referencia en transformers f32 sobre pesos BF16.

Un punto critico: llama.cpp estandar no reconoce la arquitectura `aion`, por lo que es necesario aplicar el parche `aion-llama.cpp.patch` incluido en el repositorio sobre un commit concreto de llama.cpp. El modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `aion` (transformer; requiere parche en llama.cpp) |
| Parametros totales | 2.288.831.488 (~2,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `microsoft/Aion-1.0-Instruct-2.3B`, un transformer de 2,3B parametros afinado para instrucciones. La model card de esta publicacion no detalla la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion GGUF con calibracion mediante imatrix (el tag `imatrix` aparece en los metadatos del repositorio). Se ofrecen metricas de fidelidad de cada cuantizacion frente a una referencia en transformers f32 sobre pesos BF16, medidas como divergencia KL media y acuerdo top-1 en WikiText-2 y en un conjunto held-out. El parche `aion-llama.cpp.patch` anade soporte para la arquitectura `aion` a llama.cpp sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`. El flag `--jinja` es obligatorio para el correcto funcionamiento de las plantillas de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat (pipeline `text-generation`, tag `conversational`).
- Seguimiento de instrucciones (modelo Instruct).
- Capacidad multilingue en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Ventana de contexto de hasta 32.768 tokens en los ejemplos de ejecucion.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de plantillas de chat via `--jinja` en llama.cpp.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales en local: el modelo puede gestionar conversaciones multi-turno en ocho idiomas con hasta 32.768 tokens de contexto, ejecutandose en equipos de consumo mediante llama.cpp y cuantizaciones Q4_K_M o Q5_K_M.
- Generacion de texto en aplicaciones de escritorio o embebidas: con cuantizaciones de 1,0 a 2,4 GB, es viable integrar el modelo en herramientas locales sin dependencia de la nube.
- Traduccion y atencion multilingue: el soporte de en, de, es, pt, it, fr, zh y ja permite tareas de traduccion y asistencia en esos idiomas dentro de una unica ventana de contexto.
- Prototipado rapido de aplicaciones de chat: los comandos de la model card con `llama-server` y `--jinja` permiten levantar un servidor HTTP compatible con plantillas de chat en pocos minutos tras compilar el parche.
- Investigacion sobre cuantizacion: las metricas KL y top-1 por nivel de cuantizacion permiten estudiar el compromiso entre tamano y fidelidad, desde Q8_0 (2,44 GB) hasta Q2_K (1,01 GB).
- Despliegue en entornos con recursos limitados: para dispositivos con poca memoria, IQ4_XS (1,28 GB) o IQ3_M (1,18 GB) ofrecen alternativas con acuerdo top-1 del 92,24% y 89,40% respectivamente en WikiText-2.
- Evaluacion comparativa de cuantizaciones en pipelines de CI: los datos de divergencia KL permiten fijar umbrales de calidad y validar nuevas cuantizaciones frente a la referencia f32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye metricas de fidelidad de cuantizacion frente a una referencia en transformers f32 sobre pesos BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 2,44 GB | 0,00170 | 97,55% | 0,00192 | 97,75% |
| Q6_K | 2,03 GB | 0,00272 | 97,17% | 0,00320 | 96,97% |
| Q5_K_M | 1,77 GB | 0,00404 | 96,34% | 0,00454 | 96,43% |
| Q4_K_M | 1,57 GB | 0,00716 | 95,24% | 0,00787 | 95,31% |
| Q4_K_S | 1,40 GB | 0,01446 | 93,84% | 0,01687 | 93,16% |
| IQ4_XS | 1,28 GB | 0,02268 | 92,24% | 0,02575 | 91,43% |
| IQ3_M | 1,18 GB | 0,04580 | 89,40% | 0,05419 | 87,92% |
| Q2_K | 1,01 GB | 0,17564 | 79,48% | 0,20950 | 77,38% |

La model card indica que la divergencia KL de chat no se muestra porque su texto de prueba comparte elementos con el texto de calibracion.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero, sin contar overhead de contexto ni KV cache): Q8_0 2,44 GB; Q6_K 2,03 GB; Q5_K_M 1,77 GB; Q4_K_M 1,57 GB; Q4_K_S 1,40 GB; IQ4_XS 1,28 GB; IQ3_M 1,18 GB; Q2_K 1,01 GB.
- Con contexto de 32.768 tokens, el KV cache anadira memoria adicional no cuantificada en la informacion disponible; se recomienda margen por encima del tamano del fichero.
- Cabe en GPUs de consumo: las cuantizaciones Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M y Q2_K son compatibles con GPUs de 4 GB o mas; Q8_0 requiere al menos 4 GB de VRAM libre mas KV cache.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible; el ejemplo de compilacion menciona `-DGGML_CUDA=ON` para GPUs NVIDIA y `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con el parche `aion-llama.cpp.patch` obligatorio y `--jinja`; no se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural se puede comparar con otras publicaciones GGUF de modelos instructivos de ~2-3B:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-GGUF | ~2,3B | 32.768 (segun ejemplo) | MIT | GGUF con parche | Requiere `aion-llama.cpp.patch` |
| Alternativas de ~2-3B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se han encontrado en la informacion proporcionada modelos comparables concretos con datos verificables; por tanto la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Requiere aplicar el parche `aion-llama.cpp.patch` sobre un commit concreto de llama.cpp (`e4b620af19f02960dea7a3a81de7c5805aa3a333`); llama.cpp estandar no reconoce la arquitectura `aion`.
- `--jinja` es obligatorio para el correcto funcionamiento de las plantillas de chat.
- Las cuantizaciones agresivas degradan la fidelidad: Q2_K cae a 79,48% de acuerdo top-1 en WikiText-2 y 77,38% en held-out, con KL de 0,17564 y 0,20950 respectivamente.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: el contexto maximo verificado en los ejemplos es 32.768 tokens; no se documentan limites por idioma.
- Restricciones de licencia: MIT, sin restricciones de uso comercial conocidas en la informacion disponible; el aviso de licencia debe conservarse.
- La model card no detalla el dataset de entrenamiento del modelo base ni sus evaluaciones de seguridad, por lo que no se puede verificar su comportamiento en dominios sensibles.
- El repositorio ocupa 22,3 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche de arquitectura: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/aion-llama.cpp.patch
- Repositorio Tensix BFP GPTQ (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
