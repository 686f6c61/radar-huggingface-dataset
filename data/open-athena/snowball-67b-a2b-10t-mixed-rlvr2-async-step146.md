# open-athena/Snowball-67B-A2B-10T-Mixed-RLVR2-Async-Step146

## Resumen

Snowball-67B-A2B-10T-Mixed-RLVR2-Async-Step146 es un checkpoint de investigación publicado por open-athena (linaje Marin) resultante de un entrenamiento de aprendizaje por refuerzo con verificación (RLVR) sobre el modelo base Grug-67B-A2B-Datakit-SFT-262K. Se trata de la exportación a Hugging Face del checkpoint de optimizador 146 de la línea asíncrona con staleness acotado ("bounded-staleness") de septiembre de 2026, dentro de una campaña de RL mixta multidominio sobre 10 billones de tokens de datos. El modelo es un MoE de 67.078.882.816 parámetros totales con arquitectura etiquetada como `grug_moe` y backend Megatron.

El interés de esta ficha no reside en un modelo listo para producción, sino en un artefacto de investigación que documenta el proceso de RL asíncrono: el autor declara explícitamente que el checkpoint 140 fue el pico real de la pasada de entrenamiento RLVR2 (pass@16 de 0,666015625) y que se perdió en una purga de checkpoints, por lo que el step 146 es el mejor checkpoint completo retenido, con pass@16 de 0,63671875 y un holdout avg_score/pass@1 de 0,4625/0,37. Además, el autor advierte que la validación de RLVR2 no mejoró sobre la región más fuerte de RLVR1.

La relevancia actual es metodológica: documenta técnicas de RL asíncrono (RLOO-N, staleness máximo 2, TIS, router replay, TITO) aplicadas a un MoE de 67B con ventana de 32K, y publica artefactos de experimento y curvas de recompensa por dominio. No hay información sobre licencia, idiomas ni benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `grug_moe`), backend Megatron |
| Parametros totales | 67.078.882.816 |
| Parametros activos | A2B (activos por token no especificados en la informacion; el sufijo A2B sugiere aproximadamente 2B activos, dato no confirmado) |
| Longitud de contexto | 32K (ventana usada en entrenamiento RL) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts (MoE) de 67B parámetros totales con nomenclatura A2B, entrenado con el backend Megatron. El checkpoint deriva de un SFT previo (Grug-67B-A2B-Datakit-SFT-262K-2026.09.11) y se ha sometido a una campaña de RLVR (reinforcement learning with verifiable rewards) en dos fases: RLVR1 y RLVR2, sin rebarajado de datos entre ambas. El entrenamiento RLVR2 se ejecutó en 64 GPUs H100 con batch size 512, 16 rollouts por prompt, ventana de 32K y decodificación con TITO (token-in-token-out). El algoritmo es RLOO-N con staleness máximo 2, TIS (truncated importance sampling) y router replay para reproducir el enrutamiento del MoE entre el generador y el entrenador.

La innovación principal es la infraestructura de RL asíncrono con staleness acotado: los rollouts se generan en workers de inferencia desacoplados y el entrenador tolera hasta 2 versiones de retraso, compensando con importance sampling truncado. La model card menciona además una sobrecarga temprana del puente de inferencia local y que el conjunto de holdout fue enmendado tras eliminar LiveCodeBench. El autor reporta que la validación de RLVR2 no superó la mejor región de RLVR1, lo que convierte este checkpoint en una referencia de proceso más que en un resultado final optimizado.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos derivados del entrenamiento SFT y RLVR.
- Razonamiento con verificación en dominios mixtos (la campaña se denomina "mixed-domain RLVR"), incluyendo presumiblemente matemáticas y código, aunque la composición exacta de dominios no está detallada en la información disponible.
- Capacidad de código: el conjunto de holdout incluía LiveCodeBench antes de ser eliminado, lo que indica evaluación en generación de código.
- Ventana de contexto de 32K tokens para conversaciones y tareas de contexto largo.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, visión, audio ni modo thinking explícito.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en RL asíncrono: el checkpoint sirve como referencia reproducible para estudiar el efecto del staleness (máximo 2) y del importance sampling truncado en MoE de gran escala, comparando con los artefactos públicos del experimento.
- Estudio de dinámica de recompensas por dominio: las curvas animadas de recompensa RLVR1 publicadas por el autor permiten analizar qué dominios mejoran y cuáles se estancan, usando este checkpoint como punto de muestreo del step 146.
- Reproducción de pipelines Megatron: útil para equipos que quieran replicar la configuración de entrenamiento (batch 512, 16 rollouts, 64 H100) y contrastar throughput y estabilidad.
- Evaluación de router replay en MoE: permite medir la discrepancia entre el enrutamiento en inferencia y en entrenamiento, un problema específico de RL sobre MoE.
- Base para ablaciones de RLVR: al ser un checkpoint intermedio, se puede comparar contra el SFT base para aislar el efecto del RL en pass@1 y pass@16.
- Análisis de holdout enmendado: útil para estudiar el sesgo de selección de benchmarks cuando se elimina una evaluación (LiveCodeBench) a mitad de campaña.

No se recomienda su uso en producción: el autor lo describe como artefacto de investigación.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas internas de entrenamiento del linaje, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Metrica | Step 140 (pico, perdido) | Step 146 (retenido) |
|---|---|---|
| Training pass@16 | 0,666015625 | 0,63671875 |
| Training reward | no disponible | 0,59610817 |
| Holdout avg_score | no disponible | 0,4625 |
| Holdout pass@1 | no disponible | 0,37 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 67.078.882.816 parámetros, en BF16 se requieren aproximadamente 134 GB solo para pesos, más caché KV; el repo ocupa 134,2 GB en safetensors.
- En FP8 la huella de pesos ronda los 67 GB; en cuantizaciones de 4 bits, alrededor de 34-40 GB, aunque no se han publicado cuantizaciones oficiales (tipos de cuantización: no disponible).
- GPU recomendadas: el entrenamiento se realizó en 64 H100; para inferencia se necesita al menos una H100 80GB en FP8 o múltiples A100/H100 en BF16 con paralelismo de tensor.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni siquiera en cuantización de 4 bits sin offloading agresivo a CPU, dado el tamaño del MoE y la caché KV para 32K de contexto.
- Opciones de despliegue: no se especifican en la información disponible; al ser un MoE con backend Megatron, la ruta natural sería vLLM o TGI con soporte MoE, pero no está confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa rigurosa: no se dispone de benchmarks estándar ni de especificaciones de parámetros activos confirmadas. Como referencia cualitativa del mismo linaje:

| Modelo | Parametros totales | Contexto | Etapa | Licencia |
|---|---|---|---|---|
| Snowball-67B-A2B-RLVR2-Step146 | 67,08B | 32K | RLVR2 async | no disponible |
| Grug-67B-A2B-Datakit-SFT-262K | no disponible | 262K (por nombre) | SFT | no disponible |
| Modelos comparables externos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente; no está pensado para producción.
- No es el mejor checkpoint de la campaña: el pico (step 140, pass@16 0,666) se perdió y no hay versión recuperable en S3.
- La validación de RLVR2 no mejoró sobre la región más fuerte de RLVR1, lo que sugiere un posible estancamiento o regresión en la segunda fase.
- Holdout enmendado a mitad de campaña tras eliminar LiveCodeBench: los números de holdout no son directamente comparables con evaluaciones previas.
- Sobrecarga temprana del puente de inferencia local en el linaje asíncrono, lo que puede afectar a la reproducibilidad del throughput.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas soportados no disponibles: riesgo de comportamiento degradado fuera del inglés.
- Sin datos de sesgos, alucinación ni evaluaciones de seguridad publicadas.
- El sufijo A2B sugiere pocos parámetros activos, pero no se confirma el número exacto ni el número de expertos.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR2-Async-Step146
- Colección 10T Mixed RLVR: https://huggingface.co/collections/open-athena/10t-mixed-rlvr-6aae99014a43a3fea0982366
- Recompensas por dominio RLVR1 (animadas): https://storage.googleapis.com/marin-public/benjaminfeuer/snowball-rlvr1-domain-reward-trends/2026.09.22/index.html
- Artefactos públicos del experimento: https://huggingface.co/datasets/open-athena/Snowball-67B-A2B-Mixed-RLVR-Experiment-Artifacts
- Modelo base: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.09.11
