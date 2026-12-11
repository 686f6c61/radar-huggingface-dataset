# Privoid-ai/Qwen-35B-For-12GB-VRAM

## Resumen

Qwen-35B-For-12GB-VRAM es una distribucion GGUF del modelo Qwen4-35B-A3B (Qwen), publicada por Privoid-ai y optimizada para ejecutarse en GPUs de 12 GB de VRAM mediante una combinacion de poda de expertos (REAP) y cuantizacion agresiva. El modelo base es un MoE de 55.518.065.792 parametros totales; la variante publicada conserva 192 de los 256 expertos por capa y se distribuye en cuantizacion IQ2_S, con un peso de fichero de 20,0 GB, de los cuales una tabla n-gram (PLE) de 11,5 GB permanece en RAM del sistema o en disco.

La relevancia de esta ficha esta en el compromiso que propone: mantener el 81 % de la puntuacion media del modelo completo en tareas de codigo y tool calling (65,4 frente a 80,5) ocupando 9,2 GiB de VRAM a 32K de contexto, lo que lo hace viable en tarjetas consumer como la RTX 3060 o la RTX 4070. Frente a la alternativa de cuantizar sin podar (IQ1_M), la mejora es sustancial: 65,4 frente a 14,2 de media.

No es una version oficial de Qwen. Se publica bajo licencia Apache-2.0, la misma del modelo base, y esta altamente especializada en codigo, codigo agentico y function calling, con degradacion esperada en conocimiento general y escritura creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (modelo base); variante publicada con poda del 25 % de expertos (192/256 por capa) |
| Parametros activos | 8 expertos activos por token (se preservan tras la poda) |
| Longitud de contexto | 32.768 tokens (32K, configurado y medido) |
| Tipos de cuantizacion | IQ2_S (mejor build) e IQ1_M (sin poda); tabla n-gram PLE en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 256 expertos por capa, de los que se activan 8 por token, y una tabla de embeddings n-gram por capa (PLE) de 11,5 GB que el autor mantiene fuera de la GPU. Sobre ese base, Privoid-ai aplica la metodologia REAP (Cerebras, 2025, arXiv:2510.13999): se calcula para cada experto una puntuacion basada en peso del router multiplicado por el tamano de su salida y se eliminan los de menor contribucion en cada capa, conservando los 8 expertos activos por token. El resultado es una poda del 25 % (192/256 expertos).

La calibracion se realizo con 1024 conversaciones (1,4 M de tokens) de trayectorias de alta calidad de codigo y tool calling. Sobre esa misma distribucion se genero una importance matrix especifica para la cuantizacion, aplicada con el objetivo de preservar calidad en regimen de pocos bits (IQ2_S, con la tabla n-gram en IQ4_NL). No se documentan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones como decodificacion especulativa: de hecho, la cabeza MTP de decodificacion especulativa no esta incluida en esta distribucion.

## Capacidades

- Generacion de texto y razonamiento general, con calidad degradada respecto al modelo completo segun el propio autor.
- Generacion de codigo: HumanEval+ de 66,5 y MBPP+ de 60,6 en la variante podada IQ2_S.
- Tool calling y function calling: BFCL de 69,0 de media, con 81,2 en llamadas simples, 79,5 en multiples, 59,0 en paralelas y 58,0 en paralelas multiples.
- Codigo agentico y razonamiento multi-paso, orientado a flujos de agentes con herramientas.
- Modo de razonamiento (thinking) desactivable mediante `chat_template_kwargs` con `enable_thinking: false` y `reasoning_effort: "off"`; la model card menciona etiquetas think.
- Capacidades multilingues: no disponible.
- Vision: no disponible; la entrada de imagen no fue probada segun el autor.
- Integracion con llama.cpp mediante plantilla Jinja (`--jinja`).

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 9,2 GiB de VRAM a 32K de contexto, el modelo cabe en una RTX 3060 o RTX 4070 y permite autocompletado, refactorizacion y explicacion de codigo sin depender de la nube, manteniendo el 81 % de la calidad del modelo completo en tareas de codigo.
- Agente de tool calling en produccion ligera: el BFCL de 69,0 y el soporte de llamadas simples, multiples y paralelas permiten construir agentes que consulten APIs, bases de datos o sistemas internos, con la precaucion de que las llamadas paralelas multiples caen al 58,0.
- Automatizacion de pipelines CI/CD: el modelo puede generar parches, revisar diffs y proponer tests dentro de un runner con GPU de 12 GB, manteniendo la tabla PLE en RAM del sistema.
- Asistente de terminal o IDE integrado: mediante `llama-server` con `-ngl 99` y la opcion `-ot "per_layer_token_embd\.weight=CPU"`, se expone un endpoint compatible con herramientas que hablen la API de llama.cpp.
- Prototipado de agentes multi-paso en investigacion: util para evaluar flujos agenticos en hardware consumer antes de escalar a un modelo mayor, aceptando la perdida de calidad en conocimiento general.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local, permite procesar codigo propietario sin enviarlo a servicios externos, con la salvedad de revisar la licencia Apache-2.0 y las obligaciones de atribucion.
- Evaluacion comparativa de tecnicas de poda: sirve como referencia practica de REAP frente a cuantizacion pura, dado que el autor publica ambos builds con metricas de KLD y VRAM.

## Benchmarks y rendimiento

| Modelo | VRAM a 32K | Cabe en 12 GB | HumanEval+ | MBPP+ | BFCL | Media | Top-1 igual al completo (codigo) | KLD codigo | KLD wiki |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Q8_0 (completo) | 35,9 GiB | no | 87,8 | 74,1 | 79,6 | 80,5 | 100,0 % | 0,000 | 0,000 |
| Sin poda, IQ1_M | 9,2 GiB | si | 6,7 | 13,2 | 22,6 | 14,2 | 79,3 % | 0,584 | 1,446 |
| Poda 25,0 % + IQ2_S (mejor) | 9,2 GiB | si | 66,5 | 60,6 | 69,0 | 65,4 | 88,2 % | 0,230 | 1,345 |

Desglose de tool calling (BFCL):

| Modelo | simple | multiple | parallel | parallel_multiple | irrelevance |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Q8_0 (completo) | 91,5 | 90,0 | 64,5 | 73,0 | 79,2 |
| Sin poda, IQ1_M | 14,0 | 12,5 | 2,0 | 0,5 | 83,8 |
| Poda 25,0 % + IQ2_S | 81,2 | 79,5 | 59,0 | 58,0 | 67,5 |

Mediciones realizadas en NVIDIA A100-SXM4-80GB con contexto de 32K. El criterio "cabe en 12 GB" exige mantenerse por debajo de 11 GiB, dejando aproximadamente 1 GB para sistema y pantalla.

## Requisitos de hardware

- VRAM estimada: 9,2 GiB en pico a 32K de contexto para ambos builds publicados.
- RAM del sistema: aproximadamente 16 GB para alojar la tabla n-gram PLE de 11,5 GB, que debe mantenerse fuera de la GPU.
- GPU objetivo: 12 GB de VRAM, como RTX 3060 o RTX 4070.
- GPU de medida: NVIDIA A100-SXM4-80GB (referencia de las metricas).
- Cabe en GPU consumer: si, en tarjetas de 12 GB o superiores.
- Despliegue: llama.cpp (version 2fff9e6 o posterior), con `llama-server -m <fichero> -ngl 99 -c 32768 --jinja -ot "per_layer_token_embd\.weight=CPU"`.
- Descarga: `hf download Privoid-ai/Qwen4-35B-A3B-REAP-12GB-Code-GGUF Qwen4-35B-A3B-REAP25-IQ2_S.gguf --local-dir .`
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano de fichero: 20,0 GB para la variante podada IQ2_S y 19,9 GB para la variante sin poda IQ1_M; el repositorio ocupa 39,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en codigo y tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Q8_0 (completo) | 55,5 B totales, 8 expertos activos | 32K en la comparativa | Media 80,5 (HumanEval+ 87,8, MBPP+ 74,1, BFCL 79,6) | Apache-2.0 | Requiere 35,9 GiB de VRAM |
| Qwen4-35B-A3B sin poda, IQ1_M | 55,5 B totales | 32K | Media 14,2 (degradacion severa) | Apache-2.0 | 9,2 GiB de VRAM |
| Qwen4-35B-A3B poda 25 % + IQ2_S (este modelo) | 55,5 B totales, 192/256 expertos | 32K | Media 65,4 (HumanEval+ 66,5, MBPP+ 60,6, BFCL 69,0) | Apache-2.0 | 9,2 GiB de VRAM |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Altamente especializado en codigo y tool calling; el conocimiento general y la escritura creativa pueden degradarse frente al modelo sin podar de 24 GB.
- La cabeza MTP de decodificacion especulativa no esta incluida, por lo que se pierde esa aceleracion.
- La entrada de imagen no fue probada.
- La cuantizacion IQ2_S introduce perdida medible: KLD de 0,230 en codigo y 1,345 en wiki, frente a 0,000 del modelo completo.
- El rendimiento en llamadas paralelas multiples cae al 58,0, lo que desaconseja flujos agenticos que dependan de ese patron.
- El modelo sin poda en IQ1_M es practicamente inutilizable para codigo (HumanEval+ 6,7), lo que ilustra el riesgo de cuantizaciones extremas sin poda.
- Requiere mantener la tabla PLE en CPU o disco; si se carga en GPU, el modelo no cabe en 12 GB.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; esperable en un modelo podado y cuantizado.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0, igual que el modelo base; se debe atribuir al equipo de Qwen. No es una version oficial de Qwen.
- El repositorio no registra descargas ni likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Qwen-35B-For-12GB-VRAM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper REAP (Cerebras, 2025): https://arxiv.org/abs/2510.13999
- Perfil del autor: https://huggingface.co/Privoid-ai
