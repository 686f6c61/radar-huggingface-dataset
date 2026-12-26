# vitamin-browser/futamura-26b

## Resumen

Futamura-26B es un adaptador LoRA de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el autor `vitamin-browser` (los pesos se publican también bajo el identificador `gabrielpickard/futamura-26b`). Forma parte del proyecto `lm.exe`, cuyo objetivo es entrenar modelos de lenguaje para ejecutar, especializar y optimizar software real y especificaciones en lenguaje natural emitiendo llamadas a efectos secundarios ordenadas causalmente (`fs.*`, `http.request`, `db.*`, `env.*`, `kv.*`, `proc.*`, `net.*`, `dom.commit`, `coro.*`) y resultados semánticos verificados, sin invocar un intérprete externo en tiempo de inferencia.

El modelo declara 26,4B parámetros totales, 3,4B activos y 5,4B efectivos, lo que indica que el modelo base es de arquitectura híbrida o de mezcla de expertos, aunque la model card no detalla la arquitectura del backbone. Los pesos se distribuyen como adaptador PEFT en formato safetensors (20,8 GB en el repositorio) bajo licencia Apache 2.0, con etiquetas que apuntan a aprendizaje por refuerzo, ejecución de código, computación diferenciable y proyecciones de Futamura.

Su relevancia actual radica en la propuesta de "computación semántica diferenciable": el modelo se evalúa con verificación semántica real (retornos de funciones, cuerpos HTTP, estado final del mundo) en lugar de coincidencia textual, y publica resultados propios en síntesis de pruebas formales Lean 4, reparación de programas de código abierto y ejecución políglota en más de 30 lenguajes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del backbone no disponible |
| Parámetros totales | 26,4B (según model card) |
| Parámetros activos | 3,4B activos / 5,4B efectivos (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA, safetensors (tamaño del repositorio: 20,8 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 64 entrenado sobre `thinkingmachines/Inkling-2-Mini`. La model card no especifica la arquitectura interna del backbone (transformer denso, MoE o híbrida), aunque los números declarados de parámetros totales, activos y efectivos son compatibles con un modelo de mezcla de expertos. La librería declarada es `peft` y el pipeline dentro de Hugging Face es `reinforcement-learning`.

El entrenamiento combina aprendizaje por refuerzo con OPSD (Privileged Hidden-Source OPSD, con `source_oracle`) y un entorno denominado Tinker. Las tareas se extraen de repositorios de código abierto con licencias permisivas (MIT, Apache-2.0, BSD, ISC, Zlib) y se corrigen mediante verificación semántica: valores de retorno planos, cuerpos JSON HTTP, cabeceras HTTP insensibles a mayúsculas, correspondencia de orden parcial mediante DAG causal para efectos concurrentes y estado final real del mundo. La model card menciona varias etapas de entrenamiento (Stage 14 a Stage 23f), con un checkpoint campeón de Stage 23f que incorpora Lean 4 con turno de verificador enmascarado, "Wave-25 No-Overheal/Specialize" y RL con guarda P2. No se indican el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto, razonamiento y síntesis de pruebas formales en Lean 4.37.1 sobre el conjunto `miniF2F-test`.
- Ejecución directa y especialización de software de código abierto en más de 30 lenguajes, incluidos JS, TS, Python, C, C++, Rust, Go, Java, Zig, WASM, Ruby, PHP, Haskell, OCaml, Erlang, Prolog, Forth, Racket, Bash, Perl, Lua, Tcl, AWK, jq, SQL/SQLite, Janet, Nim y Elixir.
- Emisión de efectos secundarios de sistema operativo, red, base de datos y navegador con orden causal (`fs.*`, `http.request`, `db.exec`, `db.query`, `env.*`, `kv.*`, `proc.*`, `net.*`, `event.recv`, `dom.commit`, `storage.*`, `worker.*`), respetando dependencias RAW/WAR/WAW y concurrencia conmutativa.
- Corrutinas reanudables de primera clase (`coro.spawn`, `coro.resume`, `coro.yield`, `coro.fork`) con ramas especulativas conmutativas en el DAG causal.
- Reparación de programas defectuosos o incompletos multiarchivo (`BugResilienceBench v2`).
- Optimización numérica y HPC de kernels en C++, Rust, Go y Python, con evaluadores continuos `tinker_num`.
- Ejecución de especificaciones en lenguaje natural sin código fuente (`spec_to_exec`), reducción a pseudocódigo ejecutable (`lm.pseudo/1`), transpilación entre lenguajes y evaluación parcial (proyecciones de Futamura).
- No se documenta soporte de tool calling genérico ni function calling al estilo de APIs estándar; el mecanismo de acciones es el conjunto propio de llamadas a efectos.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Reparación automática de código en producción: el modelo puede recibir un programa multiarchivo con errores de compilación o ejecución y emitir directamente el parche junto con las llamadas de sistema necesarias para validarlo en un sandbox; en la model card se reporta 15/32 en `exec_and_patch` nativo sobre familias de `BugResilienceBench v2`.
- Síntesis de pruebas formales: generación de pruebas Lean 4 verificadas por kernel para teoremas de `miniF2F`, útil en pipelines de verificación formal de matemáticas y software crítico; se reporta 21/58 en `direct_1shot` y 25/58 en bucle formal.
- Orquestación de agentes con efectos reales: el modelo puede gestionar flujos que escriben ficheros, ejecutan consultas SQLite, levantan peticiones HTTP locales y actualizan estado de un navegador, con orden causal explícito, lo que reduce la necesidad de un intérprete intermedio.
- Automatización de tareas de administración de sistemas en entornos aislados: emisión de llamadas `proc.*`, `net.*` y `fs.*` ordenadas para scripts de despliegue o migración, con verificación del estado final del sistema.
- Optimización de kernels numéricos: ajuste de rutinas C++/Rust/Go/Python con evaluadores continuos en dominios como ODE, problemas cuadráticos, SPICE o cinemática inversa, donde el modelo emite variantes y recibe recompensa por optimalidad.
- Transpilación y portabilidad entre lenguajes: conversión de un programa de un lenguaje a otro mediante reducción a `lm.pseudo/1` y posterior bajada al lenguaje destino, útil en migraciones de bases de código.
- Evaluación de especificaciones sin código fuente: generación de implementaciones ejecutables a partir de una especificación en lenguaje natural (`spec_to_exec`), aplicable a prototipado rápido y generación de pruebas de conformidad.
- Ejecución políglota de fragmentos desde un único modelo: sustitución de intérpretes heterogéneos en entornos de evaluación o análisis de código, con resultados contrastados frente al modelo base.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor y deben tratarse como cifras autoreportadas, no verificadas de forma independiente.

| Benchmark | Métrica | Resultado | Comparación declarada |
|---|---|---|---|
| Canary Gate v2 | Pase global | 9/9 | Mejor histórico del proyecto |
| Canary Gate v2 | P1 | 62,5 % | — |
| Canary Gate v2 | P2 | 91,7 % | — |
| Canary Gate v2 | P4 | 66,7 % | — |
| Canary Gate v2 | Bucles | 5,6 % | — |
| BugResilienceBench v2 | Directo | 19/40 | Récord del proyecto |
| BugResilienceBench v2 | Nativo | 20/40 | Récord del proyecto |
| BugResilienceBench v2 | Conjunto | 14/40 | Récord del proyecto |
| BugResilienceBench v2 (Familias A-D) | `direct_exec` | 12/32 (37,5 %) | 0/32 en CPU clásica |
| BugResilienceBench v2 (Familias A-D) | `exec_and_patch` nativo | 15/32 (46,9 %) | `multifile_draft 5/8`, `deep_crossfile 4/8`, `stateful_host 4/8` |
| miniF2F-Lean4 | `direct_1shot` | 21/58 (36,2 %) | Récord del proyecto |
| miniF2F-Lean4 | `formal_loop` | 20/58 (34,5 %) | 1,60 RPC de kernel por QED |
| miniF2F-Lean4 | `blind_pass@4` | 31/58 (53,4 %) | +6,8 pp frente a Stage 19n; supera a base 28/58 y Rank-32 30/58 |
| Wave 30B+34 (retención frente al base) | Precisión | 87,5 % (21/24) | — |
| Stage 6 (concurrencia) | Precisión | 58,3 % | — |
| Stage 7+8A (canarios numéricos) | Precisión | 41,7 % | — |
| `tinker_num` (optimización continua) | Tracks ganados | 14/21 | +2 frente a Stage 19n |
| PromptableSoftwareBench | Global | 11/36 | — |
| PromptableSoftwareBench `psb_17C_single` | Precisión | 6/8 (75,0 %) | — |
| PromptableSoftwareBench `psb_17D` | Precisión | 4/12 (33,3 %) | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio del adaptador ocupa 20,8 GB, y el modelo cuenta con 26,4B parámetros totales, por lo que la inferencia requiere además cargar el backbone `Inkling-2-Mini`.
- GPU recomendadas: no disponibles. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no determinada; no hay datos de cuantización que permitan estimar si cabe en tarjetas de consumo.
- Opciones de despliegue: pesos PEFT (librería `peft`) y un sampler remoto de Tinker identificado como `tinker://cae132d7-a0d0-569f-a037-3902932456fd:train:0/sampler_weights/stage17b-rl-final-000002`, que permite inferencia "Zero-GPU" a través de la plataforma Tinker. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona que el checkpoint Stage 23f logra el `blind_pass@4` en aproximadamente 1,8 veces menos tiempo hasta QED que versiones anteriores, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Futamura-26B (este modelo) | 26,4B totales / 3,4B activos / 5,4B efectivos | No disponible | miniF2F-Lean4 `blind_pass@4` 31/58; BugResilienceBench v2 19/40 directo | Apache 2.0 | PEFT LoRA en Hugging Face y sampler Tinker |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | No disponible | No disponible | miniF2F-Lean4 `blind_pass@4` 28/58 | No disponible | Hugging Face |
| `gabrielpickard/futamura-26b` (mismo adaptador, identificador alternativo) | 26,4B | No disponible | Etapas anteriores (Stage 20c, 19n y previas) | Apache 2.0 | PEFT LoRA en Hugging Face |
| Otras alternativas de modelos de ejecución de código o agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card no proporciona comparativas con modelos externos al proyecto; las únicas referencias son el modelo base y versiones anteriores del propio adaptador.

## Limitaciones y advertencias

- Las cifras de benchmarks son autoreportadas en la model card y no se acompañan de artefactos de evaluación reproducibles en la información disponible.
- El entrenamiento se apoya en verificación semántica en sandboxes propios (POSIX virtual, SQLite, HTTP en loopback, DOM reactivo); el comportamiento fuera de esos entornos de efectos no está documentado.
- Idioma: solo inglés declarado, lo que puede penalizar el rendimiento en otros idiomas, incluido el castellano.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en tareas con ventanas largas.
- La tasa de bucles declarada en Canary Gate v2 es del 5,6 %, lo que implica riesgo de generación cíclica en algunos casos.
- Riesgo de alucinación en la emisión de llamadas a efectos: el modelo puede referenciar rutas, endpoints o esquemas inexistentes, por lo que se recomienda ejecutar siempre en un sandbox con límites de recursos y permisos mínimos.
- Licencia Apache 2.0: uso comercial permitido con atribución, sin restricciones para el adaptador. La licencia del backbone (`Inkling-2-Mini`) no está confirmada y debe verificarse antes de un despliegue comercial.
- Al ser un adaptador LoRA, requiere cargar el modelo base junto con los pesos PEFT; la calidad final depende de que la versión concreta del backbone coincida con la esperada.
- La compuerta de calidad del proyecto contempla pasos P1, P2 y P4, pero no se describe un protocolo de seguridad independiente.
- Los identificadores de Tinker y las etapas de entrenamiento pueden cambiar; los checkpoints previos se referencian en la model card pero no se garantiza su permanencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/futamura-26b
- Modelo base en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador con identificador alternativo en Hugging Face: https://huggingface.co/gabrielpickard/futamura-26b
- Sampler Tinker (Stage 23f): `tinker://cae132d7-a0d0-569f-a037-3902932456fd:train:0/sampler_weights/stage17b-rl-final-000002`
- Checkpoints Tinker previos mencionados en la model card:
  - `tinker://8a1d48ea-7c6d-5114-8945-08a8df0a3597:train:0/sampler_weights/stage17b-rl-final-000002`
  - `tinker://c0e96fff-b6a0-5038-9c02-5d199427d6da:train:0/sampler_weights/stage17-final-000004`
  - `tinker://d89cd714-aa1c-515a-897e-0ad3e11a6ccf:train:0/sampler_weights/stage17-final-000028`
  - `tinker://b61f60ad-5959-589d-8d1a-f45d7f5fb283:train:0/sampler_weights/stage17-final-000020`
  - `tinker://a8b2e545-1ffe-561e-a7f4-c077a7db53e1:train:0/sampler_weights/stage17-final-000020`
