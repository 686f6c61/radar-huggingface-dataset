# vitamin-browser/futamura-26b

## Resumen

Futamura-26B es un adaptador LoRA de rango 32 publicado por el usuario vitamin-browser sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El proyecto, denominado `lm.exe`, entrena modelos de lenguaje para ejecutar, especializar y optimizar software real y especificaciones en lenguaje natural emitiendo llamadas de efecto lateral ordenadas causalmente (`fs.*`, `http.request`, `db.*`, `env.*`, `kv.*`, `proc.*`, `net.*`, `dom.commit`, `coro.*`), con verificación semántica y sin invocar un intérprete externo en tiempo de inferencia.

El modelo combina 26,4B parámetros totales con 3,4B activos y 5,4B efectivos, lo que indica una arquitectura de mezcla de expertos heredada del modelo base. Se entrenó exclusivamente con software open source permisivo y captura de efectos a nivel de sistema operativo, con el objetivo declarado de internalizar la semántica de ejecución de decenas de lenguajes, repositorios multiarchivo, E/S con estado, verificadores formales y corrutinas reanudables, superando al modelo base en retención general y en lenguajes fuera de distribución.

Su relevancia actual radica en que propone un puente entre ejecución de software determinista y razonamiento neuronal: un único modelo que mezcla semántica de código exacta con intención en lenguaje natural y que puede especializarse sobre la marcha (proyecciones de Futamura). La model card anuncia además una hoja de ruta para destilar estas capacidades a una arquitectura recurrente de clase 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible (el recuento de parámetros sugiere mezcla de expertos) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B (5,4B efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

Futamura-26B no es un modelo entrenado desde cero, sino un adaptador LoRA unificado de rango 32 montado sobre `thinkingmachines/Inkling-2-Mini`. El recuento declarado de 26,4B parámetros totales frente a 3,4B activos y 5,4B efectivos es coherente con una arquitectura de mezcla de expertos en el modelo base, aunque la model card no detalla el número de expertos ni la configuración de atención.

El entrenamiento se realizó con refuerzo por preferencias y con el método denominado OPSD, según las etiquetas del repositorio y la descripción del pipeline (`reinforcement-learning`). Las tareas se extrajeron de repositorios open source permisivos (MIT, Apache-2.0, BSD, ISC, Zlib) y se calificaron con verificación semántica completa: valores de retorno semánticos, cuerpos HTTP en JSON, cabeceras HTTP insensibles a mayúsculas, emparejamiento de orden parcial mediante DAG causal para efectos concurrentes y estado final real del mundo. La captura de efectos se realizó con `strace -f`, proxy HTTP/TCP en loopback y captura en proceso de V8, Python, SQLite y WASM. La model card menciona más de 21.000 trayectorias sin fuga y más de 75.000 llamadas a herramientas canónicas repartidas en 8 familias de capacidades.

Como innovación técnica destacable, el proyecto propone entrenar cómputo latente mediante Effect-BPTT supervisado en lugar de refuerzo lento, aprovechando que los programas tienen efectos finales verificados y trazas de herramientas para retropropagar resultados de ejecución a través de pasos de razonamiento latente multi-fragmento. También se mencionan corrutinas persistentes de subagentes (`coro.spawn`, `coro.resume`, `coro.fork`) y ejecución diferenciable de herramientas de código dentro del propio modelo.

## Capacidades

- Ejecución directa políglota de más de 30 lenguajes: JavaScript, TypeScript, Python, C, C++, Rust, Go, Java, Zig, WASM, Ruby, PHP, Haskell, OCaml, Erlang, Prolog, Forth, Racket, Bash, Perl, Lua, Tcl, AWK, jq, SQL/SQLite, Janet, Nim y Elixir, con transferencia zero-shot a 50 lenguajes exóticos no vistos según `AlienLangBench v1`.
- Emisión de efectos laterales del sistema operativo ordenados causalmente: `fs.*`, `http.request`, `db.exec`/`db.query`, `env.*`, `kv.*`, `proc.*`, `net.*`, `event.recv`, `dom.commit`, `storage.*` y `worker.*`, respetando dependencias RAW/WAR/WAW y concurrencia conmutativa.
- Optimización numérica y HPC: optimiza kernels numéricos reales en C++, Rust, Go y Python (SIMD, solvers multihilo, PDE, SLAM, álgebra lineal, procesamiento de señales), con una puntuación media de optimalidad de 1,1845 y 34/40 (85,0 %) en tareas retenidas según la model card.
- Razonamiento multi-paso y agentes: soporte de corrutinas persistentes y subagentes con `coro.spawn`, `coro.resume` y `coro.fork`.
- Especialización y optimización de software mediante proyecciones de Futamura.
- Verificación semántica de resultados frente a estado final del mundo real.
- Capacidades multilingües limitadas al inglés según el campo de idiomas del repositorio.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Ejecución de código sin intérprete externo: el modelo emite directamente la secuencia de llamadas de efecto lateral (`fs.*`, `proc.*`) necesaria para ejecutar un script, lo que permite desplegar entornos de ejecución donde no se puede instalar un runtime completo y se requiere control granular de cada efecto.
- Automatización de tareas de sistema y DevOps: al emitir efectos `proc.*`, `net.*` y `env.*` con dependencias causales explícitas, puede orquestar operaciones de ficheros, procesos y red en sandboxes POSIX con verificación del estado final.
- Optimización de kernels numéricos: con una puntuación de optimalidad de 1,1845 y 85 % de aciertos en tareas retenidas, es adecuado para reescribir o acelerar rutinas de álgebra lineal, PDE y procesamiento de señales en C++, Rust o Go.
- Agentes con estado persistente: las corrutinas `coro.spawn`, `coro.resume` y `coro.fork` permiten mantener subagentes vivos entre turnos, útil en pipelines de automatización que requieren memoria de trabajo entre pasos.
- Interacción con bases de datos y HTTP: la emisión de `db.exec`, `db.query` y `http.request` con verificación de cuerpos JSON y cabeceras permite construir clientes de API y migraciones de datos verificables semánticamente.
- Evaluación de modelos en lenguajes exóticos: `AlienLangBench v1` y la transferencia zero-shot a 50 lenguajes lo convierten en una herramienta para probar generalización de ejecución en lenguajes poco representados.
- Investigación en cómputo diferenciable: como profesor para destilar trayectorias verificadas hacia una arquitectura recurrente de clase 2B, según la hoja de ruta declarada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Optimalidad numérica (Engine 1, tareas retenidas) | 1,1845 de media | Puntuación continua de optimalidad |
| Engine 1, tareas superadas | 34/40 (85,0 %) | Supera a las implementaciones OSS de referencia en velocidad y precisión según la model card |
| Canary Gate v2 (Stage 13 Champion) | 9/9 PASS | Verificación interna del autor |
| AlienLangBench v1 | Transferencia zero-shot a 50 lenguajes | Sin puntuación numérica publicada |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo de 26,4B parámetros totales con 3,4B activos requiere cargar los pesos del modelo base más el adaptador LoRA; en cuantización de 4 bits serían aproximadamente 13-15 GB solo de pesos, pero el dato no está confirmado por el autor.
- GPU recomendadas: no disponibles. Por tamaño, sería necesario al menos una GPU con 24 GB o superior para cuantizaciones agresivas, y A100/H100 para precisión completa.
- Cabe en GPU de consumo: no confirmado; previsiblemente solo en cuantizaciones de 4 bits en GPUs de 24 GB.
- Opciones de despliegue: el repositorio usa la librería `peft`, por lo que el despliegue natural es cargar el modelo base `thinkingmachines/Inkling-2-Mini` y aplicar el adaptador LoRA con PEFT. También se ofrece un sampler en Tinker sin GPU (`tinker://bd788dde-e7cb-579e-9751-f8327091e868:train:0/sampler_weights/stage17-final-000016`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Futamura-26B | 26,4B totales / 3,4B activos | no disponible | Ejecución de código y efectos laterales vía LoRA | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Modelo base generalista | no disponible |
| Alternativas de ejecución de código neural | no disponible | no disponible | No se identifican comparables directos en la información proporcionada | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría, ya que el enfoque de ejecución diferenciable de software con efectos laterales verificados no tiene equivalentes documentados en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` para funcionar, lo que añade dependencia y complejidad de despliegue.
- Idiomas: solo inglés según el campo de idiomas del repositorio; el rendimiento en otros idiomas naturales no está documentado.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para repositorios o conversaciones largas.
- Riesgo de alucinación en la emisión de efectos laterales: aunque el entrenamiento usa verificación semántica, no se documentan tasas de error en producción ni mecanismos de seguridad para efectos destructivos (`fs.*`, `proc.*`).
- La mayoría de las métricas (Canary Gate, optimalidad 1,1845, AlienLangBench) son verificaciones internas del autor, sin evaluación independiente ni comparación con benchmarks estándar.
- El repositorio tiene 54 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia no especificada en la información disponible, que debe verificarse antes de uso comercial.
- La model card describe una hoja de ruta futura (destilación a 2B, Effect-BPTT) que no forma parte de este artefacto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/futamura-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sampler Tinker (Stage 13 Champion): `tinker://bd788dde-e7cb-579e-9751-f8327091e868:train:0/sampler_weights/stage17-final-000016`
- Checkpoint previo (Stage 7H): `tinker://fdbf675e-79f2-5089-9978-d67dbb97f2ae:train:0/sampler_weights/stage17-final-000006`
- Pesos Tinker fuente: `tinker://bd788dde-e7cb-579e-9751-f8327091e868:train:0/weights/stage17-final-000016`
