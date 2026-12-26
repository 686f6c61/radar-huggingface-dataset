# yash456k/Muse-Glimmer-1.5-30B-exl3-SC-ToolCal-1.88bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-ToolCal-1.88bpw es una cuantizacion EXL3 de calibracion propia (self-calibrated, `EXL3-SC`) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `yash456k` con ExLlamaV3 1.7.6. El checkpoint ocupa 10,25 GB en disco (dos shards safetensors) y reduce los pesos del decodificador de texto a una media de 1,88 bits por peso, con `lm_head` fijado a 4 bits y un suelo de 3,0 bpw en las proyecciones de atencion global (NoPE), lo que deja los pesos en GPU en unos 6,59 GB.

La motivacion del build es concreta: las cuantizaciones de muy bajo bit (por debajo de 2 bpw) calibradas solo con prosa y chat degradan los limites de las secuencias de llamada a herramientas en multi-turno, provocando cierres prematuros de turno. Este release intercala trayectorias de llamadas a herramientas generadas por el propio modelo con trayectorias generales durante la calibracion, y segun las mediciones del autor pasa de 13/24 a 19/24 tareas resueltas en una suite interna de agentes.

Su relevancia practica es que permite ejecutar un modelo de etiqueta "30B" con contexto de 262.144 tokens y soporte de vision en tarjetas discretas de 8 GB de VRAM si se usa cache KV en Q4, algo que con FP16 requeriria mas de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto con atencion global y torre de vision); detalles internos de capas no disponibles |
| Parametros totales | 5.124.888.960 segun metadatos del Hub (etiquetado como 30B en el nombre del modelo); desglose por componente no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (max_seq_len documentado en la configuracion de TabbyAPI) |
| Tipos de cuantizacion | EXL3 con tool-calibrated self-calibration; 1,88 bpw de media en el decodificador de texto, `lm_head` a 4 bits (H4), suelo NoPE >= 3,0 bpw en 13 capas de atencion global, torre de vision a 4 bits, `embed_tokens` en BF16; cache KV en Q4 o FP16 |
| Idiomas soportados | no disponible (la model card incluye pruebas de traduccion, pero no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3), 2 shards, 10,25 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text con atencion global en 13 capas (65 proyecciones: `q/k/v/gate/o_proj`) y una torre de vision separada. El autor aplica cuantizacion post-entrenamiento con ExLlamaV3 1.7.6 en modo `EXL3-SC`, es decir, calibracion propia del modelo y sensibilidad ponderada con `LDLQ-shaped` (`sc_measure.py --shaped`). La calibracion usa 224 filas de 2.048 tokens: 128 trayectorias generales autogeneradas intercaladas 1:1 con 96 trayectorias multi-turno de llamada a herramientas del formato Harmony (48 llamadas de dominio mas 48 sesiones de codigo con ficheros y bash, sin datos sinteticos de respaldo). Ese conjunto contiene 388 tokens `<|eom|>`, 680 `<|eot|>`, 112 filas con `<|eom|>`, 96 filas con `<atem:function_calls>` y 105 segmentos `to=commentary`.

Las dos decisiones tecnicas destacadas son el anclaje de `lm_head` a 4 bits (etiqueta H4) y el suelo de 3,0 bpw en las proyecciones de atencion global, junto con el codebook `mul1` y `--out_scales auto`. No se documenta el volumen total de tokens de preentrenamiento del modelo base, la composicion de su dataset ni si se aplico RLHF o DPO; por tanto esos datos quedan como no disponibles.

## Capacidades

- Generacion de texto conversacional en formato Harmony, con control de esfuerzo de razonamiento (`reasoning_effort`).
- Razonamiento en varios pasos y ejecucion de tareas agente multi-turno.
- Llamada a funciones y herramientas: el pipeline es `image-text-to-text` y el build esta calibrado especificamente para delimitar turnos de `function_calls` y segmentos `to=commentary`.
- Entrada de imagen junto con texto (torre de vision cuantizada a 4 bits, opcional).
- Generacion de codigo y tareas de tipo SWE y terminal, segun la evaluacion interna del autor.
- Traduccion, evaluada en el informe de decodificacion especulativa.
- Decodificacion especulativa compatible con un modelo borrador de 3,0 bpw (DFlash-2), con aceleraciones de hasta 2,11x en cargas agente.
- Capacidades multilingues: la model card no las detalla, por lo que no se pueden confirmar idiomas concretos.

## Casos de uso

- Agentes de codigo en GPU de 8 GB: con 6,14 GiB de pesos en GPU y 7,88 GiB de pico asignado a 262.144 tokens con cache Q4, se pueden ejecutar sesiones largas de edicion de ficheros y bash en tarjetas consumer, con 11/12 tareas de terminal resueltas en la suite interna del autor.
- Servidor OpenAI-compatible self-hosted con TabbyAPI: la configuracion recomendada (`max_seq_len: 262144`, `cache_mode: Q4`) permite exponer una API compatible con OpenAI para aplicaciones de chat y tool calling sin depender de proveedores externos.
- Atencion al cliente automatizada con herramientas: el modelo esta calibrado para no cerrar turnos prematuramente en el primer paso de una llamada a funcion, lo que reduce los errores de parseo en flujos donde el asistente alterna comentarios y funciones.
- Automatizacion con decodificacion especulativa: emparejando el modelo con el borrador `Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw` se alcanzan 222,17 tok/s en cargas agente de codigo frente a 105,49 tok/s de base (ganancia 2,11x), util para tareas interactivas de baja latencia.
- Analisis de imagenes y texto combinados: la torre de vision (0,97 GB a 4 bpw) se carga solo cuando se necesita, de modo que se puede habilitar entrada visual en el mismo despliegue sin coste permanente de VRAM.
- Pipelines de evaluacion y regresion en CI: con 1,88 bpw el modelo cabe en una sola tarjeta de 8 a 12 GB, lo que permite ejecutar suites de agentes y comparar resultados frente a cuantizaciones de mayor precision antes de desplegar.

## Benchmarks y rendimiento

Evaluacion de calidad del autor con `exllamav3 eval/model_diff.py` sobre WikiText-2 (10 x 2048), frente al modelo en BF16:

| Metrica | Valor |
|---|---|
| Perplejidad BF16 | 6,04 |
| Perplejidad cuantizada | 8,58 |
| Acuerdo top-1 | 74,42 % |
| Divergencia KL (mediana / media / p90) | 0,209 / 0,459 / 1,041 |

Suite interna de 24 tareas Harmony (12 terminal + 12 SWE; greedy, 32K de contexto por slot, `reasoning_effort=low`, seed 0, ExLlamaV3 con borrador DFlash-2). El propio autor aclara que no son puntuaciones oficiales de OpenEvals:

| Build | Pesos en GPU | Resueltas | Terminal | DeepSWE | Llamadas | Errores de herramienta | Malos argumentos | Velocidad |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ablacion 1,85 bpw (H3.5, calibracion solo general) | 6,41 GB | 13/24 (54,2 %) | 10/12 (83,3 %) | 3/12 (25,0 %) | 125 | 0 | 1 | 124,94 tok/s |
| Este release 1,88 bpw (H4, tool-calibrated) | 6,59 GB | 19/24 (79,2 %) | 11/12 (91,7 %) | 8/12 (66,7 %) | 169 | 0 | 0 | 135,15 tok/s |

Decodificacion especulativa con DFlash-2 (`exllamav3 eval/spec_decode.py -cs 65536 -tokens 512`, greedy, RTX PRO 6000 Blackwell):

| Categoria | Base | DFlash-2 | Aceleracion | Aceptados / Borrador |
|---|---:|---:|---:|---:|
| Agente, codigo | 105,49 tok/s | 222,17 tok/s | 2,11x | 6,52 / 15,00 |
| Agente, curl | 104,06 tok/s | 165,94 tok/s | 1,59x | 4,61 / 15,00 |
| Traduccion | 106,68 tok/s | 175,99 tok/s | 1,65x | 4,89 / 15,00 |
| Traduccion con razonamiento | 106,66 tok/s | 173,85 tok/s | 1,63x | 4,89 / 15,00 |
| Repeticion trivial | 110,62 tok/s | 175,25 tok/s | 1,58x | 5,10 / 15,00 |
| Codigo | 110,68 tok/s | 94,28 tok/s | 0,85x | 2,15 / 15,00 |
| Creativo | 109,79 tok/s | 82,39 tok/s | 0,75x | 1,76 / 15,00 |
| Creativo con razonamiento | 109,03 tok/s | 85,40 tok/s | 0,78x | 1,89 / 15,00 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Pesos en GPU: 6,59 GB (decodificador de texto a 1,88 bpw mas `lm_head` a 4 bits). Total del checkpoint en disco: 10,25 GB en dos shards safetensors.
- `embed_tokens` (2,69 GB en BF16) se puede dejar en RAM del sistema; la torre de vision (0,97 GB a 4 bpw) es opcional.
- VRAM medida con ExLlamaV3 y cache KV en Q4, peticion unica, sin modelo borrador, en RTX PRO 6000 Blackwell: 6,98 GiB de pico con 4.096 tokens, 7,42 GiB con 131.072 y 7,88 GiB con 262.144. Con cache FP16 el pico a 262.144 tokens sube a 10,21 GiB, que no cabe en 8 GB.
- Estimacion de VRAM para 262.144 tokens en GPU discreta: 11,69 GB (pesos mas 5,1 GB).
- Cabe en GPU consumer de 8 GB (por ejemplo RTX 3070, RTX 4060 Ti de 8 GB) siempre con cache Q4; con 12 GB o mas se puede usar FP16 a contexto completo. Tarjetas adecuadas para mayor margen: RTX 4080, RTX 4090, RTX PRO 6000 Blackwell, A100 y H100.
- Despliegue: ExLlamaV3 >= 1.7.6 o TabbyAPI construido sobre esa version. No hay pesos GGUF en este repositorio, por lo que llama.cpp y Ollama no aplican directamente a este build.
- Rendimiento medido: 105,49 tok/s en baseline de codigo agente y 222,17 tok/s con el borrador DFlash-2 en la misma categoria; 135,15 tok/s en la suite de 24 tareas con el borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y bits | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Este build (`yash456k/Muse-Glimmer-1.5-30B-exl3-SC-ToolCal-1.88bpw`) | 5.124.888.960 segun Hub | 262.144 | EXL3, 1,88 bpw | apache-2.0 | Perplejidad 8,58 en WikiText-2; 19/24 en suite interna de agentes |
| `meta-models/Muse-Glimmer-1.5-30B` (base, BF16) | etiquetado 30B | no disponible en esta ficha | BF16 | no disponible | Perplejidad 6,04 en WikiText-2 segun el evaluador del autor |
| `Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw` | derivado del mismo base | no disponible en esta ficha | EXL3, 3,0 bpw | no disponible | Usado como borrador DFlash-2; precision mayor y mayor huella |
| Ablacion del autor a 1,85 bpw (H3.5, calibracion general) | mismo base | no disponible | EXL3, 1,85 bpw | no disponible | 13/24 en la suite interna; eleva el numero de fallos de cierre de turno |

No se identifican en la informacion disponible otros modelos de la misma categoria con resultados comparables publicados.

## Limitaciones y advertencias

- A 1,88 bpw la degradacion es medible: la perplejidad en WikiText-2 pasa de 6,04 a 8,58 y el acuerdo top-1 con BF16 es del 74,42 %, con una divergencia KL media de 0,459. En tareas de razonamiento sensible o generacion creativa la perdida de calidad puede ser apreciable.
- La decodificacion especulativa penaliza generacion creativa (0,75x a 0,78x) y codigo convencional (0,85x): el borrador DFlash-2 solo conviene activarlo en cargas agente y de traduccion.
- La evaluacion de calidad es interna del autor, con un borrador concreto, configuracion greedy y 24 tareas; no equivale a puntuaciones oficiales de benchmarks publicos. Con seed 0 y 24 tareas, la varianza estadistica es alta.
- El modelo base, los idiomas soportados y los datos de entrenamiento no estan documentados en la informacion disponible, por lo que los sesgos heredados no se pueden evaluar con datos.
- Licencia apache-2.0 en este repositorio, pero debe verificarse la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de su uso comercial en produccion.
- Dependencia estricta de ExLlamaV3 >= 1.7.6 o TabbyAPI basada en esa version; con versiones anteriores el checkpoint puede no cargar o decodificar incorrectamente.
- Para contexto completo de 262.144 tokens en GPU de 8 GB es obligatorio cache KV en Q4; con FP16 no cabe y se produce OOM.
- El autor reporta 1 error de parseo y 1 corte en las 24 tareas, y menciona fallos de cierre de turno en la ablacion; en produccion se recomienda validacion estricta de las secuencias de fin de mensaje y de llamada a herramientas antes de ejecutar acciones.
- El modelo se ha publicado con 0 descargas y 0 likes, y sin historial de mantenimiento: es un artefacto reciente sin validacion externa de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-ToolCal-1.88bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador para decodificacion especulativa (DFlash-2, 3,0 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
