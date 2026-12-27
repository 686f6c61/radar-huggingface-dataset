# SlowGuess/ABForge-Qwen3-8B-RL

## Resumen

ABForge-Qwen3-8B-RL es la variante de ablacion solo-RL del modelo ABForge, desarrollado por SlowGuess y presentado en el paper "ABForge: Post-Training for Paper-Grounded Ablation Design". El modelo recibe la metodologia de un articulo cientifico con su contenido de ablacion eliminado y debe proponer los objetivos de ablacion a investigar y disenar un plan experimental riguroso para cada uno, ambas tareas desde un unico checkpoint.

Se trata de un ajuste fino derivado de Qwen/Qwen3-8B (8.190.735.360 parametros totales) en el que se ha aplicado GRPO guiado por rubrica directamente sobre el modelo base durante 200 actualizaciones, sin arranque en caliente mediante SFT. El entrenamiento mezcla en proporcion 1:1 las dos tareas (30.000 papers para cada una, disjuntos del conjunto de SFT) y enruta cada rollout a la recompensa de su tarea segun `data_source`.

Su relevancia es metodologica: sirve como fila de control de la ablacion de post-entrenamiento del paper, mostrando que GRPO por si solo mejora ambas tareas respecto al modelo base sin sacrificar una por la otra, mientras que el modelo principal ABForge-Qwen3-8B (SFT seguido de GRPO) obtiene los mejores resultados. La longitud de contexto de este ajuste no esta documentada de forma independiente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-8B); detalles de atencion y capas no disponibles en esta ficha |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible para este ajuste (depende de Qwen/Qwen3-8B) |
| Tipos de cuantizacion | No disponible (repo publicado en safetensors; se usa `--dtype bf16` en el codigo de evaluacion) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Arquitectura heredada de Qwen/Qwen3-8B: transformer decoder-only denso con 8.190.735.360 parametros. La innovacion relevante no esta en la arquitectura, sino en la fase de post-entrenamiento: el modelo se obtiene aplicando GRPO guiado por rubrica durante 200 actualizaciones directamente sobre el checkpoint base, sin etapa previa de SFT. Las dos tareas se mezclan 1:1 y cada rollout se enruta a la recompensa correspondiente mediante `data_source`.

Los datos provienen de SlowGuess/abforge-data, una tabla con una fila por paper construida con un pipeline semiautomatico con auditoria en el bucle sobre articulos de venues de ML, NLP y CV. Este modelo usa las filas marcadas `in_rl_task1` e `in_rl_task2` (30.000 papers por tarea, disjuntas del pool de SFT). Los papers del benchmark no llevan flag de entrenamiento, por lo que segun el autor no pueden filtrarse al entrenamiento. El modelo espera plantillas de prompt concretas del repositorio de codigo y estructura de salida acotada por marcadores de cierre (`</Result>` para la tarea 1, `</Proposed_Plan>` para la tarea 2). No se documenta el uso de DPO, datos sinteticos adicionales ni optimizaciones de decodificacion especulativa.

## Capacidades

- Identificacion de objetivos de ablacion (tarea 1): dado el metodo de un paper sin su seccion de ablacion, propone que ablaciones debe investigar.
- Sintesis de planes experimentales (tarea 2): disena un plan de experimentos controlado para cada objetivo de ablacion.
- Razonamiento cientifico orientado a diseno experimental y verificacion.
- Generation de texto conversacional en ingles (pipeline `text-generation`).
- Salida estructurada con etiquetas de cierre especificas de cada tarea, compatible con evaluadores por rubrica.
- Capacidades generales del Qwen3-8B base (razonamiento, codigo, matematicas): no evaluadas especificamente en esta ficha; el modelo esta ajustado para las dos tareas descritas.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en el material disponible.
- Multilingue: solo ingles declarado en la model card.

## Casos de uso

- Revision sistematica de papers para comites de programa o equipos de I+D: introduciendo la metodologia de un articulo, el modelo propone las ablaciones que faltan y un plan para cada una, lo que acelera la deteccion de experimentos ausentes antes de la revision.
- Asistencia a autores en la redaccion de la seccion de ablaciones: dado el metodo descrito, genera un borrador de objetivos de ablacion y diseno experimental que el autor puede validar y adaptar.
- Reproduccion y verificacion de resultados: el plan propuesto detalla controles y comparaciones, util para auditar si un paper justifica sus conclusiones con las ablaciones adecuadas.
- Extraccion estructurada en pipelines de analisis bibliografico: la salida acotada por `</Result>` y `</Proposed_Plan>` facilita el parseo automatico en lotes sobre colecciones de articulos.
- Experimentos de investigacion sobre post-entrenamiento: como fila de control RL-only de la ablacion del paper, sirve para comparar el efecto de GRPO frente a SFT y frente a SFT seguido de GRPO.
- Generacion de hipotesis de investigacion para laboratorios: a partir de un metodo existente, el modelo sugiere que variaciones experimentales merecen explorarse.
- Evaluacion con LLM-as-a-Judge: integrable en pipelines con evaluador automatico por rubrica (el autor usa `claude-sonnet-4-6` en su evaluacion).

## Benchmarks y rendimiento

Ablation-Eval con evaluacion automatica LLM-as-a-Judge por rubrica (`eval/ablationbench_200.jsonl`, 200 papers, juez `claude-sonnet-4-6`). Tarea 1: identificacion de objetivos de ablacion (`paper_score`). Tarea 2: sintesis de experimentos de ablacion (`design_score`, multiplicado por 100).

| Modelo | Tarea 1 | Tarea 2 |
|---|---|---|
| Qwen3-8B (base) | 44.4 | 43.4 |
| ABForge-Qwen3-8B-SFT (solo SFT) | 30.7 | 52.2 |
| ABForge-Qwen3-8B-RL (este modelo, solo RL) | 52.2 | 54.9 |
| ABForge-Qwen3-8B (SFT → GRPO) | 55.9 | 62.4 |

Segun el autor, GRPO por si solo ya mejora ambas tareas sobre el modelo base y, a diferencia del SFT, no intercambia rendimiento entre tareas. El arranque en caliente desde el checkpoint SFT aporta +3.7 en tarea 1 y +7.5 en tarea 2 respecto a este modelo. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no documentada en el material; con 8.190.735.360 parametros, en bf16 el peso ocupa aproximadamente 16,4 GB, por lo que la inferencia requiere al menos ~16 GB de VRAM mas el coste de KV cache para respuestas de hasta 5.120 tokens nuevos (configuracion de evaluacion del autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, encajan GPUs con 24 GB o mas (RTX 4090, L40S, A6000) en bf16, y A100/H100 para mayor margen y throughput; el script de evaluacion usa `--device-map auto` y `--dtype bf16`, admitiendo reparto entre varias GPUs.
- Consumer GPU: cabe en bf16 en una RTX 4090 de 24 GB; en GPUs con menos VRAM solo seria viable con cuantizacion, que no esta documentada para este checkpoint.
- Despliegue: `transformers` es la libreria declarada; el repo es compatible con text-generation-inference y endpoints (tags `text-generation-inference`, `endpoints_compatible`). Tambien puede servirse mediante vLLM o llama.cpp si se generan los pesos en los formatos admitidos, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea 1 | Tarea 2 | Licencia |
|---|---|---|---|---|---|
| ABForge-Qwen3-8B-RL (este) | 8.190.735.360 | No disponible | 52.2 | 54.9 | Apache-2.0 |
| Qwen3-8B (base) | 8.190.735.360 | No disponible en esta ficha | 44.4 | 43.4 | Apache-2.0 (según modelo base) |
| ABForge-Qwen3-8B-SFT | No disponible | No disponible | 30.7 | 52.2 | Apache-2.0 |
| ABForge-Qwen3-8B (SFT → GRPO) | No disponible | No disponible | 55.9 | 62.4 | Apache-2.0 |

## Limitaciones y advertencias

- Solo ingles: la model card declara `en` como unico idioma, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: el modelo propone ablaciones y planes experimentales; pueden ser plausibles pero no fundamentados en el paper original. Requiere validacion humana.
- Dependencia de plantillas: fue entrenado con las plantillas de prompt del repositorio de codigo y el evaluador espera la estructura de salida correspondiente; usar otras plantillas puede degradar el rendimiento.
- Verificacion manual: en la prueba completa del corte de los marcadores de cierre (`</Result>`, `</Proposed_Plan>`) y la decodificacion voraz (`--temperature 0.0`).
- Al ser una variante de ablacion de investigacion, con 60 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion externa; se recomienda el modelo principal ABForge-Qwen3-8B (SFT → GRPO), que obtiene mejores resultados en ambas tareas.
- Licencia Apache-2.0: permite uso comercial, siempre que se cumplan las obligaciones de atribucion y aviso.
- El aria de los parametros de contexto heredados de Qwen3-8B no se detalla en la documentacion de este ajuste; conviene consultar la model card del modelo base.
- Sesgos conocidos: no se documenta un analisis especifico de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/SlowGuess/abforge-data
- Repositorio de codigo: https://github.com/SlowGuess/Abforge_1
- Coleccion ABForge: https://huggingface.co/collections/SlowGuess/abforge-6a2ac561d0e97f11e409dd75
- Modelo publicado (SFT → GRPO): https://huggingface.co/SlowGuess/ABForge-Qwen3-8B
- Checkpoint SFT: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-SFT
- Paper (enlace en la model card, actualmente marcador de posicion): https://arxiv.org/abs/XXXX.XXXXX
