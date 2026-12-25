# open-athena/Marin-Snowball-67B-A2B-v0.2

## Resumen

Marin Snowball 67B-A2B v0.2 es un punto de control experimental de un modelo de lenguaje de tipo Mixture of Experts (Grug MoE) con 67.000 millones de parámetros totales y 2.000 millones activos, desarrollado por open-athena dentro del ecosistema Marin. Se trata del checkpoint seleccionado (paso global 40) de una campaña de posentrenamiento que combina SFT empaquetado con contexto largo, una fase de FTPO denominada Dr. Doom y 50 pasos de RLVR multidominio, orientada a corregir los bucles repetitivos en dominios matemáticos y de razonamiento.

El modelo destaca por su ventana de contexto nativa de 262.144 tokens, el uso de 256 expertos y un proceso de entrenamiento reforzado con RLVR sobre conjuntos como POLARIS-53K, Nemotron Reasoning Gym v11, Dolci Precise IF y SWE-Smith. Según la model card, el checkpoint obtiene una puntuación media del 34,88 % en el conjunto de 23 benchmarks de la política de diciembre de Marin, frente al 30,53 % de la versión v0.1 y el 26,84 % del checkpoint inicial de Arm A.

Su relevancia reside en documentar de forma pública y reproducible la cadena completa de posentrenamiento, los informes de W&B y la selección de checkpoints, algo poco habitual en modelos de esta escala. No obstante, el propio autor lo cataloga como artefacto de investigación sin evaluar ni asegurar para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grug MoE (Mixture of Experts, transformador de 256 expertos) |
| Parámetros totales | 67B (dato de la model card; el recuento del Hub no está verificado) |
| Parámetros activos | 2B |
| Longitud de contexto | 262.144 tokens nativos (evaluado con max_model_len=131072) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Grug MoE con 256 expertos, 67.000 millones de parámetros totales y 2.000 millones activos, con una ventana de contexto nativa de 262.144 tokens. Los pesos están en bf16 y el repositorio ocupa 134,2 GB.

El entrenamiento se organiza en varias etapas. La base parte de un preentrenamiento seguido de un SFT 10/05 y de un enfriamiento ("cooldown") de 10 billones de tokens. Después se aplica el SFT de Arm A en 16 nodos (128 H100), con empaquetado a 262K y sustitución de la reproducción web ruidosa por libros pre-1929 de Common Pile y libros completos de la Library of Congress (12,17B tokens limpios, 2,23B posiciones de replay, 655 actualizaciones). A continuación se ejecuta la fase Dr. Doom FTPO online (paso 4), orientada a los dominios que presentaban bucles, y finalmente 50 pasos de RLVR multidominio en 256 H100 con el sidecar de cierre estructural `#115`.

Los datos de RLVR incluyen POLARIS-53K, Nemotron Reasoning Gym v11, Dolci Precise IF con el arreglo `#13485` y SWE-Smith (solo base). La fase FTPO redujo la tasa de bucles exactos en math16k del 20,12 % al 0,59 % y en panel32k del 25,00 % al 5,73 %. El criterio de selección fue la puntuación acumulada en ejecución sobre las 12 tareas `eval/*` entre 24 checkpoints evaluados.

## Capacidades

- Generación de texto conversacional en una ventana de hasta 262.144 tokens.
- Razonamiento matemático avanzado: MATH-500 (97,1 %) y AIME24 (100,0 %) en las métricas de ejecución del paso 40.
- Generación de código: HumanEval+ (91,7 %) y SWE-bench Verified (33,3 %).
- Razonamiento agéntico en 6 benchmarks de agentes, con un barrido limpio 6/6 según la model card.
- Llamada a funciones: BFCL-Parity (80,0 %).
- Segoimiento de instrucciones: IFBench (50,0 %) e IFEval (66,7 %).
- Evaluación en tareas tabulares y de razonamiento estructurado (OpenThoughts-TBLite, 22,1 %).
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento matemático de precisión: el modelo usa su contexto de 262K para resolver problemas largos con derivaciones extensas, alcanzando el 100 % en AIME24 en las métricas internas.
- Generación de código en pipelines de integración continua: con HumanEval+ al 91,7 % y soporte de llamada a funciones, puede integrarse en tareas de revisión y generación asistida.
- Agentes de software con SWE-bench: el 33,3 % en SWE-bench Verified permite usarlo en prototipos de resolución de incidencias sobre repositorios.
- Análisis de documentos largos: su ventana de 262.144 tokens, entrenada con libros completos y contexto empaquetado, lo hace adecuado para resúmenes y recuperación sobre documentos extensos.
- Seguimiento de instrucciones complejas: útil en tareas de formato estricto y respuestas estructuradas en dominios de investigación.
- Razonamiento tabular y científico: puede aplicarse a preguntas sobre tablas y datos estructurados mediante su evaluación en OpenThoughts-TBLite.
- Evaluación de investigación y reproducción de posentrenamiento: sirve como referencia para studiar RLVR y FTPO en MoE a gran escala.

## Benchmarks y rendimiento

Evaluación de la política de diciembre de Marin bajo `marin-2026-12-10` y a `max_model_len=131072` en 4x H100:

| Benchmark | Snowball v0.2 (paso 40) | Snowball v0.1 | Inicio de Arm A | Delta vs. v0.1 | Delta vs. Arm A |
|---|---:|---:|---:|---:|---:|
| Media de 23 benchmarks | 34,88 % | 30,53 % | 26,84 % | +4,35 pp | +8,04 pp |
| `arc-agi-2` | 2,08 % | no disponible | no disponible | no disponible | no disponible |
| Metas de la model card: MATH-500 (ejecución) | 97,1 % | no disponible | no disponible | no disponible | no disponible |
| Metas de la model card: AIME24 (ejecución) | 100,0 % | no disponible | no disponible | no disponible | no disponible |
| Metas de la model card: HumanEval+ (ejecución) | 91,7 % | no disponible | no disponible | no disponible | no disponible |
| Metas de la model card: BFCL-Parity | 80,0 % | no disponible | no disponible | no disponible | no disponible |
| Metas de la model card: SWE-bench Verified | 33,3 % | no disponible | no disponible | no disponible | no disponible |
| Metas de la model card: OpenThoughts-TBLite | 22,1 % | no disponible | no disponible | no disponible | no disponible |
| Metas de la model card: IFBench / IFEval | 50,0 % / 66,7 % | no disponible | no disponible | no disponible | no disponible |
| Agentes (media) | superior a v0.1 (+5,43 pp) | no disponible | no disponible | no disponible | no disponible |
| Cambio de chat (media vs. Arm A) | +10,51 pp | no disponible | no disponible | no disponible | no disponible |

En ejecución, el paso 40 obtuvo una suma acumulada de 7,9655 (+1,8928 frente al paso 2) y `eval/all` de 0,780, con una tasa de parada por longitud del 10,0 %. En la comparativa con 23 benchmarks el modelo registró 16 victorias, 2 empates y 5 derrotas frente a v0.1, y 17 victorias, 1 empate y 5 derrotas frente a Arm A.

## Requisitos de hardware

- VRAM estimada: el repo de 134,2 GB en bf16 implica al menos 134 GB solo para los pesos, más memoria para KV y buffers. Con cuantización no hay cartas oficiales publicadas.
- GPU recomendadas: la evaluación se realizó en 4x H100 con `TP1/DP4` y `--enable-expert-parallel`.
- GPU de consumo: no disponible; con 67B totales y 2B activos el despliegue en una única GPU de consumo no es realista sin cuantización agresiva no documentada.
- Opciones de despliegue: el autor cita `max_model_len=131072` y paralelismo experto, lo que apunta a motores compatibles con transformers y expert parallel. No se especifican vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Media de evaluación | Licencia |
|---|---|---|---|---|
| Marin Snowball 67B-A2B v0.2 | 67B / 2B | 262.144 | 34,88 % (23 benchmarks) | openmdw-1.1 |
| Marin Snowball 67B-A2B v0.1 | 67B / 2B | no disponible | 30,53 % | no disponible |
| Inicio de SFT de Arm A | 67B / 2B | no disponible | 26,84 % | no disponible |

No se han identificado otras alternativas comparables con datos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que es un artefacto de investigación no evaluado ni asegurado, y que su uso en producción es bajo propio riesgo.
- Tasa de parada por longitud del 10,0 % en las métricas de ejecución: riesgo de truncamiento en respuestas muy largas.
- Rendimiento bajo en evaluación de AGI: `arc-agi-2` al 2,08 %.
- Benchmark de sistema de agentes por debajo del 35 % en SWE-bench Verified.
- Idiomas soportados no documentados: no hay garantía multilingüe.
- Sesgos no evaluados ni reportados en la documentación disponible.
- Riesgo de alucinación no cuantificado en la información. La licencia openmdw-1.1 condiciona el uso comercial; conviene revisar sus términos antes de desplegar.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- [Hugging Face: open-athena/Marin-Snowball-67B-A2B-v0.2](https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.2)
- [Hugging Face: Marin Snowball 67B-A2B v0.1](https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.1)
- [Logbook marin-community/marin-logbooks#134](https://github.com/marin-community/marin-logbooks/issues/134)
- [Marin#9691](https://github.com/marin-community/marin/issues/9691)
- [Preset SFT: snowball_sft.py](https://github.com/marin-community/marin/blob/4700d71f9d9297d1847fd096f8235e7ca9757c15/experiments/post_training/snowball_sft.py)
- [Manifiesto de replay Arm A](https://github.com/marin-community/marin/tree/17dfba6f486)
- [Preset FTPO: snowball_doom_ftpo.py](https://github.com/marin-community/marin/blob/ba65601151a/experiments/post_training/snowball_doom_ftpo.py)
- [Preset RLVR: snowball_rlvr.py](https://github.com/marin-community/marin/blob/ba65601151a/experiments/post_training/snowball_rlvr.py)
- [Tareas RLVR: snowball_rlvr_tasks.py](https://github.com/marin-community/marin/blob/ba65601151a/experiments/post_training/snowball_rlvr_tasks.py)
- [PR marin#13849](https://github.com/marin-community/marin/pull/13849)
- [PR marin#13848](https://github.com/marin-community/marin/pull/13848)
- [Informe W&B Arm A SFT](https://wandb.ai/nyu-dice-lab/snowball-sft-scaling/reports/Marin-Snowball-67B-A2B-v0.2-%E2%80%94-Arm-A-SFT-(Packed-Long-Context-Replay-Swap,-262K)--VmlldzoxODQ3NDEwNA==)
- [Run W&B SFT](https://wandb.ai/nyu-dice-lab/snowball-sft-scaling/runs/packed-longctx-swap-262k-16node-2026.12.19.1-50aec3b7f0ee)
- [Informe W&B RLVR](https://wandb.ai/marin-community/snowball-arm-a-rlvr/reports/Marin-Snowball-67B-A2B-v0.2-%E2%80%94-Multi-Domain-RLVR-(Steps-1%E2%80%9350,-Step-40-Selected)--VmlldzoxODQ3NDEwMw==)
- [Lineage RLVR: aba66e6ae6bf](https://wandb.ai/marin-community/snowball-arm-a-rlvr/runs/aba66e6ae6bf)
- [Lineage RLVR: a3d88bed7963](https://wandb.ai/marin-community/snowball-arm-a-rlvr/runs/a3d88bed7963)
- [Lineage RLVR: af0807a8c045](https://wandb.ai/marin-community/snowball-arm-a-rlvr/runs/af0807a8c045)
- [Run FTPO stage 1](https://wandb.ai/marin-community/snowball-doom-ftpo/runs/a55d38ddaf52)
- [Run FTPO stage 2](https://wandb.ai/marin-community/snowball-doom-ftpo/runs/aaccc0b2fc38)
