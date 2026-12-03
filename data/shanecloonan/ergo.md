# shanecloonan/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR (Frontier Model Research), orientado a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional por token relativamente bajo gracias a su arquitectura dispersa.

La caracteristica mas destacable es su ventana de contexto de 1.048.576 tokens (1M), que lo situa en la gama alta de modelos abiertos para tareas que requieren manejar repositorios completos, trazas de agentes o documentacion extensa. Se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y cuenta con soporte de dia uno en SGLang y vLLM, ademas de estar disponible como servicio gestionado en Amazon Bedrock.

El modelo se publica bajo la licencia amazon-ergo-open-weight-license, que no es una licencia de codigo abierto estandar, por lo que conviene revisar sus terminos antes de un uso comercial. La ficha que sigue se basa en la informacion disponible en Hugging Face y en la model card del autor; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer (detalle de capas no disponible) |
| Parametros totales | 1.105.550.933.760 (1,1 B) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit, formato de pesos empaquetado), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que implica un ratio de activacion de aproximadamente el 5 %. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la profundidad de la red, por lo que esos datos se consideran no disponibles. El contexto maximo es de 1.048.576 tokens, y la generacion recomendada se limita a un maximo de 131.072 tokens de salida con temperatura 1.0 y top_p 0.99.

No se han publicado en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card menciona que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal; lo unico reseñable en rendimiento es la velocidad declarada de mas de 400 tokens de salida por segundo en Bedrock, con un modo Turbo que alcanza 2.200 tokens por segundo en vista previa limitada.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: la model card lo posiciona explicitamente para tareas de SWE (resolucion de issues, refactorizacion, generacion de parches) con resultados destacados en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y su benchmark interno FMR-Bench AI SWE.
- Razonamiento agentico de horizonte largo: evaluado en Ultra Long Horizon, lo que sugiere capacidad para tareas de multiples pasos con planificacion sostenida.
- Calidad de codigo evaluada mediante rubric score en FMR-Bench Code Quality.
- Soporte de tool calling y function calling: no se detalla explicitamente en la informacion disponible, aunque el enfoque agentico del modelo y su integracion en Bedrock lo hacen presumible; conviene verificarlo en la documentacion de la API.
- Capacidades multilingues limitadas al ingles segun el campo `language` de la model card.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede ingerir un repositorio completo o una parte sustancial gracias a su contexto de 1M tokens y proponer parches verificables, lo que encaja con sus resultados en DeepSWE (74,2 %) y FrontierSWE v2 (31,5 %).
- Agentes de codificacion en terminal: con 46,2 % en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en bucles de varios pasos.
- Revision de codigo y control de calidad: el rubric score de 32,1 en FMR-Bench Code Quality indica capacidad para evaluar estilo, mantenibilidad y correccion en revisiones automatizadas de pull requests.
- Migraciones y refactorizaciones a gran escala: la ventana de 1M tokens permite procesar modulos enteros o documentacion de arquitectura en una sola pasada, reduciendo la perdida de contexto entre llamadas.
- Asistentes de ingenieria en IDE o CI/CD: su velocidad declarada (mas de 400 tokens/s en Bedrock) y el soporte en vLLM y SGLang permiten integrarlo en pipelines de integracion continua para generar tests o documentacion automaticamente.
- Analisis de trazas y logs extensos: la ventana de contexto larga facilita correlacionar eventos distribuidos en ficheros de log de gran tamano para diagnosticar fallos en produccion.
- Tareas agenticas de horizonte largo: el resultado de 20,5 en Ultra Long Horizon lo hace apto para flujos con decenas de pasos encadenados, como automatizacion de tareas de mantenimiento o investigacion tecnica.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric score) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | no disponible |

Ademas, la model card cita 74,2 % en DeepSWE, 31,5 % en FrontierSWE v2 y 46,2 % en Terminal-Bench 4.0, sin comparativa numerica con los modelos anteriores en esos tres benchmarks. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio MXFP4 ocupa 626 GB, el MXFP8 1,17 TB y el BF16 2,22 TB; el despliegue requiere por tanto memoria agregada de GPU del orden del tamano de los pesos mas overhead de KV cache.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el volumen de pesos, el despliegue en BF16 o MXFP8 exige nodos multi-GPU de clase A100/H100 o equivalentes. El formato MXFP4 esta pensado para reducir el requisito a aproximadamente 626 GB de pesos.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090, 24 GB) ni en configuraciones multi-GPU de consumo realistas.
- Opciones de despliegue: SGLang y vLLM con soporte de dia uno; tambien disponible como servicio gestionado en Amazon Bedrock. No se menciona soporte de llama.cpp u Ollama, previsiblemente por el tamano del modelo.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; el modo Turbo alcanza 2.200 tokens/s en vista previa limitada. No se publican cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license | Hugging Face (MXFP4/MXFP8/BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible en la informacion |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible en la informacion |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible en la informacion |
| Inkling 2 Small | no disponible | no disponible | 51,3 | 6,0 | no disponible | no disponible en la informacion |

Los datos de parametros, contexto y licencia de los modelos comparados no se detallan en la informacion proporcionada; solo se dispone de sus puntuaciones en los benchmarks internos de FMR. En esos benchmarks, Ergo supera a todos los comparados listados, con una ventaja especialmente amplia en Ultra Long Horizon.

## Limitaciones y advertencias

- Idiomas: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Licencia: la amazon-ergo-open-weight-license no es una licencia open source estandar; es imprescindible revisar sus terminos (restricciones de uso, redistribucion y uso comercial) antes de desplegarlo en produccion.
- Benchmarks internos: los resultados de FMR-Bench son de un benchmark propio de Amazon, lo que limita la comparabilidad con evaluaciones externas; no se publican resultados en benchmarks academicos estandar en la informacion disponible.
- Alucinacion: no se documentan tasas de alucinacion ni evaluaciones de factualidad; en tareas de codigo conviene validar los parches generados con tests automatizados.
- Sesgos: no se publica informacion sobre sesgos conocidos; el informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion.
- Requisitos de infraestructura: el despliegue propio exige hardware de gama muy alta (626 GB en MXFP4), lo que descarta entornos de consumo y encarece el autohospedaje frente al uso via Bedrock.
- Tool calling y agentes: aunque el modelo se posiciona para flujos agenticos, la informacion disponible no detalla el formato de function calling ni las garantias de fiabilidad en bucles de herramientas.
- Salida maxima: 131.072 tokens por generacion, muy por debajo de la ventana de contexto de 1M, lo que puede limitar tareas que requieran respuestas extremadamente largas.

## Enlaces

- Modelo en Hugging Face (MXFP4): https://huggingface.co/shanecloonan/Ergo
- Modelo base en Hugging Face: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Variante MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Variante BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Guia de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Perfil de Amazon FMR en X: https://x.com/AmazonFMR
