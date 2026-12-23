# vitamin-browser/futamura-26b

## Resumen

Futamura-26B es un adaptador LoRA de rango 64 publicado por `vitamin-browser` sobre el modelo base `thinkingmachines/Inkling-2-Mini`, con 26,4 mil millones de parámetros totales, 3,4 mil millones activos y 5,4 mil millones efectivos. Forma parte del proyecto `lm.exe`, cuyo objetivo es entrenar modelos de lenguaje para ejecutar, especializar y optimizar software real y especificaciones en lenguaje natural emitiendo llamadas a efectos secundarios con orden causal (`fs.*`, `http.request`, `db.*`, `env.*`, `kv.*`, `proc.*`, `net.*`, `dom.commit`, `coro.*`) y resultados semánticos verificados, sin invocar un intérprete externo en tiempo de inferencia.

El modelo se presenta como el "campeón" actual de la línea `lm.exe`, entrenado exclusivamente con software de código abierto permisivo y verificación semántica al 100 %. La propuesta técnica es una computación diferenciable semántica: un único modelo neuronal que internaliza la semántica de ejecución de decenas de lenguajes, repositorios multiarchivo, E/S con estado, verificadores formales y corrutinas reanudables, manteniendo además el rendimiento general del modelo base y la transferencia zero-shot a lenguajes no vistos.

Su relevancia radica en que demuestra que un adaptador LoRA puede adquirir capacidades de ejecución de código verificadas sin degradar la retención general, y en que la model card expone una hoja de ruta hacia un modelo recurrente mucho más pequeño (clase 2B) destilado a partir de las trazas verificadas generadas por este 26B. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (no se detalla la arquitectura interna de `thinkingmachines/Inkling-2-Mini`); adaptador PEFT LoRA de rango 64 unificado |
| Parametros totales | 26,4B (modelo base + adaptador) |
| Parametros activos | 3,4B activos / 5,4B efectivos (el modelo base es de arquitectura Mixture-of-Experts segun los datos de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados como adaptador LoRA en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (tamano del repo: 11,9 GB) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Libreria | PEFT |
| Pipeline | Reinforcement learning |
| Fecha de creacion | 2026-12-10 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

Futamura-26B no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 64 unificado aplicado sobre `thinkingmachines/Inkling-2-Mini`. El modelo base tiene 26,4B parámetros totales con 3,4B activos y 5,4B efectivos, lo que indica una arquitectura Mixture-of-Experts dispersa. El adaptador se publica en formato PEFT sobre safetensors, con un repositorio de 11,9 GB. No se detalla en la información disponible la profundidad, el número de cabezas de atención, la dimensión de las capas ni la ventana de contexto del modelo base.

El entrenamiento se realizó mediante refuerzo (pipeline `reinforcement-learning`, con las etiquetas `opsd` y `tinker`), sobre tareas cosechadas exclusivamente de repositorios de código abierto con licencias permisivas (MIT, Apache-2.0, BSD, ISC, Zlib). La captura de efectos se hizo a nivel de sistema operativo con `strace -f`, un proxy HTTP/TCP en loopback y captura en proceso de V8, Python, SQLite y WASM, y la evaluación usa un grader de efectos con DAG causal. El checkpoint publicado corresponde a la etapa 16c (rango 64), descrito como "Anti-Saturation RL + All-Capabilities Preservation + Bold Semantic Healing + Native Lean 4 Proof Polish", con verificación 9/9 en Canary Gate v2. La model card menciona 21.000+ trayectorias sin fuga y 75.000+ llamadas a herramientas canónicas repartidas en 8 familias de capacidades. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable es el entrenamiento con recompensas basadas en verificación semántica (valores de retorno planos, cuerpos JSON HTTP semánticos, cabeceras HTTP insensibles a mayúsculas, coincidencia de orden parcial sobre DAG causal para efectos concurrentes y estado final real del mundo) en lugar de coincidencia literal de cadenas o ceremonia de alias de punteros. La model card también describe la intención de usar Effect-BPTT supervisado sobre trayectorias verificadas para entrenar un modelo recurrente continuo por chunks en el futuro.

## Capacidades

- Ejecución directa poliglota en más de 30 lenguajes: JS, TS, Python, C, C++, Rust, Go, Java, Zig, WASM, Ruby, PHP, Haskell, OCaml, Erlang, Prolog, Forth, Racket, Bash, Perl, Lua, Tcl, AWK, jq, SQL/SQLite, Janet, Nim y Elixir.
- Transferencia zero-shot a 50 lenguajes exóticos no vistos: 36,0 % en AlienLangBench v1 frente al 28,0 % del modelo base.
- Emisión de llamadas a efectos secundarios con orden causal: `fs.*`, `http.request`, `db.*`, `env.*`, `kv.*`, `proc.*`, `net.*`, `dom.commit`, `coro.*` y controles de hardware/física.
- Reparación semántica de programas reales con bugs, incompletos o con fallos del host: 22/40 (55,0 %) en `exec_and_patch` nativo y 18/32 (56,25 %) en las familias A–D de reparación semántica agresiva, frente a 0/32 de una CPU clásica.
- Ejecución de repositorios multiarchivo con estado y E/S reales, incluyendo suites de pruebas sandboxeadas sobre OSS real (`deep_crossfile_crash`, `real_git_bug_commit`, `multifile_draft_incomplete`).
- Corrutinas reanudables y agentes persistentes: `coro.spawn`, `coro.resume`, `coro.fork`.
- Verificadores formales y pulido de pruebas en Lean 4 nativo.
- Solucionadores numéricos y especificaciones en lenguaje natural.
- Retención de capacidades generales del modelo base y mejora en lenguajes fuera de distribución.
- No se documenta soporte de visión, audio ni tool calling en el sentido convencional de function calling; la interfaz de herramientas es el propio conjunto de efectos `lm.exe`.

## Casos de uso

- Ejecución de código sin intérprete externo en entornos aislados: el modelo puede emitir directamente las llamadas `fs.*`, `proc.*` y `net.*` necesarias para ejecutar un script o un programa multiarchivo, lo que resulta útil en sandboxes donde no se quiere levantar un runtime completo y se acepta verificación semántica del estado final.
- Reparación automática de repositorios con bugs reales: en pipelines de mantenimiento de código abierto, el modelo puede recibir un commit con fallo (`real_git_bug_commit`) y producir un parche ejecutable verificado, con una tasa documentada del 55 % en `exec_and_patch`, adecuado como primer filtro antes de revisión humana.
- Migración y portabilidad entre lenguajes: al internalizar más de 30 lenguajes y transferir zero-shot a 50 exóticos, puede usarse para traducir fragmentos entre lenguajes emitiendo las llamadas de efectos equivalentes y verificando el resultado con el grader causal.
- Orquestación de agentes persistentes con corrutinas: `coro.spawn` y `coro.resume` permiten modelar subagentes que suspenden y reanudan estado, útil en flujos de automatización de larga duración donde el estado debe sobrevivir entre turnos.
- Verificación formal asistida en Lean 4: el checkpoint incluye pulido de pruebas nativas, por lo que puede emplearse como asistente para completar y corregir demostraciones en pipelines de verificación formal.
- Simulación con controles de hardware y física: las llamadas `dom.commit` y los controles de hardware/física permiten usar el modelo en entornos de simulación interactiva donde las acciones tienen efectos observables y verificables.
- Generación de trayectorias de entrenamiento para destilación: la model card indica que Futamura-26B genera y verifica las trayectorias (21.000+ sin fuga) que alimentarán el futuro modelo recurrente de clase 2B, por lo que puede usarse como profesor en pipelines de destilación.
- Evaluación de robustez de software: `BugResilienceBench v2` y `AlienLangBench v1` permiten usar el modelo como sujeto de pruebas para medir resistencia a fallos y generalización a lenguajes no vistos.

## Benchmarks y rendimiento

| Benchmark | Futamura-26B | Modelo base (Inkling-2-Mini) | Notas |
|---|---|---|---|
| AlienLangBench v1 (50 lenguajes exóticos no vistos) | 36,0 % | 28,0 % | Transferencia zero-shot |
| BugResilienceBench v2 — `exec_and_patch` nativo | 22/40 (55,0 %) | No disponible | Reparación de programas reales con bugs |
| BugResilienceBench v2 — familias A–D de reparación semántica | 18/32 (56,25 %) | 0/32 (CPU clásica) | Comparación frente a CPU clásica, no frente al base |
| Canary Gate v2 | 9/9 PASS | No disponible | Verificación interna del checkpoint etapa 16c |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otros benchmarks estándar de razonamiento, código o matemáticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 26,4B parámetros totales y 3,4B activos, en precisión bf16 el modelo completo requiere del orden de 52 GB de VRAM; en cuantización de 8 bits, alrededor de 26 GB; en 4 bits, alrededor de 13 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados en la model card.
- GPU recomendadas: no se documentan GPU concretas. Por tamaño, un modelo de 26,4B en bf16 encaja en A100 80 GB o H100; en cuantización de 8 bits puede caber en A100 40 GB; en 4 bits podría caber en RTX 4090 24 GB, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: no confirmado. El adaptador LoRA en safetensors pesa 11,9 GB, pero la inferencia requiere cargar el modelo base completo, por lo que el requisito real depende del base y de la cuantización elegida.
- Opciones de despliegue: no se documentan. El formato es PEFT LoRA, por lo que se cargaría con la librería `peft` sobre el modelo base; no hay indicios de soporte GGUF, llama.cpp, Ollama, vLLM ni TGI. El autor ofrece un sampler Tinker zero-GPU (`tinker://d89cd714-aa1c-515a-897e-0ad3e11a6ccf:train:0/sampler_weights/stage17-final-000028`) para muestrear sin GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Futamura-26B | 26,4B totales / 3,4B activos / 5,4B efectivos | No disponible | AlienLangBench v1: 36,0 %; BugResilienceBench v2: 55,0 % en `exec_and_patch` | Apache 2.0 | Adaptador LoRA en Hugging Face + sampler Tinker |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,4B totales / 3,4B activos (según datos de Futamura-26B) | No disponible | AlienLangBench v1: 28,0 % | No disponible | Hugging Face |
| Modelos de ejecución de código con intérprete externo (por ejemplo, agentes con sandbox) | Variable | Variable | No comparable directamente: requieren runtime externo | Variable | Variable |
| CPU clásica como baseline de BugResilienceBench v2 | N/A | N/A | 0/32 en familias A–D de reparación semántica | N/A | N/A |

No se dispone de comparativas publicadas frente a otros modelos de la misma categoría (ejecución de código diferenciable) en la información proporcionada. La única comparación directa documentada es contra el modelo base y contra una CPU clásica como baseline.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos. Al estar entrenado solo con repositorios de código abierto permisivos, el modelo puede heredar los sesgos y estilos de ese corpus.
- Riesgo de alucinación: la verificación semántica reduce el riesgo de efectos incorrectos en las tareas entrenadas, pero no hay datos sobre la tasa de alucinación fuera de distribución ni sobre la fiabilidad en tareas generales de lenguaje.
- Limitaciones de contexto e idioma: el único idioma declarado es inglés (`en`); no se especifica la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas. La transferencia zero-shot a lenguajes exóticos es del 36,0 %, lejos de un uso fiable sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene licencia no disponible en la información proporcionada; conviene verificar su licencia antes de un despliegue comercial, ya que el adaptador hereda restricciones del base.
- Caveats para producción: el modelo emite llamadas a efectos secundarios reales (`fs.*`, `proc.*`, `net.*`, `db.*`), por lo que requiere un sandbox con permisos acotados y verificación posterior; no debe conectarse a sistemas de producción sin aislamiento. El pipeline declarado es `reinforcement-learning` y el formato es un adaptador LoRA, no un modelo autónomo: la inferencia exige cargar el base y aplicar el adaptador con PEFT. No hay soporte documentado de cuantización, vLLM ni llama.cpp, lo que limita las opciones de despliegue de baja latencia. Las tasas de éxito en reparación semántica (55,0 % y 56,25 %) implican que aproximadamente la mitad de los intentos fallan y deben filtrarse con verificación automática. Los checkpoints Tinker referenciados en la model card son recursos externos que pueden caducar o no estar disponibles públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/futamura-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sampler Tinker (checkpoint etapa 16c, rango 64): `tinker://d89cd714-aa1c-515a-897e-0ad3e11a6ccf:train:0/sampler_weights/stage17-final-000028`
- Pesos Tinker de origen: `tinker://d89cd714-aa1c-515a-897e-0ad3e11a6ccf:train:0/weights/stage17-final-000028`
- Checkpoint previo etapa 15 (rango 64, 9/9 gated): `tinker://b61f60ad-5959-589d-8d1a-f45d7f5fb283:train:0/sampler_weights/stage17-final-000020`
- Checkpoint etapa 14 (rango 32): `tinker://a8b2e545-1ffe-561e-a7f4-c077a7db53e1:train:0/sampler_weights/stage17-final-000020`
- Checkpoint etapa 7H: `tinker://fdbf675e-79f2-5089-9978-d67dbb97f2ae:train:0/sampler_weights/stage17-final-000006`
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
