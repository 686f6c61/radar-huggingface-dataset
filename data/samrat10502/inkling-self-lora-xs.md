# Samrat10502/inkling-self-lora-xs

## Resumen

`Samrat10502/inkling-self-lora-xs` es un conjunto de checkpoints de hiperredes LoRA-XS (adaptadores de bajo rango generados dinámicamente) publicados por el usuario Samrat10502 para la competición White Circle Halo (pista `ft-inkling`), tomando como modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo fundacional: es un artefacto de adaptación que genera adaptadores LoRA de forma condicional a la entrada (self-LoRA) mediante una hiperred de atención cruzada, con el objetivo de mejorar el rendimiento del modelo base en razonamiento matemático (GSM8K) y en el seguimiento de instrucciones con prompts de sistema no vistos.

El repositorio se organiza en dos pistas: `track_a/`, con hiperredes LoRA-XS de rango 4 sobre las capas 6 a 17 (60 módulos de atención, 960 parámetros flotantes), entrenadas de extremo a extremo sobre GSM8K; y `track_b/`, con hiperredes desacopladas `R_base + DeltaR(sys)` de rango 16 sobre las mismas capas (15 360 parámetros flotantes), entrenadas con Forward-KL troceada sobre prompts de sistema sintéticos. El tamaño del repositorio es de 0,1 GB y la licencia declarada es Apache 2.0.

Su relevancia es experimental y de investigación: demuestra que adaptadores generados por hiperred pueden mejorar métricas concretas del modelo base (por ejemplo, +10,76 puntos porcentuales de Exact Match en GSM8K respecto a `Base` con la variante `E3a_adapt_only_800`) sin modificar los pesos del modelo fundacional, y explora el problema del drift de atención en ventanas deslizantes en conversaciones multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred de atención cruzada que genera adaptadores LoRA-XS sobre el modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (el repo ocupa 0,1 GB; los adaptadores son de 960 a 15 360 flotantes según la pista) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base `Inkling-2-Mini`, no especificada en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (checkpoints de hiperred LoRA-XS; el repo no detalla el formato de serialización) |

## Arquitectura y entrenamiento

La propuesta técnica es un mecanismo de self-LoRA: en lugar de aplicar un adaptador LoRA estático, una hiperred de atención cruzada produce los pesos del adaptador en función de la entrada. En `track_a/` la hiperred opera con rango `r=4` sobre las capas 6 a 17 del modelo base, cubriendo 60 módulos de atención y generando 960 parámetros flotantes por adaptador; las variantes entrenadas incluyen `E3a_adapt_only_800`, `E3b_adapt_plus_prompt`, `B1_static_600`, `B2_dynamic` y `B3_hybrid`. En `track_b/` el diseño se desacopla en `R_base + DeltaR(sys)`, con rango `r=16`, las mismas capas 6 a 17 y 15 360 parámetros flotantes, entrenado mediante Forward-KL troceada exacta sobre un conjunto sintético de prompts de sistema (`F3_scale_ifsynth_1085`, `T3c_rbase_hybrid_gram`, `T3d_rbase_adapt16_hybrid`, `T3b_rbase_frozen_kl`, `T2a_static`, `mt_refreshed_lora`).

El entrenamiento de la pista A se realizó de extremo a extremo sobre GSM8K con el modo de razonamiento desactivado (`reasoning_effort="none"`) y decodificación voraz. La pista B se centra en el seguimiento de instrucciones con prompts de sistema no vistos en inferencia (0 tokens de prompt de sistema), e incluye experimentos de multi-turno con ventana de atención deslizante (SWA) para medir el drift de persona y la eficacia de refrescar el adaptador (`Teacher_Refreshed`). No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de GSM8K y prompts sintéticos de instrucciones.

## Capacidades

- Generación de texto y razonamiento matemático mediado por adaptadores dinámicos: mejora el Exact Match en GSM8K respecto al modelo base en modo sin razonamiento explícito.
- Seguimiento de instrucciones y de persona con prompts de sistema no vistos, mediante adaptadores condicionados por la entrada (`DeltaR(sys)`).
- Adaptación condicional en tiempo de inferencia: la hiperred genera el adaptador a partir de la entrada, sin necesidad de reentrenar pesos del modelo base.
- Soporte experimental de conversaciones multi-turno con ventana deslizante, con mecanismos de refresco del adaptador para mitigar el drift.
- Capacidades heredadas de `thinkingmachines/Inkling-2-Mini` (no detalladas en la información proporcionada): generación de texto, tool calling, agentes o multilingüismo no están documentados en esta ficha.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido más allá del ajuste `reasoning_effort="none"` usado en las evaluaciones.

## Casos de uso

- Investigación sobre adaptadores generados dinámicamente: el repositorio sirve como referencia reproducible para estudiar hiperredes LoRA-XS condicionadas por la entrada, con checkpoints y artefactos de evaluación incluidos en `evals/`.
- Mejora de razonamiento matemático sin reentrenar el modelo base: aplicar `E3a_adapt_only_800` sobre `Inkling-2-Mini` en modo sin razonamiento explícito para elevar el Exact Match en GSM8K de 31,24% a 42,00% en el split oficial de 1319 ítems.
- Personalización por prompt de sistema: usar las hiperredes de `track_b/` para inyectar instrucciones de persona o formato sin consumir tokens de prompt de sistema en inferencia (0 tokens de sys-prompt), útil en despliegues con presupuesto de contexto ajustado.
- Evaluación de drift en conversaciones largas: emplear los artefactos de multi-turno (40 conversaciones, 320 turnos) para medir la degradación de persona con ventana deslizante y validar estrategias de refresco del adaptador.
- Reproducción de experimentos de Forward-KL troceada: el código y los JSON de evaluación permiten replicar el entrenamiento de adaptadores desacoplados `R_base + DeltaR(sys)` con rango 16 sobre las capas 6 a 17.
- Benchmarking de competición: los resultados de `track_a/` y `track_b/` con intervalos de confianza al 95% sirven como línea base para comparar nuevas variantes de hiperred en la pista `ft-inkling` de White Circle Halo.

## Benchmarks y rendimiento

Track A — split oficial GSM8K `test` (1319 ítems, modo sin razonamiento, decodificación voraz):

| Condición | Exact Match | Accuracy | IC 95% vs `Base` |
|---|---:|---:|---|
| `Base` (`R=0`) | 412 / 1319 | 31,24% | — |
| `Mean` (`R_mean`) | 468 / 1319 | 35,48% | [+2,20, +6,29] |
| `B1_static_600` | 527 / 1319 | 39,95% | [+6,60, +10,84] |
| `B2_dynamic` | 532 / 1319 | 40,33% | [+6,98, +11,37] |
| `E3a_adapt_only_800` | 554 / 1319 | 42,00% | [+8,57, +13,04] |

Track B — 47 prompts de sistema no vistos de `scale-v1/test` (0 tokens de sys-prompt en inferencia):

| Condición | Pooled MC Gap | Per-Prompt MC Gap | Pooled Exact Gap | `ifbench` (23) | `ifeval` (12) | `persona_drift` (12) |
|---|---:|---:|---:|---:|---:|---:|
| `Mean` (`R_mean`) | 6,32% | 6,65% | 5,96% | 4,42% | 8,99% | 13,94% |
| `T2a_static` | 22,26% | 18,10% | 21,57% | 20,52% | 23,45% | 43,81% |
| `F3_shuffled` | 22,48% | 18,71% | 21,68% | 20,62% | 23,68% | 46,60% |
| `F3_scale_1085` | 22,74% | 20,12% | 22,62% | 20,64% | 24,34% | 47,15% |

Otros resultados reportados: tasa de aprobación determinista de `checks.py` (16 prompts de validación no vistos, 256 generaciones voraces por condición): `Base` 18,75% < `Mean` 19,92% < `T2a_static` 20,70% < `T3c_best` 21,88% < `Oracle` 30,08% < `Teacher` 34,38%. En multi-turno con SWA (turnos 1 a 8, 40 conversaciones, 320 turnos), `Teacher` cae de 55,0% a 30,0% mientras `Teacher_Refreshed` mantiene 51,25% en turnos tardíos y 49,40% en contextos de 1024 tokens o más (+14,37 pp, IC [+0,63, +31,25 pp]). En el experimento de LoRA refrescada (4 contextos `persona_drift` no vistos, 128 turnos), `Teacher_Refreshed` obtiene +25,0 pp en turnos tardíos sobre `Teacher` (56,25% vs 31,25%) y `MT_Refreshed_LoRA` iguala al `Oracle` de turno 1 (17,19%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los adaptadores son diminutos (de 960 a 15 360 flotantes), por lo que el requisito dominante es el del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no se detallan en la información proporcionada.
- GPU recomendadas: no disponibles para el modelo base; los checkpoints de hiperred son de 0,1 GB en total y no añaden requisitos significativos de memoria.
- Encaje en GPU de consumo: no disponible (depende del modelo base).
- Opciones de despliegue: no se documentan en la información proporcionada (no hay referencias a vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles. Los experimentos se ejecutaron con generación voraz y sin llamadas a API externas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, la comparativa relevante es entre las variantes del propio repositorio:

| Variante | Rango LoRA | Parámetros del adaptador | GSM8K Exact Match | `persona_drift` |
|---|---:|---:|---:|---:|
| `Base` (`R=0`) | — | 0 | 31,24% | — |
| `E3a_adapt_only_800` (track A) | 4 | 960 flotantes | 42,00% | — |
| `T2a_static` (track B) | 16 | 15 360 flotantes | — | 43,81% |
| `F3_scale_1085` (track B) | 16 | 15 360 flotantes | — | 47,15% |

## Limitaciones y advertencias

- Es un artefacto de investigación de competición, no un modelo listo para producción: no hay pipeline declarado, ni idiomas documentados, ni guía de despliegue.
- Los resultados de benchmarks provienen de un único autor y de evaluaciones offline propias; no hay validación independiente.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo base y los adaptadores no tienen documentación de seguridad.
- Limitación de contexto e idioma: no se especifican la longitud de contexto efectiva ni los idiomas soportados; los adaptadores se entrenaron sobre GSM8K en inglés y prompts sintéticos de instrucciones, por lo que la generalización a otros idiomas no está demostrada.
- Limitación en multi-turno: el autor reconoce que la inyección de palabras clave raras (`073`/`078`) sigue siendo una limitación abierta para Forward-KL corta sin filtrar.
- Dependencia del modelo base: el rendimiento y la licencia efectiva dependen de `thinkingmachines/Inkling-2-Mini`; la licencia Apache 2.0 del repositorio no cubre necesariamente los pesos base.
- Uso comercial: la licencia Apache 2.0 permite uso comercial del artefacto, pero conviene verificar la licencia del modelo base antes de desplegarlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Samrat10502/inkling-self-lora-xs
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset asociado: https://huggingface.co/datasets/Samrat10502/inkling-self-lora-xs-data
