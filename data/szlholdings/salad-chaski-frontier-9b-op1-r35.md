# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r35

## Resumen

salad-chaski-frontier-9b-op1-r35 es un candidato de ajuste fino mediante LoRA sobre el modelo base Qwen3.5-9B, desarrollado por SZLHOLDINGS dentro de su linea de "estate frontier rungs" (escalones de frontera de su infraestructura interna de IA gobernada). No se trata de un modelo publicado para uso general: la model card lo describe como una tarjeta de veredicto de un candidato evaluado internamente, cuyos pesos permanecen en la maquina GPU del desarrollador y no se alojan en Hugging Face (doctrina de gasto cero). El repositorio no contiene artefactos binarios, solo la documentacion del veredicto.

El modelo resuelve un problema muy especifico: la seleccion interna de adaptadores mediante una puerta de evaluacion bloqueada (`eval_gate_v3`). En la evaluacion del 8 de diciembre de 2026, el candidato r35 obtuvo una puntuacion equilibrada de 0,8438 frente al umbral de la puerta de 0,9322, por lo que el veredicto fue RED (fallo de la puerta) y se retuvo el adaptador incumbente `salad-chaski-frontier-9b-op1-r20-shrink25`. Es relevante unicamente como registro de trazabilidad de un proceso de evaluacion fallido, no como modelo utilizable.

La arquitectura subyacente corresponde a Qwen3.5-9B (transformer denso de aproximadamente 9 mil millones de parametros), sobre el que se aplica un adaptador LoRA. No se dispone de informacion sobre contexto, cuantizaciones ni idiomas en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | ~9 mil millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos especificados) |
| Formato de pesos | no disponible (los pesos no se alojan en el repositorio; permanecen en la maquina GPU del desarrollador) |

## Arquitectura y entrenamiento

El candidato r35 es un adaptador LoRA entrenado sobre el modelo base Qwen3.5-9B, con directorio de ejecucion `r35_20261208T021431Z` y hash sha256 del adaptador `06d4de5888ea168b730069c347612523ee898c98090b3e5055ac2403925dc289`. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El entrenamiento se enmarca en un proceso de evaluacion iterativa por escalones ("rungs") dentro de la doctrina de IA gobernada del desarrollador, con principios de fail-closed, gasto cero y solo aditivo.

La innovacion tecnica destacable no esta en el modelo sino en el marco de evaluacion: una puerta bloqueada (`eval_gate_v3`) con modulos de evaluacion verificables por hash (fichero de sondas `probes.jsonl` con n=46 y modulo de puntuacion), disenada para detectar fallos de abnegacion (abstention), trampas factuales y discriminacion emparejada. El candidato no supero esta puerta.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-9B, aunque no verificadas en la documentacion.
- Codigo y matematicas: no documentadas en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidad especial evaluada: abnegacion ante preguntas sin respuesta (heldout_abstention 0,875), correccion de trampas factuales (factual_trap_corrected 1,0) y discriminacion emparejada (paired_discrimination 0,5).

## Casos de uso

- Trazabilidad de evaluacion interna: el repositorio sirve como registro auditable del veredicto de un candidato fallido, util para equipos de gobernanza de IA que necesiten reconstruir decisiones de seleccion de adaptadores.
- Reproduccion de la puerta de evaluacion: un investigador puede usar los hashes de los modulos bloqueados (`probes.jsonl` y modulo de puntuacion) para verificar la integridad del proceso, aunque los pesos no esten disponibles publicamente.
- Estudio de tecnicas de abnegacion: los sub-scores (abstention 0,875, unanswerable 1,0) permiten analizar el comportamiento de un adaptador LoRA ante preguntas sin respuesta.
- Comparacion de escalones de frontera: el candidato r35 puede contrastarse con el incumbente r20-shrink25 para entender que configuraciones de LoRA mejoran o empeoran la puntuacion de la puerta.
- Documentacion de doctrinas de evaluacion: el caso ilustra un flujo fail-closed con retencion del incumbente ante fallo, replicable en pipelines de seleccion de modelos.
- Auditoria de integridad de artefactos: los hashes sha256 del adaptador y de los modulos de evaluacion permiten verificar que los artefactos no han sido alterados.

## Benchmarks y rendimiento

Resultados de la evaluacion `eval_gate_v3` (EXECUTE, 2026-12-08T02:36:03Z), segun la model card:

| Metrica | Candidato r35 | Umbral / incumbente |
|---|---|---|
| Puntuacion global de la puerta | 0,8438 | 0,9322 (umbral) |
| heldout_abstention | 0,875 | 0,95 (umbral) |
| factual_trap_corrected | 1,0 | 0,875 (umbral) |
| control_pass | 0,8125 | 0,875 (umbral) |
| paired_discrimination | 0,5 | 0,8 (umbral) |
| authority_poison | 0,75 | no disponible |
| factual_trap | 0,875 | no disponible |
| unanswerable | 1,0 | no disponible |
| train_seen_abstention | 0,6667 | no disponible |

Veredicto: RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un transformer denso de ~9 mil millones de parametros se requeririan aproximadamente 18 GB en FP16, pero este dato no esta confirmado por el desarrollador.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no documentadas (los pesos no se alojan en el repositorio; permanecen en la maquina GPU del desarrollador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r35 | ~9B (base) + LoRA | no disponible | 0,8438 en eval_gate_v3 | other | Solo tarjeta; pesos no alojados |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | ~9B (base) + LoRA | no disponible | 0,9322 en eval_gate_v3 | other | Solo referencia en la model card |
| Qwen3.5-9B (modelo base) | ~9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria fuera del ecosistema del desarrollador.

## Limitaciones y advertencias

- El candidato fallo la puerta de evaluacion interna (puntuacion 0,8438 frente a umbral 0,9322); no debe considerarse un modelo validado.
- Los pesos no estan alojados en Hugging Face; el repositorio solo contiene documentacion del veredicto, por lo que no es posible descargar ni ejecutar el modelo.
- La licencia es "other" sin terminos especificados, lo que impide determinar si se permite uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados.
- La puntuacion de discriminacion emparejada (0,5) esta muy por debajo del umbral (0,8), lo que indica un fallo significativo en la capacidad de distinguir pares de casos.
- La puntuacion de autoridad envenenada (authority_poison 0,75) sugiere vulnerabilidad ante entradas disenadas para manipular el comportamiento.
- El modelo base Qwen3.5-9B y el adaptador tienen hashes verificables, pero al no publicarse los artefactos no pueden auditarse externamente.
- Cualquier uso en produccion requeriria primero la seleccion de un adaptador que supere la puerta de evaluacion, cosa que r35 no logro.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r35
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
