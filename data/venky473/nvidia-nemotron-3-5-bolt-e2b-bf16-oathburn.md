# venky473/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-oathburn

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-oathburn es una variante "abliterated" (eliminacion de capas de rechazo mediante intervencion sobre los pesos) del modelo NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, publicado por el usuario venky473 en Hugging Face. El modelo base lo desarrolla NVIDIA Corporation como parte de la familia Nemotron 3.5, y esta orientado a asistentes locales de voz y dispositivo, personas interactivas e interfaces embebidas de baja memoria y bajo tiempo hasta el primer token (TTFT).

Se trata de un modelo de lenguaje pequeno (SLM) con 5.000 millones de parametros totales y 2.000 millones efectivos, arquitectura Gemma-4-E2B, precision BF16 y una ventana de contexto de hasta 64K tokens de entrada y 64K de salida. El modelo base fue post-entrenado por NVIDIA a partir de Google Gemma-4-E2B-it, con datos de post-entrenamiento con fecha de corte en mayo de 2026, para mejorar el uso de herramientas multi-turno, el seguimiento de instrucciones y el anclaje de la entrada.

Esta ficha documenta la variante oathburn, que hereda las capacidades tecnicas del modelo base pero incorpora la modificacion abliterated (etiqueta "oathburn", trial 87). La relevancia reside en que ofrece un SLM de pesos abiertos, con licencia OpenMDW-1.1 (permite uso comercial), 34 idiomas y soporte de modo de razonamiento controlable por plantilla de chat, pensado para despliegues en el borde con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4-E2B (transformer denso con 2B parametros efectivos) |
| Parametros totales | 5B |
| Parametros activos | 2B efectivos (no es MoE; el termino "efectivos" aparece en la model card) |
| Longitud de contexto | 64K tokens de entrada y 64K tokens de salida |
| Tipos de cuantizacion | BF16 (precision completa); existe version Q4_K_M del modelo base en NVIDIA-Nemotron-3.5-Bolt-E2B-2GB |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh (34 idiomas) |
| Licencia | OpenMDW-1.1 (base post-entrenado sobre Gemma 4, sujeto a Apache 2.0) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma-4-E2B de Google: un transformer denso con 5B parametros totales y un diseno de 2B parametros efectivos, optimizado para operacion de baja memoria y bajo TTFT. La model card no detalla el mecanismo exacto por el que los 2B efectivos se obtienen a partir de los 5B totales, por lo que se indica tal cual aparece en la documentacion oficial.

El post-entrenamiento lo realizo NVIDIA sobre Google Gemma-4-E2B-it, utilizando los conjuntos nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-datasets, con fecha de corte de datos de mayo de 2026. Las mejoras se centran en uso de herramientas multi-turno, seguimiento de instrucciones y anclaje de la entrada. El modelo expone un modo de razonamiento controlado por plantilla de chat (`enable_thinking=True/False`) con presupuesto de razonamiento en tiempo de ejecucion, y un modo conversacional (`conversational_mode=True/False`). La variante oathburn anade la modificacion abliterated (eliminacion de direcciones de rechazo), que no se detalla tecnicamente mas alla del identificador "trial 87".

## Capacidades

- Generacion de texto conversacional multi-turno.
- Modo de razonamiento activable y desactivable via plantilla de chat, con presupuesto de pensamiento en tiempo de ejecucion.
- Modo conversacional activable y desactivable via plantilla de chat.
- Uso de herramientas y function calling, con parser de llamadas a herramientas `gemma4` en vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso y orientacion a agentes.
- Capacidades multilingues en 34 idiomas, incluido espanol.
- Anclaje de la entrada (input grounding) mejorado respecto al modelo base.
- La model card del modelo base indica entrada/salida de texto (texto a texto); los tags del repo incluyen image-text-to-text, pero la plantilla de despliegue desactiva imagen, video y audio (`--limit-mm-per-prompt '{"image":0,"video":0,"audio":0}'`).
- Variante abliterated que reduce los mecanismos de rechazo del modelo base.

## Casos de uso

- Asistente de voz local en dispositivo: el modelo esta disenado para bajo TTFT y baja memoria, por lo que puede integrarse en asistentes de voz embebidos que necesitan respuestas rapidas sin salir del dispositivo, aprovechando el modo conversacional.
- Personas interactivas para producto: con 64K tokens de contexto y modo conversacional, permite mantener personajes coherentes en conversaciones largas con multiples turnos y anclaje de la entrada.
- Automatizacion de atencion al cliente multi-turno: soporta function calling con parser `gemma4` en vLLM para invocar APIs de reserva, consulta de pedidos o escalado, manteniendo el hilo conversacional dentro de la ventana de 64K tokens.
- Agente de uso de herramientas en pipelines internos: el modo de razonamiento controlable (`enable_thinking`) permite alternar entre respuestas rapidas y razonamiento extendido segun la tarea, con presupuesto de pensamiento ajustable.
- Generacion asistida en interfaces de borde: en pantallas de kiosco o dispositivos de bajo consumo, el SLM de 2B efectivos cabe en hardware limitado y puede gestionar comandos sobres datos de entrada extensos.
- Traduccion y atencion multilingue ligera: con 34 idiomas cubre escenarios de soporte y contenido en varios idiomas, incluido el espanol, en despliegues con recursos restringidos.
- Prototipado de investigacion sobre modelos abliterated: la variante permite estudiar comportamiento de rechazo y sesgos en un SLM, comparandola con el modelo base BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (la model card se corta en la seccion de evaluacion y no incluye tablas numericas).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10-11 GB de pesos (repo de 10.3 GB) mas cache KV; la model card muestra un despliegue de referencia en una sola GPU H100 con `--tensor-parallel-size 1 --gpu-memory-utilization 0.85`.
- GPU recomendadas por el autor: H100 para la configuracion vLLM de referencia; por tamano, una GPU consumer de 16-24 GB (RTX 4080/4090) o profesional (A10, L4, L40S) deberia poder alojar los pesos BF16.
- Cabe en GPU consumer: si, dentro de tarjetas de 16 GB o mas en BF16; para tarjetas de 8-12 GB conviene usar la version Q4_K_M del modelo base (NVIDIA-Nemotron-3.5-Bolt-E2B-2GB).
- Opciones de despliegue: vLLM (v0.31.0, imagen `vllm/vllm-openai:v0.31.0`) como via recomendada por la model card; llama.cpp, Ollama o TGI no estan confirmados para esta variante en la informacion disponible.
- Latencia y throughput estimados: no disponibles numericamente; el diseno apunta a bajo TTFT y baja memoria, con configuracion vLLM de `--max-num-seqs 64 --max-num-batched-tokens 65536 --max-model-len 65536`.
- Muestreo recomendado: temperatura 1.0 y top_p 0.95 en ambos modos de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-oathburn (esta variante) | 5B (2B efectivos) | 64K in / 64K out | OpenMDW-1.1 | Variante abliterated del base, BF16 |
| NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (base) | 5B (2B efectivos) | 64K in / 64K out | OpenMDW-1.1 | Modelo original de NVIDIA, sin abliteracion |
| NVIDIA-Nemotron-3.5-Bolt-E2B-2GB | 5B (2B efectivos) | 64K in / 64K out | OpenMDW-1.1 | Misma arquitectura en cuantizacion Q4_K_M |
| Google Gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | Modelo origen sobre el que se post-entreno |

El rendimiento comparado de benchmarks no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated, elimina o reduce las capas de rechazo del modelo base; puede generar contenido que el modelo original rechazaria, lo que representa un riesgo en produccion y requiere filtros externos.
- La model card de esta variante es minima: solo indica "abliterated version, Oathburn trial 87", sin detallar el metodo exacto ni la evaluacion.
- Riesgo de alucinacion: propio de un SLM de 2B parametros efectivos; la ventana de 64K no implica mayor fiabilidad factual.
- Restricciones de licencia: OpenMDW-1.1 permite uso comercial, pero el modelo base se post-entreno sobre Gemma 4, sujeto a Apache 2.0; conviene revisar ambas condiciones antes de distribuir.
- Incompatibilidad multimodal: aunque los tags incluyen image-text-to-text, la plantilla vLLM desactiva imagen, video y audio; el modelo base declara entrada/salida de texto.
- El idioma espanol esta soportado, pero no hay evaluacion publicada de calidad por idioma en la informacion disponible.
- La fecha de corte del post-entrenamiento es mayo de 2026; informacion posterior no esta cubierta.
- El recuento de parametros y el tamano del repo provienen de metadatos no verificados del hub; el repo pesa 10.3 GB en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/venky473/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-oathburn
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Version Q4_K_M del base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB
- Modelo origen Gemma-4-E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de licencia OpenMDW-1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrollo Nemotron: https://developer.nvidia.com/nemotron
- Informe tecnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- Blog: https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- Comunidad Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia Apache 2.0 (Gemma 4): https://www.apache.org/licenses/LICENSE-2.0
