# vitamin-browser/futamura-26b

## Resumen

Futamura-26B es un adaptador LoRA (rango 32) publicado por el usuario vitamin-browser sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo de arquitectura Mixture-of-Experts con 26,4B de parámetros totales, 3,4B activos y 5,4B efectivos. Forma parte del proyecto `lm.exe`, cuyo objetivo es entrenar modelos de lenguaje para ejecutar directamente software de código abierto, especializarlo y optimizarlo, emitiendo llamadas de efectos secundarios ordenadas causalmente (`fs.*`, `http.request`, `db.*`, `env.*`, `kv.*`, `proc.*`, `net.*`, `dom.commit`, `coro.*`) y resultados semánticos verificados sin invocar un intérprete externo en tiempo de inferencia.

El modelo se entrena exclusivamente con repositorios de código abierto permisivos (MIT, Apache-2.0, BSD, ISC, Zlib) y captura de efectos a nivel de sistema operativo, con verificación semántica del 100% de las tareas. Según la model card, cubre más de 30 lenguajes de programación, E/S con estado en sistema de ficheros, red, bases de datos y navegador, y optimización numérica de kernels reales.

Es relevante porque plantea una vía distinta a la de los modelos de código convencionales: en lugar de generar texto que luego se interpreta, el modelo internaliza la semántica de ejecución y emite llamadas de efecto verificables. El adaptador se distribuye con licencia Apache 2.0 y está pensado como profesor para destilar estas capacidades en arquitecturas recurrentes más pequeñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el modelo base thinkingmachines/Inkling-2-Mini, de tipo Mixture-of-Experts |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B activos; 5,4B efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos); el modelo ejecuta mas de 30 lenguajes de programacion |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Futamura-26B no es un modelo completo, sino un adaptador LoRA unificado de rango 32 sobre thinkingmachines/Inkling-2-Mini, un modelo base MoE con 26,4B de parámetros totales y 3,4B activos. El adaptador se entrenó con la librería PEFT y se distribuye en formato safetensors; el repositorio ocupa 3,0 GB. El entrenamiento se realizó en la infraestructura Tinker, con pesos de origen identificados en la model card y un sampler público sin GPU para muestreo inmediato.

El entrenamiento combina aprendizaje por refuerzo (RL) y OPSD sobre tareas extraídas de repositorios reales de código abierto, con captura de efectos a nivel de sistema operativo (strace, proxy HTTP/TCP en loopback, captura en proceso de V8, Python, SQLite y WASM) y un evaluador de efectos basado en DAG causal. La verificación es semántica: valores de retorno planos, cuerpos JSON HTTP, cabeceras HTTP insensibles a mayúsculas y coincidencia de orden parcial para efectos concurrentes. La model card menciona más de 21.000 trayectorias sin fugas y más de 75.000 llamadas a herramientas canónicas en 8 familias de capacidades. Como innovación destacable, el proyecto plantea entrenar computación latente mediante Effect-BPTT supervisado sobre programas con efectos finales verificados, en lugar de RL lento, y despachar subagentes persistentes mediante corrutinas (`coro.spawn`, `coro.resume`, `coro.fork`).

## Capacidades

- Ejecución directa políglota de más de 30 lenguajes: JS, TS, Python, C, C++, Rust, Go, Java, Zig, WASM, Ruby, PHP, Haskell, OCaml, Erlang, Prolog, Forth, Racket, Bash, Perl, Lua, Tcl, AWK, jq, SQL/SQLite, Janet, Nim y Elixir, con transferencia zero-shot a 50 lenguajes exóticos no vistos (AlienLangBench v1).
- Emisión de efectos secundarios de sistema operativo, red, base de datos y navegador con orden causal: `fs.*`, `http.request`, `db.exec`, `db.query`, `env.*`, `kv.*`, `proc.*`, `net.*`, `event.recv`, `dom.commit`, `storage.*`, `worker.*`, respetando dependencias RAW/WAR/WAW y concurrencia conmutativa.
- Optimización numérica y HPC de kernels reales en C++, Rust, Go y Python (solvers SIMD y multihilo, EDP, SLAM, álgebra lineal, procesamiento de señales).
- Soporte de corrutinas reanudables y subagentes persistentes para razonamiento multi-paso.
- Capacidad de especialización en tiempo de ejecución inspirada en las proyecciones de Futamura.
- Capacidades multilingües limitadas al inglés según los metadatos, aunque el dominio de ejecución cubre decenas de lenguajes de programación.
- Soporte de tool calling implícito en el paradigma de llamadas de efecto verificadas.

## Casos de uso

- Automatización de tareas de sistema con verificación: el modelo puede emitir secuencias de llamadas `fs.*`, `proc.*` y `env.*` ordenadas causalmente para tareas de administración, y el resultado se valida contra el estado final del sistema, lo que reduce la necesidad de un intérprete intermedio.
- Ejecución de código multi-lenguaje en pipelines: al cubrir más de 30 lenguajes con verificación semántica, puede integrarse en entornos de integración continua para generar y ejecutar transformaciones de código en repositorios políglotas.
- Orquestación de servicios HTTP y bases de datos: las llamadas `http.request`, `db.exec` y `db.query` permiten construir agentes que interactúan con APIs y SQLite respetando dependencias de orden, útil para tareas de integración y pruebas de extremo a extremo.
- Optimización de kernels numéricos: con una puntuación media de optimalidad de 1,1845 y un 85,0% (34/40) en tareas retenidas, puede emplearse para acelerar solvers y rutinas de álgebra lineal en C++ y Rust frente a implementaciones de referencia.
- Automatización de navegador y DOM: mediante `dom.commit` y `storage.*`, el modelo puede ejecutar flujos de interacción web verificables, útil para pruebas de interfaz y scraping estructurado.
- Generación de datos de entrenamiento para modelos menores: las trayectorias verificadas (más de 21.000) sirven como profesor para destilar capacidades de ejecución en arquitecturas recurrentes de escala ~2B.
- Investigación en computación diferenciable semántica: el adaptador permite reproducir experimentos de Effect-BPTT y de ejecución diferenciable dentro del modelo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Optimalidad numérica (Engine 1) | 1,1845 de media; 34/40 = 85,0% | Tareas retenidas de optimización de kernels reales en C++/Rust/Go/Python |
| AlienLangBench v1 | Transferencia zero-shot a 50 lenguajes exóticos | Sin datos numéricos en la información disponible |
| Gating de etapas | Etapa 8A campeona verificada 9/9; etapa 7H 8/8 | Verificación interna del proyecto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 3,0 GB, pero la inferencia requiere cargar el modelo base completo de 26,4B parámetros totales.
- VRAM estimada para el modelo base en precisión completa: no disponible; en cuantización de 4 bits cabría en GPUs de consumo de 24 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, un modelo MoE de 26,4B con 3,4B activos se beneficia de GPUs con suficiente memoria para los pesos totales (A100, H100) o de cuantización agresiva en RTX 4090.
- Existe un sampler público sin GPU en Tinker (`tinker://60661210-edbc-5ffc-bb49-4b17db5080c1:train:0/sampler_weights/stage17-final-000006`) que permite muestrear sin hardware propio.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Futamura-26B | 26,4B totales / 3,4B activos (LoRA r32 sobre Inkling-2-Mini) | no disponible | Ejecución semántica verificada de software | Apache 2.0 | Hugging Face y sampler Tinker |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | Modelo base MoE de propósito general | no disponible | Hugging Face |
| Modelos de código convencionales | Variable | Variable | Generación de texto que requiere intérprete externo | Variable | Variable |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador depende del modelo base thinkingmachines/Inkling-2-Mini; no es un modelo autónomo y requiere cargar el base completo.
- Los metadatos declaran únicamente inglés como idioma soportado, aunque el dominio de ejecución cubre decenas de lenguajes de programación.
- No se han publicado resultados en benchmarks estándar de razonamiento, código o matemáticas, lo que dificulta la comparación con modelos convencionales.
- El proyecto se encuentra en fase de investigación activa (etapas 7H, 8A y 8B), con checkpoints cambiantes y sin garantías de estabilidad para producción.
- La ejecución de efectos secundarios reales (`fs.*`, `proc.*`, `net.*`) exige sandboxing estricto para evitar daños en el host.
- Riesgo de alucinación en la emisión de llamadas de efecto no verificadas fuera del entorno de evaluación.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base subyacente.
- El número de descargas (39) y de likes (0) indica una adopción muy temprana y escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/futamura-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sampler público Tinker: `tinker://60661210-edbc-5ffc-bb49-4b17db5080c1:train:0/sampler_weights/stage17-final-000006`
- Checkpoint previo etapa 7H: `tinker://fdbf675e-79f2-5089-9978-d67dbb97f2ae:train:0/sampler_weights/stage17-final-000006`
