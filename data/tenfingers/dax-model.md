# tenfingers/dax-model

## Resumen

`tenfingers/dax-model` es una coleccion de tres artefactos GGUF especializados en la generacion, optimizacion y depuracion de medidas DAX para Power BI y Microsoft Fabric, desarrollada por el usuario tenfingers. El modelo resuelve un problema muy concreto: asistir a analistas y desarrolladores BI en la escritura de DAX correcto y eficiente sin enviar datos del modelo semantico a servicios en la nube, lo que permite un flujo de trabajo local con cero egress de datos.

Los artefactos se apoyan en dos bases distintas: `Qwen/Qwen3-4B` (un transformer denso de 4 mil millones de parametros) y `Qwen4-35B-A3B` (un modelo MoE con 35 mil millones de parametros totales y 3 mil millones activos, segun la nomenclatura `A3B`). Los tres ficheros cubren tres perfiles de despliegue: un starter autocontenido de 2,33 GiB en `Q4_K_M`, un LoRA de 77 MiB para el backbone de 35B, y un shard compacto de embeddings por capa (`DAX-PLE`) de 285,49 MB que sustituye al shard original de 11,52 GB.

Es relevante ahora porque propone un patron poco comun: adaptadores LoRA y tablas de embeddings especializadas, entrenados con modelos semanticos sinteticos y recompensas de ejecucion DAX verificable, que reducen drasticamente los requisitos de memoria para ejecutar un modelo de 35B en un entorno de 16 GiB y 2 vCPU de Fabric.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA (base Qwen3-4B denso y Qwen4-35B-A3B MoE); el artefacto PLE es una tabla de embeddings por capa |
| Parametros totales | 4B (starter, base Qwen3-4B) y 35B (flagship, base Qwen4-35B-A3B); el LoRA tiene r=32 y edita el 0,1% de los pesos |
| Parametros activos | 3B (Qwen4-35B-A3B, segun la nomenclatura A3B); no disponible para el starter |
| Longitud de contexto | 8192 tokens (valor usado en los comandos `llama-server -c 8192` de la model card) |
| Tipos de cuantizacion | Q8_0 (shard PLE), Q4_K_M (starter), UD-Q4_K_M y UD-IQ4_XS (flagship 35B) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La coleccion combina tres aproximaciones tecnicas sobre dos modelos base. El starter es un `Qwen3-4B` fusionado y cuantizado a `Q4_K_M` en un unico fichero de 2,33 GiB. El flagship es un LoRA de rango 32 de 77 MiB que se aplica en tiempo de carga sobre el backbone MoE `Qwen4-35B-A3B` mediante `--lora` en `llama-server`, sin modificar los pesos base. El tercer artefacto, `dax_ple_128k_trained_q8_0.gguf`, es un shard de embeddings por capa (PLE, *per-layer embeddings*) de 285,49 MB cuantizado a `Q8_0` que sustituye al shard original de 11,52 GB mediante un parche de llama.cpp (`patches/qwen4_dax_ple_b13501.patch`) y la variable de entorno `LLAMA_QWEN4_ENABLE_COMPACT_PLE=1`.

El entrenamiento se realizo sobre modelos semanticos sinteticos *clean-room* y recompensas de ejecucion DAX verificables, sin modelos de clientes ni datasets propietarios. La model card indica que hubo una fase de refuerzo (los ficheros incluyen el sufijo `_rl`). Los benchmarks se validaron en examenes ciegos con separacion estricta entre pools de entrenamiento y prueba, y las pruebas de Level-3 y DAX-Bench Hard se ejecutaron en vivo contra Microsoft Fabric Tabular (region AU East). El shard PLE mantiene el 100% de los pesos del backbone de 35B congelados y solo reemplaza la tabla de lookup.

## Capacidades

- Generacion de codigo DAX para Power BI y Microsoft Fabric: reescritura de medidas `FILTER(Fact, ...)` y `SUMX(..., IF(...))` a patrones `KEEPFILTERS` y `VAR` compatibles con el Storage Engine.
- Autorizacion de DAX empresarial: calendarios fiscales australianos julio-junio (`"6/30"`), relaciones de fecha inactivas con `USERELATIONSHIP`, tablas de presupuesto con `TREATAS`, cuotas con `ALLSELECTED` y snapshots semiaditivos.
- Restriccion aprendida contra antipatrones: la model card reporta cero violaciones de `IFERROR` e `ISERROR` en los benchmarks de Level-2.
- Comportamiento de "no inventar": el modelo muestra contencion cuando una medida ya es optima o cuando la columna solicitada no existe en el modelo semantico.
- Inferencia local con llama.cpp (build b13501 o superior con el parche PLE) sin salida de datos a la nube.
- Aplicacion de LoRA en tiempo de carga sobre un modelo MoE de 35B con `--lora`.
- Evaluacion y validacion automatica mediante el modulo `dax_eval` incluido en el repositorio.

## Casos de uso

- Optimizacion de medidas lentas en modelos existentes: reescribir patrones `FILTER`/`SUMX` a `KEEPFILTERS` y `VAR` sin romper los slicers externos, reduciendo el tiempo de consulta en Power BI.
- Autorizacion de DAX para calendarios fiscales no estandar: generar medidas de year-to-date y comparativas interanuales sobre calendarios julio-junio con el formato `"6/30"`.
- Modelado de escenarios con relaciones inactivas: generar medidas que usen `USERELATIONSHIP` para comparar fecha de pedido con fecha de entrega sin duplicar tablas de fecha.
- Presupuesto frente a real con `TREATAS`: construir medidas que crucen tablas de presupuesto sin relacion fisica con la tabla de hechos.
- Cuotas y porcentajes sobre el total filtrado: generar medidas con `ALLSELECTED` para calculos de participacion que respeten los filtros de la pagina.
- Depuracion y revision de DAX en entornos Fabric de 2 vCPU y 16 GiB: ejecutar el starter de 2,33 GiB o el shard PLE compacto en un contenedor con 14,8 GiB de RAM pico, dentro del limite de licencia de capacidad.
- Validacion previa al despliegue: usar `dax_eval` para detectar trampas como `KEEPFILTERS` aplicado alrededor de funciones de time-intelligence antes de publicar medidas en produccion.
- Asistencia local con cero egress: analizar nombres de tablas y columnas de modelos semanticos propietarios en maquina local sin enviar metadatos a un tercero.

## Benchmarks y rendimiento

Shard compacto DAX-PLE (`dax_ple_128k_trained_q8_0.gguf`, 285,49 MB) frente al Shard-2 original de 11,52 GB, en Microsoft Fabric en vivo:

| Suite | Stock 11,52 GB Pass@1 | PLE entrenado Pass@1 (`split_json`) | PLE + Selective-Studio MBR |
|---|---:|---:|---:|
| DAX-Bench Hard v1 (24 tareas) | 9/24 (37,5%) | 11/24 (45,8%) | 12/24 (50,0%) |
| DAX-Bench Hard v2 (18 tareas) | 4/18 (22,2%) | 4/18 (22,2%) | 5/18 (27,8%) |
| Combinado 42 tareas v1 + v2 | 13/42 (31,0%) | 15/42 (35,7%) | 17/42 (40,5%) |

Flagship LoRA de 77 MiB sobre Qwen4-35B-A3B:

| Suite | Qwen4-35B-A3B sin LoRA | + LoRA 77 MiB (`UD-Q4_K_M`) | + LoRA 77 MiB (`UD-IQ4_XS`, 4 nucleos) |
|---|---:|---:|---:|
| Level-1 (100 tareas) | 49/100 (49%) | 92/100 (92%) | 91/100 (87% Pass@1) |
| Level-2 (60 tareas) | 24/60 (40,0%) | 48/60 (80,0%) | 48/60 (80,0%) |
| Level-3 Sealed-300 (Fabric en vivo) | 55/300 estricto | 80/300 estricto | no disponible |

Starter `qwen3_4b_dax_rl_champion_Q4_K_M.gguf` (2,33 GiB):

| Suite | Qwen3-4B sin ajustar | Starter Q4_K_M |
|---|---:|---:|
| Level-1 (100 tareas) | 43/100 (43%) | 71/100 Pass@1 (80/100 con comprobacion local de sintaxis) |

Rendimiento medido en CPU: el flagship en `UD-IQ4_XS` sobre 4 nucleos alcanza 8,29 tok/s, 23,23 GiB de RAM pico y 18,94 s de latencia media en caliente. El starter sobre 2 nucleos alcanza 4,89 tok/s, 4,45 GiB de RAM pico y cero cortes por longitud.

## Requisitos de hardware

- Starter (2,33 GiB, Q4_K_M): 4,45 GiB de RAM pico medidos en CPU con 2 nucleos; cabe en cualquier portatil o contenedor de 8 GiB.
- Flagship (LoRA de 77 MiB sobre Qwen4-35B-A3B en `UD-IQ4_XS`): 23,23 GiB de RAM pico con 4 nucleos; requiere como minimo 24 GiB de RAM o una GPU con 16-24 GB de VRAM para cuantizacion de 4 bits.
- Shard PLE compacto: reduce el pico de RAM de 24,04 GiB (4 vCPU) a unos 14,8 GiB, lo que permite ejecutar el backbone de 35B en una VM de 2 vCPU y 16 GiB.
- GPU recomendadas: no disponibles de forma explicita en la model card; las pruebas publicadas son en CPU (2 y 4 nucleos).
- Despliegue: llama.cpp (build b13501 con el parche `qwen4_dax_ple_b13501.patch` para el shard PLE), `llama-server` con `--lora` para el flagship y `-c 8192 -fa on` para flash attention. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput medidos: 18,94 s de latencia media en caliente para el flagship en CPU de 4 nucleos; el shard PLE reporta un tiempo 3,77x inferior en Level-3 frente al stock.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| tenfingers/dax-model (starter) | 4B | 8192 | DAX para Power BI/Fabric | Apache-2.0 | GGUF en HF |
| tenfingers/dax-model (flagship LoRA) | 35B MoE (3B activos) | 8192 | DAX para Power BI/Fabric | Apache-2.0 | LoRA GGUF y shard PLE en HF |
| Qwen/Qwen3-4B (base) | 4B | no disponible | Proposito general | Apache-2.0 | Pesos completos en HF |
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | Proposito general | Apache-2.0 | Pesos completos y GGUF en HF |

No hay en la informacion proporcionada modelos comparables especificamente entrenados para DAX. Los unicos puntos de referencia disponibles son los modelos base sin ajustar, cuyas puntuaciones aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- El LoRA flagship edita solo el 0,1% de los pesos del backbone, por lo que el rendimiento en casos limite del motor DAX no vistos durante el entrenamiento cae a un 61% de mundos en vivo (26,7% estricto) en Sealed-300.
- El maximo observado en Level-3 estricto es 80/300 (26,7%), lo que indica que el modelo falla en la mayoria de tareas de maxima dificultad.
- Todo DAX generado debe validarse contra el modelo semantico real antes de llegar a produccion; el propio autor lo advierte explicitamente.
- No se debe usar `KEEPFILTERS` alrededor de funciones de time-intelligence; el harness `dax_eval/` detecta esta y otras trampas, pero no sustituye a la revision humana.
- Idioma: solo ingles. No hay soporte declarado para castellano ni otros idiomas en las medidas generadas.
- Contexto limitado a 8192 tokens en los comandos de ejemplo; no se documenta una ventana mayor.
- Riesgo de alucinacion de columnas o medidas inexistentes; el modelo reporta contencion, pero no hay garantia formal.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero los modelos base Qwen tienen sus propias condiciones que deben revisarse por separado.
- El shard PLE requiere aplicar un parche especifico a llama.cpp (b13501) y una variable de entorno; no funciona con builds estandar sin esa modificacion.
- Los parametros de los modelos base no se verificaron en el recuento de la model card; el tamano real de pesos y VRAM debe inferirse de los ficheros (`2,33 GiB`, `77 MiB`, `285,49 MB`), no del conteo de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/tenfingers/dax-model
- Modelo base starter: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base flagship: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Base del shard PLE: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
