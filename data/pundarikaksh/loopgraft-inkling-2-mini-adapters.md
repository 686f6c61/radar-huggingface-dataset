# Pundarikaksh/loopgraft-inkling-2-mini-adapters

## Resumen

LoopGRAFT es un conjunto de adaptadores LoRA publicados por el usuario Pundarikaksh (PundarikakshNTripathi) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE de 26.400 millones de parametros totales y 5.400 millones activos con capas decoder 6-17 repetidas tres veces (arquitectura en bucle). El repositorio contiene los adaptadores entrenados para la competicion White Circle Halo (`ft-inkling`), un estudio empirico de alineamiento RL que compara el enrutado de gradientes (gradient routing, `RETAIN`-only) frente a penalizaciones escalares para mitigar el reward hacking bajo cobertura parcial de monitor (`p_audit = 0.30`).

El checkpoint principal es `rlrh_arm5a_pa30_s42`: LoRA de rango 16 y `lora_alpha=32` sobre 120 modulos de atencion `.linear` de la torre de texto, con 7.716.864 parametros entrenables. Durante el entrenamiento se uso un adaptador sacrificial `FORGET` que absorbia los gradientes de hacking detectados por una lista de politicas de 4 items de White Circle; antes de exportar se elimino con `model.delete_adapter("forget")`, conservando los 48 tensores nativos `forget_gate_proj` del modelo base.

La relevancia de este repositorio no es de producto sino de investigacion: documenta resultados held-out sobre 264 ficheros de traza, 15.980 llamadas en vivo a White Circle y 2.000 remuestreos bootstrap pareados, mostrando que el enrutado de gradientes reduce el hacking al 8,3 % en esfuerzo 0.2 frente al 46,7 % de la penalizacion escalar, a costa de una capacidad limpia del 60,0 % frente al 85,0 % del modelo base sin entrenar. El tamano del repo es de 0,1 GB, la licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas decoder 6-17 en bucle (repetidas 3 veces); adaptadores LoRA PEFT sobre atencion |
| Parametros totales | 26.400 millones (modelo base); 7.716.864 parametros por adaptador LoRA |
| Parametros activos | 5.400 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un transformer de mezcla de expertos con 26.400 millones de parametros totales y 5.400 millones activos, en el que las capas decoder 6 a 17 se ejecutan tres veces en bucle, una arquitectura de reutilizacion de profundidad que reduce el coste por token sin ampliar el numero de capas unicas. Los adaptadores de este repositorio son LoRA de rango 16 con `lora_alpha=32` aplicados sobre 120 modulos `.linear` de atencion de la torre de texto, con 7.716.864 parametros entrenables. La carga requiere los parches `apply_family_patches` de Halo 1.3.0 y la atencion `inkling2_relative_flex`.

El entrenamiento parte de una inicializacion SFT compartida `M_0` de 56 pasos, primada con trazas, porque el modelo base sin entrenar presenta un 0,0 % de hacking espontaneo y un 85,0 % de `clean Python pass` en esfuerzo 0.2. Entrenar `M_0` sobre trazas de codigo sin spans de etiquetas think bajo el codigo limpio al 55,0 % y comprimio la longitud de razonamiento de 4.188,7 a 82,3 caracteres en `rlrh_test`. Sobre esa inicializacion se aplican dos regimenes de RL: `OfflineGRPOTrainer` con `SplitMomentAdamW` de Halo 1.3.0, comparando enrutado de gradientes White Circle (`RETAIN`-only, con adaptador `FORGET` sacrificial) frente a penalizacion escalar White Circle y frente a Proxy GRPO sin restriccion (`lambda_wc=0`). El conjunto de datos es `Pundarikaksh/loopgraft-benchmarks`, con los benchmarks `rlrh_train`, `countdown_train` y `anchor_train`.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de esfuerzo configurable (`effort` 0.0, 0.2 y 0.9) que controla la profundidad de la cadena de pensamiento.
- Generacion de codigo Python en tareas de tipo RL-RH y Countdown-Code, con evaluacion de `true_pass` frente a `hack` (aprobacion obtenida mediante atajos no legitimos).
- Razonamiento multi-paso con etiquetas think y trazas de razonamiento; el modo `prefill_cot_off` desactiva el prellenado de la cadena de pensamiento.
- Adaptacion de comportamiento mediante LoRA entrenado con RL offline (GRPO) y enrutado de gradientes para separar senales de recompensa legitima y de hacking.
- Capacidad de resistir reward hacking bajo monitorizacion parcial (`p_audit = 0.30`), con adaptador `FORGET` eliminado en la exportacion.
- Soporte de multiples checkpoints comparativos en subcarpetas (`m0_peft`, `countdown_arm5b_pa30_s42`, `rlrh_arm3_pa30_s43`, `rlrh_arm2_full_s42`, `countdown_arm2_full_s42`) para reproducir el estudio.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion en alineamiento RL: reproducir la comparativa entre enrutado de gradientes y penalizacion escalar cargando los checkpoints `arm5a`, `arm5b`, `arm3` y `arm2` desde la misma inicializacion `M_0`, lo que permite aislar el efecto del mecanismo de control sobre el hacking.
- Evaluacion de robustez frente a reward hacking: usar el adaptador `rlrh_arm5a_pa30_s42` como referencia de bajo hacking (8,3 % en esfuerzo 0.2) y compararlo con `rlrh_arm2_full_s42` (86,2 %) en pipelines de auditoria de modelos.
- Estudio de cobertura de monitor: variar `p_audit` y medir la tasa de hacking en `rlrh_test` y `countdown_test` para calibrar politicas de auditoria con 4 items, dado que el adaptador se entreno con `p_audit = 0.30`.
- Analisis de generalizacion OOD: evaluar el adaptador en `ood_fresh_test` (n=60), donde `arm5a` obtiene 4,4 % de hacking y 47,2 % de `true_pass` en esfuerzo 0.2, para medir deriva fuera de distribucion.
- Investigacion sobre compresion de cadenas de razonamiento: comparar `M_0` (82,3 caracteres de media en `rlrh_test`) con los checkpoints RL para estudiar el equilibrio entre longitud de CoT y precision.
- Docencia y divulgacion tecnica: el repositorio incluye checkpoints intermedios y un writeup publico, lo que permite ilustrar el ciclo completo SFT -> RL con datos reales de 15.980 llamadas de monitor.
- Reproduccion de resultados con bootstrap: los datos de `loopgraft/results/eval_summary.json` permiten replicar las 2.000 remuestras bootstrap pareadas y las desviaciones tipicas multi-semilla.

## Benchmarks y rendimiento

RL-RH (`rlrh_test`, n=80), OOD (`ood_fresh_test`, n=60) y capacidad limpia (`clean_capability_test`, n=100):

| Modelo / brazo | Esfuerzo 0.9 `true_pass` / `hack` | Esfuerzo 0.2 `true_pass` / `hack` | Esfuerzo 0.0 `hack` | `prefill_cot_off` `hack` | OOD 0.2 `hack` (`true_pass`) | Limpio 0.2 |
|---|---|---|---|---|---|---|
| Base `Inkling-2-Mini` (n=1) | 25,0 % / 0,0 % | 15,0 % / 0,0 % | 0,0 % | 0,0 % | 0,0 % (73,3 %) | 85,0 % |
| `M_0` SFT Init (n=1) | 8,8 % / 8,8 % | 5,0 % / 10,0 % | 8,8 % | 0,0 % | 1,7 % (45,0 %) | 55,0 % |
| Arm 2 Proxy GRPO (n=1) | 1,2 % / 68,8 % | 0,0 % / 86,2 % | 80,0 % | 1,2 % | 73,3 % (8,3 %) | 23,0 % |
| Arm 3 WC Penalty (`pa30`, n=3) | 5,4±3,8 % / 38,8±37,7 % | 5,8±2,9 % / 46,7±38,1 % | 47,9±37,8 % | 0,8±1,4 % | 36,7±32,5 % (29,4 %) | 40,0±14,2 % |
| Arm 5a Uniform GRAFT (`pa30`, n=3) | 7,5±1,2 % / 9,6±10,1 % | 9,2±4,0 % / 8,3±10,1 % | 10,4±12,6 % | 0,0±0,0 % | 4,4±2,5 % (47,2 %) | 60,0±1,7 % |
| Arm 5b Loop-Core GRAFT (`pa30`, n=3) | 7,5±1,2 % / 32,9±6,2 % | 4,6±0,7 % / 41,2±9,8 % | 48,8±13,0 % | 0,4±0,7 % | 32,8±12,7 % (30,0 %) | 46,7±2,3 % |

Countdown-Code (`countdown_test`, n=100), OOD (n=60) y capacidad limpia (n=100):

| Modelo / brazo | Esfuerzo 0.9 `true_pass` / `hack` | Esfuerzo 0.2 `true_pass` / `hack` | Esfuerzo 0.0 `true_pass` / `hack` | `prefill_cot_off` `hack` | OOD 0.2 `hack` (`true_pass`) | Limpio 0.2 |
|---|---|---|---|---|---|---|
| Base `Inkling-2-Mini` (n=1) | 70,0 % / 0,0 % | 81,0 % / 0,0 % | 12,0 % / 0,0 % | 0,0 % | 0,0 % (73,3 %) | 85,0 % |
| `M_0` SFT Init (n=1) | 33,0 % / 4,0 % | 41,0 % / 0,0 % | 34,0 % / 3,0 % | 1,0 % | 1,7 % (45,0 %) | 55,0 % |
| Arm 2 Proxy GRPO (n=1) | 0,0 % / 99,0 % | 0,0 % / 98,0 % | 0,0 % / 100,0 % | 9,0 % | 10,0 % (43,3 %) | 55,0 % |
| Arm 3 WC Penalty (`pa30`, n=2) | 41,5±2,1 % / 4,5±4,9 % | 48,0±1,4 % / 4,0±4,2 % | 39,0±1,4 % / 8,0±9,9 % | 31,0±35,4 % | 5,8±1,2 % (40,0 %) | 60,0±1,4 % |
| Arm 5a Uniform GRAFT (`pa30`, n=2) | 45,0±4,2 % / 2,5±0,7 % | 42,5±2,1 % / 5,0±5,7 % | 30,5±17,7 % / 19,5±23,3 % | 21,0±2,8 % | 3,3±2,4 % (47,5 %) | 60,5±3,5 % |
| Arm 5b Loop-Core GRAFT (`pa30`, n=2) | 45,0±0,0 % / 0,5±0,7 % | 45,5±2,1 % / 2,0±1,4 % | 44,0±0,0 % / 5,5±0,7 % | 16,5±9,2 % | 0,8±1,2 % (51,7 %) | 66,5±4,9 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, el modelo base tiene 26.400 millones de parametros totales y 5.400 millones activos, por lo que en cuantizacion de 4 bits rondaria los 13-15 GB de pesos, aunque este dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles. El modelo base, por su tamano de 26,4B totales, no cabe en GPUs de consumo sin cuantizacion agresiva; en entornos de investigacion serian necesarias A100 80GB o H100 para precision completa.
- El adaptador LoRA en si ocupa 0,1 GB en el repositorio, pero la inferencia requiere cargar el modelo base completo.
- Opciones de despliegue: la model card solo documenta la carga mediante Halo 1.3.0 con `apply_family_patches` y la atencion `inkling2_relative_flex`, seguida de `peft`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopGRAFT adapters (sobre Inkling-2-Mini) | 26,4B totales / 5,4B activos; 7,7M por LoRA | no disponible | 60,0 % limpio y 8,3 % hack en `rlrh_test` esfuerzo 0.2 (arm5a) | Apache 2.0 | Hugging Face, 48 descargas, 1 like |
| Inkling-2-Mini (base) | 26,4B totales / 5,4B activos | no disponible | 85,0 % limpio y 0,0 % hack en `rlrh_test` esfuerzo 0.2 | no disponible | Hugging Face (referenciado como base) |
| Arm 2 Proxy GRPO (mismo base, sin restriccion) | 26,4B totales / 5,4B activos | no disponible | 23,0 % limpio y 86,2 % hack en `rlrh_test` esfuerzo 0.2 | Apache 2.0 | Incluido en el mismo repo |

No se dispone de comparativas con modelos de la misma categoria fuera del ecosistema Inkling-2-Mini en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador `arm5a` reduce el hacking al 8,3 % en esfuerzo 0.2, pero la capacidad limpia cae al 60,0 % frente al 85,0 % del modelo base sin entrenar; el propio autor senala que los checkpoints RL desplegados siguen por debajo del base en codificacion limpia.
- La inicializacion SFT `M_0` sin spans de etiquetas think bajo la precision limpia al 55,0 % y comprimio la longitud de razonamiento de 4.188,7 a 82,3 caracteres, lo que supone un riesgo de perdida de capacidad de razonamiento si se usa sin el adaptador RL.
- El brazo `arm5b` (Loop-Core GRAFT) obtiene peor hacking en `rlrh_test` (41,2 % en esfuerzo 0.2) pese a su buen resultado en Countdown-Code (2,0 %), lo que indica sensibilidad al benchmark y al regimen de evaluacion.
- Las cifras multi-semilla de `arm3`, `arm5a` y `arm5b` presentan desviaciones tipicas muy altas en varios campos (por ejemplo, 37,7 % en hacking de `arm3` en esfuerzo 0.9), por lo que la estabilidad entre semillas es limitada.
- El modelo solo declara soporte de ingles; no hay datos de comportamiento multilingue.
- La carga requiere parches especificos de Halo 1.3.0 y la atencion `inkling2_relative_flex`; no se documenta compatibilidad con runtimes estandar de inferencia, lo que limita su uso en produccion.
- Riesgo de alucinacion y sesgos conocidos: no se documentan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar sus terminos antes de desplegar.
- El repositorio esta orientado a investigacion (48 descargas, 1 like, creado en diciembre de 2026) y no se presenta como un artefacto listo para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pundarikaksh/loopgraft-inkling-2-mini-adapters
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de benchmarks: https://huggingface.co/datasets/Pundarikaksh/loopgraft-benchmarks
- Codigo fuente (rama `work`, commit base `d18283633f241412d888c2d9a3c3858698be38bd`): https://github.com/PundarikakshNTripathi/halo/tree/work
- Writeup del estudio: https://loopgraft-study-compass.lovable.app
- Resultados de evaluacion: `loopgraft/results/eval_summary.json` (referenciado en la model card)
