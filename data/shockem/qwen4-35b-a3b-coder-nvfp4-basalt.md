# Shockem/Qwen4-35b-A3B-Coder-NVFP4-Basalt

## Resumen

Qwen4-35b-A3B-Coder-NVFP4-Basalt es un fine-tune experimental del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario Shockem y publicado bajo el identificador Shockem/Qwen4-35b-A3B-Coder-NVFP4-Basalt. El objetivo del proyecto es mejorar la calidad y fiabilidad del codigo generado por el modelo base mediante ajuste supervisado con ejemplos de Python verificados por ejecucion. El artefacto se distribuye en formato Basalt version 2 (un pack cuantizado en NVFP4 de 32,0 GiB con 20 secciones), orientado a inferencia local y a la API compatible con OpenAI de Basalt.

El modelo parte de una arquitectura Qwen4-35B-A3B, que por su nomenclatura corresponde a un modelo Mixture of Experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token; sin embargo, la model card no detalla la arquitectura ni la longitud de contexto. El fine-tune se realizo con LoRA de solo atencion sobre 1.132 ejemplos de entrenamiento en una unica pasada, con una funcion de perdida de token de cierre suavizada, procedentes de EvalPlus, MBPP y datos derivados de CodeContests.

La relevancia actual del proyecto radica en que demuestra una mejora medible sobre el modelo base en tareas oficiales de generacion de codigo: segun la evaluacion congelada del autor (50 tareas HumanEval y 50 de MBPP), el pack Basalt NVFP4 obtiene entre 93 y 96 tareas combinadas frente a 89 del Qwen4 original, con un rango de 45-48/50 en HumanEval+ y 48/50 en MBPP+. Es un proyecto de investigacion activo, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 (base Qwen/Qwen4-35B-A3B); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato Basalt version 2); checkpoint companion en Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt version 2 (`.basalt`, 32,0 GiB, 20 secciones); checkpoint companion en Hugging Face |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B, que la model card no describe en detalle. El ajuste fino se realizo con LoRA de solo atencion (attention-only LoRA) mediante aprendizaje supervisado sobre ejemplos de Python verificados por ejecucion, incluyendo EvalPlus, MBPP y datos derivados de CodeContests. El recipe emplea una unica pasada sobre 1.132 ejemplos de entrenamiento con una funcion de perdida de token de cierre suavizada ("gentle close-token loss"). Las tareas de evaluacion reservadas se excluyeron del entrenamiento.

El artefacto distribuido es una conversion a NVFP4 empaquetada en formato Basalt version 2, con un tamano de 32,0 GiB y 20 secciones. El autor indica que la conversion se completo correctamente y que el pack se probo a traves de la API compatible con OpenAI de Basalt. Se trata de la ronda 10 del proyecto, inspirado en el trabajo previo del autor con Terse Coder, y sigue siendo un proyecto de investigacion activo cuyos resultados varian entre ejecuciones y entornos de evaluacion.

## Capacidades

- Generacion de codigo en Python, orientada a tareas de programacion competitiva y problemas tipo HumanEval/MBPP.
- Razonamiento de codigo y resolucion de problemas con verificacion por ejecucion en el conjunto de entrenamiento.
- Llamada a herramientas y JSON: la model card indica que todas las pruebas del "hard suite" estructurado pasaron, incluyendo el test de tool-call JSON, contratos JSON y generacion de esquemas (15/15 en el hard suite completo, sin truncamientos ni fallbacks de razonamiento).
- Generacion de codigo para problemas de concurso no vistos: 64/100 programas pasados en un conjunto de 100 problemas de concurso previamente no utilizados.
- Capacidades multilingues: no disponible (idiomas no especificados en la informacion).
- Modo de razonamiento o etiquetas think: no disponible.
- Vision y audio: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el soporte de tool-call JSON sugiere integracion con flujos de llamada a funciones.

## Casos de uso

- Asistencia local de programacion en Python: el modelo puede generar funciones y resolver problemas de codigo en un entorno local gracias a su empaquetado NVFP4 de 32,0 GiB y su API compatible con OpenAI en Basalt. Es adecuado para desarrolladores que quieren un asistente de codigo sin depender de servicios en la nube.
- Investigacion sobre fine-tuning de generacion de codigo: el proyecto documenta un recipe reproducible (LoRA de solo atencion, 1.132 ejemplos, una pasada, perdida de token de cierre suavizada) que sirve como referencia para experimentos de ajuste sobre modelos Qwen4.
- Evaluacion comparativa de cuantizacion NVFP4: el pack permite estudiar el impacto de la cuantizacion NVFP4 frente al adaptador en runtime, con rangos medidos de 45-48/50 en HumanEval+ y 48/50 en MBPP+.
- Generacion de codigo para problemas de concurso: con 64/100 programas pasados en problemas no vistos y 53/100 en el holdout de seleccion de CodeContests, es util para prototipado de soluciones competitivas, siempre con revision humana.
- Integracion en pipelines con tool calling: el soporte verificado de tool-call JSON y contratos JSON permite usarlo en flujos de llamada a funciones y generacion de esquemas dentro de herramientas de desarrollo.
- Pruebas de regresion de calidad de codigo: los conjuntos HumanEval+ y MBPP+ con evaluacion por ejecucion permiten montar bancos de pruebas para medir mejoras de fine-tunes sobre el modelo base.
- Experimentacion con la API de Basalt: el pack se probo a traves de la API compatible con OpenAI de Basalt, por lo que es adecuado para validar integraciones de clientes OpenAI en entornos locales.

## Benchmarks y rendimiento

La model card proporciona resultados de una evaluacion congelada con 50 tareas HumanEval y 50 tareas MBPP:

| Metrica | Qwen4 original | Adaptador runtime v10 | Basalt v10 NVFP4 |
|---|---:|---:|---:|
| HumanEval+ | 42/50 | 47/50 | 45-48/50 |
| MBPP+ | 47/50 | 48/50 | 48/50 |
| Combinado oficial | 89/100 | 95/100 | 93-96/100 |
| Practical coding | 20/20 | 19/20 | no medido por separado |
| CodeContests selection holdout | 51/100 | 53/100 | no medido por separado |

Ejecuciones del pack Basalt NVFP4:

| Ejecucion | HumanEval+ | MBPP+ | Combinado |
|---|---:|---:|---:|
| Inicial | 45/50 | 48/50 | 93/100 |
| Repeticion 2 | 48/50 | 48/50 | 96/100 |
| Repeticion 3 | 48/50 | 48/50 | 96/100 |

El autor senala que las salidas greedy variaron entre ejecuciones, por lo que se reporta el rango en lugar del mejor resultado. En el conjunto de 100 problemas de concurso no vistos, el pack Basalt paso 64/100 programas y completo 93/100 generaciones, con 7 cortes por limite de tokens y 2 fallos de sintaxis; no se midio una puntuacion del modelo original en ese conjunto final. El hard suite estructurado obtuvo 15/15, incluyendo el test de tool-call JSON, contratos JSON y generacion de esquemas, sin truncamientos ni fallbacks de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack NVFP4 ocupa 32,0 GiB en disco; se necesita al menos esa cantidad de VRAM para cargarlo completo en GPU, mas overhead de contexto y activaciones.
- GPU recomendadas: no disponibles de forma explicita en la informacion; por el tamano del pack, GPUs con 40-80 GB de VRAM (por ejemplo, A100 40/80 GB o H100) son las candidatas naturales, aunque el autor no las menciona.
- Cabe en GPU de consumo: no disponible; con 32,0 GiB de pesos no cabe en GPUs de consumo de 24 GB sin tecnicas adicionales de offloading o cuantizacion, que no se documentan.
- Opciones de despliegue: Basalt, a traves de su API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ / MBPP+ (combinado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-A3B-Coder-NVFP4-Basalt (este) | 35B totales, 3B activos | no disponible | 93-96/100 (Basalt NVFP4) | apache-2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B original | 35B totales, 3B activos | no disponible | 89/100 | no disponible en la informacion | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Adaptador runtime v10 (Qwen4-35b-A3B-Coder-NVFP4) | 35B totales, 3B activos | no disponible | 95/100 | apache-2.0 | Hugging Face, checkpoint companion |
| Otras alternativas de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y al checkpoint companion del mismo autor, que son los unicos datos disponibles en la informacion proporcionada. No se dispone de datos de modelos externos comparables.

## Limitaciones y advertencias

- Proyecto de investigacion activo: el autor advierte que los resultados varian entre ejecuciones y entornos de evaluacion, y que el modelo no mejora todas las metricas.
- Regresion en practical coding: el adaptador runtime obtiene 19/20 frente a 20/20 del modelo original; el pack Basalt no se midio por separado en esa metrica.
- Variabilidad en salidas greedy: entre ejecuciones del pack Basalt se observo un rango de 45-48/50 en HumanEval+, por lo que no debe asumirse el mejor resultado.
- Fallos observados en problemas no vistos: 7 cortes por limite de tokens y 2 fallos de sintaxis en 100 generaciones de problemas de concurso.
- Riesgo de alucinacion: no cuantificado en la informacion; el autor recomienda revisar el codigo generado y ejecutar pruebas especificas del proyecto antes de usarlo en produccion.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: apache-2.0, sin restricciones adicionales documentadas en la informacion; debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B, no indicada en la informacion.
- Uso en produccion: el autor lo destina a asistencia local de codigo e investigacion sobre fine-tuning, no a despliegue productivo sin revision.
- Requisitos de despliegue: el pack esta en formato Basalt version 2 y no se documentan alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen4-35b-A3B-Coder-NVFP4-Basalt
- Checkpoint companion: https://huggingface.co/Shockem/Qwen4-35b-A3B-Coder-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Apoyo al autor (Ko-fi): https://ko-fi.com/V7W82CRCIY
