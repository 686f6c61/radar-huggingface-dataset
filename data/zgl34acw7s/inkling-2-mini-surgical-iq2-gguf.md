# zgL34ACw7S/Inkling-2-Mini-Surgical-IQ2-GGUF

## Resumen
`Inkling-2-Mini-Surgical-IQ2-GGUF` es una cuantización heterogénea de 2 bits del modelo `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `zgL34ACw7S` (perfil independiente, sin métricas de comunidad en el momento de redactar esta ficha). El modelo original es un MoE con bucles (looped MoE) de 26.070.390.272 parámetros, 24 capas físicas que se ejecutan como 48 capas lógicas y 128 expertos con 8 activos, pensado para razonamiento, código e instrucciones en inglés y chino. El fichero GGUF principal ocupa 6,60 GiB y va acompañado de un proyector de visión `mmproj` cuantizado a `Q8_0` de 327,54 MiB.

El propósito de esta build es ejecutar un modelo multimodal de ese tamaño en equipos con unos 16 GB de RAM y sin GPU dedicada, manteniendo la calidad de razonamiento. La build no es un preset estándar de `llama-quantize`: mezcla tensores de dos GGUF de la comunidad con licencia Apache-2.0 (`Unsloth` y `AtomicChat`), conserva los tensores de atención, embedding y `ffn_down_exps`, y trasplanta `ffn_gate_up_exps` en las capas de menor sensibilidad. El autor reporta una perplejidad retenida de 3,5576 ± 0,3139 frente a 3,1624 de la referencia `Q8_0` (27,74 GB) y 3,9367 de `AtomicChat AD-IQ1_S`.

El interés para desarrolladores es doble: por un lado, permite probar localmente un MoE multimodal de 26B en CPU con `llama.cpp` (b13002 o superior); por otro, documenta un caso de cirugía de tensores entre cuantizaciones con una advertencia técnica relevante sobre los tensores `scale` de expertos y su efecto en la perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (Mezcla de Expertos con bucle); 24 capas fisicas / 48 capas logicas, 128 expertos con 8 activos |
| Parametros totales | 26.070.390.272 (26,07B; el autor indica 26,4B en la descripcion del base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla quirurgica `IQ1_S` / `IQ2` (`IQ2_XS`, `IQ2_S`) / `Q2_0` / `NVFP4` en los pesos principales; proyector de vision en `Q8_0` (normas y embeddings posicionales en `F32`, tensores no multiplos de 32 en `F16`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (744 tensores en el fichero principal); compatible con `llama.cpp` b13002+ |

Datos adicionales del repo:

| Dato | Valor |
|---|---|
| Tamano del repo | 7,4 GB |
| Fichero principal | `Inkling-2-Mini-S2_peak4_iq2.gguf`, 6,60 GiB (7.084.815.808 bytes) |
| Proyector de vision | `mmproj-Inkling-2-Mini-Q8_0.gguf`, 327,54 MiB (343.453.120 bytes) |
| Pipeline | `image-text-to-text` |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |
| Fecha de creacion / actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento
El modelo base es un MoE con bucles: las capas nucleo `L06`–`L17` se ejecutan con `num_passes = 3` en inferencia, de modo que 24 capas fisicas producen 48 capas logicas. Cada capa MoE tiene 128 expertos, de los que 8 se activan por token. El pipeline declarado es `image-text-to-text`, por lo que existe un codificador de vision emitido aparte como proyector `mmproj`. No se dispone de datos publicados en la informacion suministrada sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni datos del entrenamiento multimodal.

Esta cuantizacion concreta aplica una estrategia de sensibilidad por capas inspirada en observaciones de `SyzygyResearch/Majorana-1`, segun las cuales las capas con bucle y los pesos `down_proj` concentran la mayor sensibilidad al ruido de cuantizacion. El procedimiento realizado es:

- Se conservan de `unsloth/Inkling-2-Mini-GGUF` (`UD-IQ1_S`, 7.404,6 MiB) todos los tensores no expertos (backbone, atencion, embeddings) y las 24 capas de `ffn_down_exps` (23 en `Q2_0` y `L09` en `NVFP4`), para evitar el fallback de alineamiento con `ncols = 1152` y el bug de imatrix con `Q2_0` naive de `llama-quantize b13002`.
- Se conservan tambien las 4 capas nucleo de mayor sensibilidad (`L09`, `L11`, `L15`, `L16`) de `ffn_gate_up_exps`, cuantizadas en `IQ2_XS` / `IQ2_S`.
- Se trasplantan de `AtomicChat/Inkling-2-Mini-GGUF` (`AD-IQ1_S`, 6.562,7 MiB) las 20 capas restantes de `ffn_gate_up_exps.weight` (derivadas de BF16 en `IQ1_S`).
- Se reinician a `1.0f` los 20 tensores `blk.L.ffn_gate_up_exps.scale` trasplantados. El autor documenta que los tensores auxiliares `F32[128]` de `Unsloth` tenian valores en torno a `0,0001` y que, sin este reinicio, las capas trasplantadas se reducian unas 10.000 veces y la perplejidad se disparaba a 140,8–265,3.
- El proyector `mmproj` en `Q8_0` se cuantiza desde `mmproj-F16.gguf` de Unsloth (609,73 MiB), con ahorro declarado de unos 750 MiB de RAM privada pico en CPU y resultado 4/4 en pruebas A/B multimodales locales (descripcion de escena, dos graficas cientificas, OCR de recibos con aritmetica y resistencia a inyeccion de prompt visual).

## Capacidades
- Generacion de texto y razonamiento en modo "thinking", controlable mediante `--reasoning on` y `--reasoning-budget` en `llama.cpp`; la build se evalua con presupuestos de 2048 y 6144 tokens.
- Seguimiento de instrucciones verificable (familia IFEval): formato detectable, contenido detectable, restricciones de inicio y fin, y categorias de idioma con 100 % de acierto en la evaluacion publicada.
- Razonamiento matematico y resolucion de problemas de competicion (AIME 2025 y AIME 2026).
- Generacion y asistencia de codigo: el autor menciona la preservacion de la calidad de "reasoning, coding, instruction-following" en la seleccion de la mezcla, aunque no publica benchmarks de codigo.
- Capacidad multimodal imagen-texto: entrada de imagenes mediante el proyector `mmproj` en `Q8_0` (descripcion de escenas, lectura de graficas y OCR).
- Capacidades conversacionales multi-turno (etiqueta `conversational`, plantilla Jinja cargada con `--jinja`).
- Idiomas: ingles y chino.
- Ejecucion en CPU con poca RAM (etiquetas `low-ram`, `cpu`) y compatibilidad con endpoints (`endpoints_compatible`).
- No hay informacion disponible sobre soporte de tool calling / function calling, uso de agentes o multi-step reasoning mas alla del razonamiento interno por pasos.

## Casos de uso
- Ordenador portatil con 16 GB de RAM sin GPU: inferencia local de un MoE multimodal de 26B con unos 7 GiB de pesos, usando `llama.cpp` en CPU; el ahorro de ~750 MiB de RAM privada pico del `mmproj` `Q8_0` respecto al `F16` es directamente aplicable a este limite de memoria.
- Analisis de graficas e imagenes cientificas offline: el proyector `Q8_0` paso las pruebas locales de doble grafica cientifica, por lo que sirve para extraer tendencias y valores de figuras sin enviar datos a servicios externos.
- OCR con aritmetica en entornos privados: la prueba A/B de recibos con calculo asociado sugiere utilidad para digitalizacion de documentos contables en maquinas aisladas, con la cautela de que no se publica una tasa de error de OCR.
- Evaluacion y pruebas de pipelines de instrucciones: con un promedio de 86,53 % en la metrica combinada de IFEval, el modelo es utilizable como banco de pruebas para validar prompts con restricciones de formato antes de pasar a modelos mayores.
- Prototipado de razonamiento matematico en entornos sin GPU: con 53,33 % en AIME 2025 y 36,67 % en AIME 2026 bajo un presupuesto de 6144 tokens, permite iterar sobre prompts y politicas de presupuesto de razonamiento en hardware modesto.
- Investigacion sobre cuantizacion de MoE: la build documenta con precisión el efecto de los tensores `scale` de expertos y sirve como caso de estudio reproducible para quien construya mezclas personalizadas con `llama-quantize`.
- Despliegue en servidores con requisitos de confidencialidad y presupuesto de memoria muy ajustado, mediante el servidor `llama.cpp` y la plantilla Jinja para conversaciones con etiquetas think.

## Benchmarks y rendimiento

Perplejidad en corpus mixto retenido (`llama.cpp b13002`, menor es mejor):

| Variante | Tamano | Perplejidad retenida |
|---|---:|---:|
| `GOLD_Q8_0` (referencia) | 27,74 GB | 3,1624 |
| `unsloth/Inkling-2-Mini-UD-IQ1_S` | 7.404,6 MiB (7,76 GB) | 3,3958 ± 0,3065 |
| `S2_peak4_iq2` (esta build) | 6.756,6 MiB (6,60 GiB) | 3,5576 ± 0,3139 |
| `AtomicChat/Inkling-2-Mini-AD-IQ1_S` | 6.562,7 MiB (6,88 GB) | 3,9367 ± 0,3546 |

Frente a `AtomicChat AD-IQ1_S` mejora 0,3791 de perplejidad por 193,9 MiB adicionales; frente a `Unsloth UD-IQ1_S` reduce 648,0 MiB.

IFEval (`google/IFEval`, 541 prompts / 834 instrucciones; `--reasoning-budget 2048`, `max_tokens=3584`, decodificacion greedy, `temp=0.0`, `top_p=1.0`, semilla 42, Tesla T4):

| Metrica | Resultado | Aprobados / total |
|---|---:|---:|
| Prompt-level strict | 83,18 % | 450 / 541 |
| Prompt-level loose | 86,69 % | 469 / 541 |
| Instruction-level strict | 86,93 % | 725 / 834 |
| Instruction-level loose | 89,33 % | 745 / 834 |
| Media de las 4 metricas | 86,53 % | — |

Categorias mas fuertes: `language` 100,0 %, `detectable_format` 95,5 %, `detectable_content` 94,3 %, `startend` 92,5 %. Categorias debiles: `keywords:letter_frequency` 54,5 % (limitacion habitual de tokenizadores BPE). Se registraron 17 respuestas vacias que agotaron el tope de 3584 tokens antes de cerrar el bloque de razonamiento.

AIME 2025 y AIME 2026 (60 problemas; `--reasoning-budget 6144`, `max_tokens=8192`):

| Benchmark | Precision | Resueltos / total | Terminados dentro de 6K | Agotaron 6K |
|---|---:|---:|---:|---:|
| AIME 2025 (`MathArena/aime_2025`) | 53,33 % | 16 / 30 | 10 / 10 (100 %) | 6 / 20 |
| AIME 2026 (`MathArena/aime_2026`) | 36,67 % | 11 / 30 | 5 / 5 (100 %) | 6 / 25 |
| Combinado | 45,00 % | 27 / 60 | 15 / 15 (100 %) | 12 / 45 |

Advertencia del autor: la mayoria de tablas de referencia en precision completa usan presupuestos de 16K–32K tokens, por lo que estas cifras no son directamente comparables con lideres publicados con presupuestos mayores. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni para el proyector de vision fuera de las pruebas A/B cualitativas.

## Requisitos de hardware
- VRAM o RAM estimada para inferencia: 6,60 GiB (7.084.815.808 bytes) para los pesos principales mas 327,54 MiB (343.453.120 bytes) del proyector de vision; el autor indica que encaja en equipos con 16 GB de RAM sin GPU dedicada y en un presupuesto de unos 7 GiB de RAM para los pesos.
- GPU recomendadas: no disponible como recomendacion del autor. La evaluacion publicada se ejecuto en una Tesla T4 (16 GB de VRAM), con `llama.cpp b13002`.
- Cabida en GPU de consumo: no se publican mediciones, pero el peso de 6,60 GiB permite teoricamente cargar el modelo completo en GPUs de 8 GB o superiores dejando margen para la cache KV, cuyo tamano depende de la longitud de contexto y no se especifica.
- Opciones de despliegue: `llama.cpp` (b13002 o superior, con `--jinja` y soporte de `--reasoning on` y `--reasoning-budget`); otros runtimes no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible. El autor solo reporta el ahorro de unos 750 MiB de RAM privada pico en CPU al usar el proyector en `Q8_0`, sin cifras de velocidad en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad retenida | Tamano | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `S2_peak4_iq2` (esta build) | 26,07B (MoE con bucle) | no disponible | 3,5576 ± 0,3139 | 6,60 GiB + 327,54 MiB | Apache-2.0 | GGUF en el Hub, `llama.cpp` b13002+ |
| `unsloth/Inkling-2-Mini-UD-IQ1_S` | 26,07B (MoE con bucle) | no disponible | 3,3958 ± 0,3065 | 7.404,6 MiB | Apache-2.0 | GGUF en el Hub |
| `AtomicChat/Inkling-2-Mini-AD-IQ1_S` | 26,07B (MoE con bucle) | no disponible | 3,9367 ± 0,3546 | 6.562,7 MiB | Apache-2.0 | GGUF en el Hub |
| `GOLD_Q8_0` (referencia) | 26,07B (MoE con bucle) | no disponible | 3,1624 | 27,74 GB | Apache-2.0 (modelo base) | GGUF en el Hub |

Todas las alternativas comparten modelo base, por lo que la comparacion se limita al equilibrio tamano-perdida de calidad. No se dispone de informacion sobre modelos de otros desarrolladores comparables en la informacion suministrada.

## Limitaciones y advertencias
- La build es una creacion de terceros (`zgL34ACw7S`) con 0 descargas y 0 likes; no cuenta con validacion de la comunidad en el momento de la consulta.
- Al ser una mezcla personalizada de tensores, Hugging Face no puede inferir una etiqueta de cuantizacion estandar y su estimador automatico de hardware no la mostrara correctamente; el autor indica que no afecta a la descarga ni a la ejecucion en `llama.cpp` b13002+.
- La cuantizacion a 2 bits y a 1 bit en los expertos implica perdida frente a `Q8_0`: 0,3952 de perplejidad adicional respecto a la referencia.
- Sin el reinicio de los tensores `scale` a `1.0f` la perplejidad se degrada hasta 140,8–265,3; cualquier re-cuantizacion o fusion posterior de esta build debe respetar esa condicion.
- En IFEval se registraron 17 respuestas vacias por agotamiento del limite de 3584 tokens antes de cerrar el bloque de razonamiento: los presupuestos de tokens deben dimensionarse con margen.
- Debilidad conocida en `keywords:letter_frequency` (54,5 %), atribuida a limitaciones del tokenizador BPE.
- En AIME el modelo agoto el presupuesto de 6144 tokens en 12 de 45 problemas; las cifras obtenidas con presupuestos mayores no estan publicadas.
- El modelo base es un MoE con bucles que ejecuta las capas `L06`–`L17` tres veces; el coste computacional real es superior al que sugiere el numero de capas fisicas, aunque no se publican mediciones de latencia.
- Idiomas limitados a ingles y chino, segun los metadatos; no hay evaluacion de otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, calibracion ni tasas de alucinacion. Las pruebas multimodales se reducen a 4 casos cualitativos.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan en la informacion disponible las condiciones de los datasets de entrenamiento del modelo base ni clausulas adicionales de sus autores originales.
- Longitud de contexto no disponible: no puede dimensionarse la cache KV ni garantizarse en tareas de contexto largo.
- No hay datos sobre soporte real de tool calling, function calling ni flujos de agentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zgL34ACw7S/Inkling-2-Mini-Surgical-IQ2-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Cuantizacion de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Referencia sobre sensibilidad por capas: https://huggingface.co/SyzygyResearch/Majorana-1
