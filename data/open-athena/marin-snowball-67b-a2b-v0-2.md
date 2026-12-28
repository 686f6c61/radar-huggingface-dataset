# open-athena/Marin-Snowball-67B-A2B-v0.2

## Resumen

Marin Snowball 67B-A2B v0.2 es un artefacto de investigación de tipo Mixture-of-Experts (MoE) publicado por open-athena, derivado de la familia Marin Snowball. El modelo tiene 67.000 millones de parámetros totales con 2.000 millones activos por token, arquitectura denominada Grug MoE con 256 expertos y una ventana de contexto nativa de 262.144 tokens en precisión bf16 (134 GB de pesos).

El checkpoint seleccionado es el paso global 40 de una campaña de RLVR multidominio de 50 pasos, precedida por una fase de SFT empaquetado a 262K en 16 nodos (128 H100) y una etapa de FTPO en línea. Responde a un problema concreto de los modelos MoE de este tamaño: la tendencia al bucle degenerativo en dominios matemáticos y de razonamiento prolongado, que la fase FTPO reduce de forma medible (del 20,12 % al 0,59 % en la tasa de bucle de cola en `math16k`).

Su relevancia radica en que el autor publica la traza completa de entrenamiento y evaluación, con 23 benchmarks evaluados y comparaciones directas frente a v0.1 y frente al checkpoint SFT de partida, lo que permite auditar el efecto real de cada etapa de post-entrenamiento. El propio autor lo declara un artefacto de investigación no probado en producción y sin garantías de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grug MoE (mixture-of-experts), transformer disperso con 256 expertos |
| Parametros totales | 67.000 millones |
| Parametros activos | 2.000 millones |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en bf16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un MoE disperso de la familia Grug MoE con 256 expertos, 67B parámetros totales y 2B activos por token. El contexto nativo es de 262.144 tokens. Los pesos de referencia ocupan 134 GB en bf16. Sobre esta base, el post-entrenamiento se organiza en tres etapas documentadas:

1. **SFT Arm A en contexto largo empaquetado** (`packed-longctx-swap-262k-16node/2026.12.19.1`, paso 654): 16 nodos (128 H100) a 262K, sustituyendo el replay de web ruidoso por Common Pile descontaminado (US Books pre-1929) y libros completos de la Library of Congress. Supone 12.170 millones de tokens limpios, 2.230 millones de posiciones de replay efectivas y 655 actualizaciones.
2. **Dr. Doom FTPO en línea** (paso 4 del linaje): dos etapas (`doom-math-16k` y `doom-mixed-16k`, paso 15), siguiendo el diseño de `marin#9691`, orientadas a los dominios que provocaban bucles en Arm A (matemáticas, QA de ciencia, seguimiento de instrucciones). Reduce la tasa de bucle de cola exacta en `math16k` del 20,12 % al 0,59 % (-97,1 %) y en `panel32k` del 25,00 % al 5,73 % (-77,1 %).
3. **RLVR multidominio de 50 pasos** sobre 256 H100 (`arm-a-rlvr@2026.12.22.1`), con los conjuntos POLARIS-53K, Nemotron Reasoning Gym v11, Dolci Precise IF (con el arreglo `#13485`) y SWE-Smith solo en su parte base, más un sidecar de cierre estructural (`#115`, `reasoning_span.penalty=0.0`). El checkpoint publicado es el paso 40, elegido por la regla de mayor puntuación acumulada en las 12 tareas `eval/*` sobre los 24 checkpoints evaluados (pasos 2 a 50, empates a favor del paso posterior).

El proceso de RLVR emplea recompensas verificables (math, código, IF) y no se documenta una etapa separada de RLHF con modelo de recompensa. La evaluación se sirve con `max_model_len=131072` sobre 4x H100 con `TP1/DP4` y `--enable-expert-parallel`.

## Capacidades

- Generación de texto conversacional de uso general en dominios de chat, matemáticas, ciencia, código e instrucciones.
- Razonamiento matemático de competición: `MATH-500` al 97,1 % y `AIME24` al 100,0 % en las métricas dentro del entrenamiento en el paso 40.
- Generación de código con validación en ejecución: `HumanEval+` al 91,7 % en la misma evaluación interna.
- Uso de herramientas y function calling: `BFCL-Parity` al 80,0 % en la evaluación interna del paso 40.
- Razonamiento agente y multiturno: barrido completo (6 de 6) en los benchmarks de agente del protocolo de diciembre, con una mejora de 5,43 puntos porcentuales en la media de agente frente a v0.1.
- Resolución de tareas de ingeniería de software a nivel de repositorio: `SWE-bench Verified` al 33,3 % en la evaluación interna.
- Seguimiento preciso de instrucciones: `IFBench` al 50,0 % e `IFEval` al 66,7 % en la evaluación interna.
- Razonamiento tabular: `OpenThoughts-TBLite` al 22,1 % en la evaluación interna.
- Contexto largo real de hasta 262K tokens en el modelo base, con SFT empaquetado a 262K y evaluación servida a 131K.
- Capacidad multilingüe: no disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Evaluación de investigación sobre post-entrenamiento MoE: el modelo es el estado final de una campaña con tres fases (SFT a 262K, FTPO y RLVR) y trazas públicas de W&B, por lo que sirve para reproducir cómo cada fase mueve las métricas de matemáticas, código y agente.
- Razonamiento matemático en entornos de verificación simbólica: con `MATH-500` al 97,1 % y `AIME24` al 100,0 % en la evaluación interna del paso 40, es utilizable para generar soluciones candidatas que un verificador simbólico filtre después.
- Asistente de código con ejecución de tests: la combinación de `HumanEval+` al 91,7 % y soporte de tool calling (`BFCL-Parity` 80,0 %) permite insertarlo en bucles donde genere parches y ejecute una batería de pruebas.
- Tareas de agente multietapa: el barrido 6 de 6 en benchmarks de agente a lo largo de las 23 pruebas del protocolo de diciembre lo hace apto para flujos con varias llamadas a herramientas, siempre con supervisión humana dado el estado de artefacto de investigación.
- Procesamiento de documentos largos: el contexto nativo de 262K tokens permite ingerir libros completos o repositorios enteros sin troceado agresivo, útil para resumen estructurado y extracción de datos sobre documentos extensos.
- Exploración de SWE de baja exigencia: con `SWE-bench Verified` en el 33,3 %, puede emplearse para triaje de incidencias y borradores de parches que un desarrollador revise antes de fusionar, no para envío automático.
- Generación de datos sintéticos para destilación: dado que su linaje de RLVR está documentado, sirve como generador de soluciones etiquetadas en dominios de matemáticas e instrucciones, filtradas por el verificador correspondiente.

## Benchmarks y rendimiento

El autor publica dos baterías distintas. Conviene no mezclarlas: la primera es una evaluación interna en curso (12 tareas `eval/*`, 24 checkpoints evaluados durante el RLVR) y la segunda es la evaluación de diciembre de 23 benchmarks (23 de 23 completados) con jueces definidos. Los datos disponibles son:

**Rendimiento en marcha durante el RLVR (paso 40 seleccionado):**

| Metrica | Valor |
|---|---|
| Suma acumulada de las 12 tareas `eval/*` | 7,9655 (+1,8928 frente al paso 2: 6,0727) |
| `eval/all` | 0,780 (+9,0 pp frente al paso 2) |
| `MATH-500` | 97,1 % |
| `AIME24` | 100,0 % |
| `HumanEval+` | 91,7 % |
| `BFCL-Parity` | 80,0 % |
| `SWE-bench Verified` | 33,3 % |
| `OpenThoughts-TBLite` | 22,1 % |
| `IFBench` | 50,0 % |
| `IFEval` | 66,7 % |
| Tasa de parada por longitud | 10,0 % |

**Bateria de diciembre (23 benchmarks, `marin-2026-12-10` y `marin-2026-12-10-together`):**

| Modelo | Media de 23 benchmarks | V / E / D frente a v0.1 | Media de agente | Media de chat |
|---|---|---|---|---|
| Marin Snowball 67B-A2B v0.2 | 34,88 % | 16 / 2 / 5 | +5,43 pp frente a v0.1 | no disponible |
| Marin Snowball 67B-A2B v0.1 | 30,53 % | referencia | referencia | no disponible |
| Checkpoint SFT de partida (Arm A) | 26,84 % | 17 / 1 / 5 | no disponible | +10,51 pp frente al SFT |

El texto de la model card indica que v0.2 supera a v0.1 en 4,35 pp y al checkpoint SFT de Arm A en 8,04 pp, con barrido limpio en los seis benchmarks de agente. La evaluación se realizó con `max_model_len=131072` sobre 4x H100 en configuración `TP1/DP4` con `--enable-expert-parallel`. No se aportan comparativas con modelos externos a la familia.

## Requisitos de hardware

- El repo pesa 134,2 GB y los pesos de referencia están en bf16, lo que corresponde al checkpoint de 67B parámetros totales documentado por el autor. Para el despliegue nativo hace falta repartir esos 134 GB entre la memoria de las GPU o usar intercambio a memoria del host.
- La evaluación del autor se ejecutó sobre 4x H100 (80 GB cada una) con tensor parallel 1 y data parallel 4, además de `--enable-expert-parallel`, a `max_model_len=131072`. Esa es la configuración mínima documentada.
- Con 2B parámetros activos por token, el coste por token es bajo en cómputo, pero la memoria exige almacenar los 256 expertos y por tanto no cabe en una GPU de consumo en bf16.
- Opciones de despliegue: el autor no documenta receta de vLLM, llama.cpp, Ollama ni TGI en la información disponible. El etiquetado `endpoints_compatible` sugiere compatibilidad con endpoints gestionados estándar, pero no se detalla el motor.
- No se publican cifras de latencia ni de throughput (tokens por segundo) para esta configuración.
- No se dispone de cuantizaciones publicadas (GGUF, AWQ, GPTQ) en el repo, por lo que no es posible estimar en la información disponible un despliegue en consumer GPU tipo RTX 4090 sin cuantizar los pesos por cuenta propia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media de 23 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marin Snowball 67B-A2B v0.2 | 67B totales / 2B activos (MoE, 256 expertos) | 262.144 tokens | 34,88 % | openmdw-1.1 | Hugging Face, `open-athena/Marin-Snowball-67B-A2B-v0.2` |
| Marin Snowball 67B-A2B v0.1 | 67B totales / 2B activos (misma familia) | no disponible en la informacion | 30,53 % | openmdw-1.1 | Hugging Face, `open-athena/Marin-Snowball-67B-A2B-v0.1` |
| Checkpoint SFT de partida (Arm A) | 67B totales / 2B activos | 262.144 tokens | 26,84 % | no disponible en la informacion | `open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05` |
| Modelos externos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no ofrece comparaciones con modelos de otros proveedores; la única comparación disponible es lineal, dentro de la propia familia Snowball/Marin.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un "research artifact": no ha sido debidamente probado ni evaluado y no es necesariamente seguro. El uso en producción es bajo cuenta y riesgo.
- Riesgo de bucle degenerativo: aunque la fase FTPO reduce la tasa de bucle de cola del 20,12 % al 0,59 % en `math16k` y del 25,00 % al 5,73 % en `panel32k`, el problema no solo desaparece. La tasa de parada por longitud en el paso 40 sigue siendo del 10,0 %, lo que implica generaciones que terminan por longitud y no por fin natural.
- Riesgo de alucinación habitual en dominios no cubiertos por el RLVR (el entrenamiento se concentra en matemáticas, QA de ciencia, seguimiento de instrucciones y SWE base); fuera de esos dominios no hay evidencia de robustez.
- Los datos de `AIME24` (100,0 %) y `MATH-500` (97,1 %) proceden de la evaluación en marcha del entrenamiento, no de la batería independiente de diciembre, por lo que deben tratarse con cautela.
- Idiomas soportados no documentados: no se puede asumir buen rendimiento más allá de la inglesa predominante en los datos de instrucción descritos.
- La evaluación se sirvió a 131.072 tokens aunque el contexto nativo es de 262.144, así que no hay verificación pública del rendimiento real a la longitud máxima.
- El abundante uso de datos con juez (`DeepSeek-V4.1-Flash-1017`) para los ocho benchmarks con juez introduce dependencia de un modelo externo en la medición; las puntuaciones no son de verificación automática.
- Licencia openmdw-1.1: hay que consultar los términos antes de uso comercial; el autor no detalla restricciones adicionales en la información disponible.
- El recuento de parámetros aparece marcado como no verificado en los metadatos de Hugging Face; las cifras de tamaño provienen de la model card del autor, no de una comprobación independiente.
- No hay cuantizaciones oficiales publicadas, lo que limita el despliegue fuera de infraestructura con GPUs de centro de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.2
- Modelo v0.1: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.1
- Checkpoint SFT de partida: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05
- Informe de campaña (logbook): https://github.com/marin-community/marin-logbooks/issues/134
- Issue de diseño de FTPO: https://github.com/marin-community/marin/issues/9691
- Informe W&B de SFT Arm A: https://wandb.ai/nyu-dice-lab/snowball-sft-scaling/reports/Marin-Snowball-67B-A2B-v0.2-%E2%80%94-Arm-A-SFT-(Packed-Long-Context-Replay-Swap,-262K)--VmlldzoxODQ3NDEwNA==
- Ejecución W&B de SFT Arm A: https://wandb.ai/nyu-dice-lab/snowball-sft-scaling/runs/packed-longctx-swap-262k-16node-2026.12.19.1-50aec3b7f0ee
- Informe W&B de RLVR multidominio: https://wandb.ai/marin-community/snowball-arm-a-rlvr/reports/Marin-Snowball-67B-A2B-v0.2-%E2%80%94-Multi-Domain-RLVR-(Steps-1%E2%80%9350,-Step-40-Selected)--VmlldzoxODQ3NDEwMw==
- Linaje RLVR en W&B: https://wandb.ai/marin-community/snowball-arm-a-rlvr/runs/aba66e6ae6bf
- Ejecuciones FTPO: https://wandb.ai/marin-community/snowball-doom-ftpo/runs/a55d38ddaf52
- Preset SFT: https://github.com/marin-community/marin/blob/4700d71f9d9297d1847fd096f8235e7ca9757c15/experiments/post_training/snowball_sft.py
- Preset FTPO: https://github.com/marin-community/marin/blob/ba65601151a/experiments/post_training/snowball_doom_ftpo.py
- Preset RLVR: https://github.com/marin-community/marin/blob/ba65601151a/experiments/post_training/snowball_rlvr.py
- Tareas RLVR: https://github.com/marin-community/marin/blob/ba65601151a/experiments/post_training/snowball_rlvr_tasks.py
- Pull request de evaluacion y documentacion: https://github.com/marin-community/marin/pull/13848
- Pull request de presets: https://github.com/marin-community/marin/pull/13849
