# vitamin-browser/futamura-26b

## Resumen

Futamura-26B es un adaptador LoRA de rango 32 publicado por el usuario vitamin-browser bajo el paraguas del proyecto `lm.exe`, orientado a lo que su autor denomina "computación semántica diferenciable". Se construye sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo imagen-texto, y anade capacidades para ejecutar, especializar y optimizar programas reales emitiendo llamadas de efectos secundarios ordenadas causalmente (sistema de ficheros, HTTP, bases de datos, variables de entorno, red, DOM, corrutinas) sin invocar un interprete externo en tiempo de inferencia.

El modelo declara 26,4 mil millones de parametros totales, 3,4 mil millones activos y 5,4 mil millones efectivos, lo que sugiere una arquitectura de mezcla de expertos (MoE) heredada del modelo base. El adaptador se distribuye en formato PEFT/safetensors con licencia Apache 2.0 y un tamano de repositorio de 1,5 GB, coherente con un adaptador LoRA y no con pesos completos.

La relevancia del proyecto radica en su enfoque de entrenamiento: todas las tareas se extraen de repositorios open source permisivos (MIT, Apache-2.0, BSD, ISC, Zlib) y se verifican semanticamente al 100% mediante captura de efectos a nivel de sistema operativo (`strace`, proxy HTTP en loopback, captura in-process de V8, Python, SQLite y WASM). El autor afirma que el modelo supera a su base en retencion general y en lenguajes no vistos, aunque no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre modelo base multimodal Inkling-2-Mini; el modelo base se describe como MoE segun el recuento de parametros activos |
| Parametros totales | 26,4 mil millones (modelo combinado) |
| Parametros activos | 3,4 mil millones (5,4 mil millones efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un modelo multimodal de entrada imagen-texto. El recuento declarado de 26,4B totales frente a 3,4B activos indica una arquitectura de mezcla de expertos con enrutamiento disperso; el autor menciona ademas 5,4B "efectivos". El adaptador es un LoRA unificado de rango 32, entrenado con la libreria PEFT y con la infraestructura Tinker, que el autor referencia mediante un checkpoint publico "zero-GPU" listo para muestrear. El proyecto describe una fase de entrenamiento supervisado (etiquetada como Stage 7H, con verificacion 8/8 en tareas con compuerta) y una fase posterior de RL junto con OPSD (on-policy self-distillation) en curso en el momento de la publicacion.

El entrenamiento se apoya en lo que el autor llama `lm.exe`: un pipeline que extrae tareas de repositorios open source reales y las evalua con verificacion semantica estricta, incluyendo valores de retorno planos, cuerpos JSON semanticos, cabeceras HTTP normalizadas, coincidencia de orden parcial sobre DAG causal para efectos concurrentes y estado final del mundo real. El autor declara mas de 21.000 trayectorias sin fuga de datos y mas de 75.000 llamadas de herramienta canonicas repartidas en ocho familias de capacidades. La innovacion tecnica central es el uso de "proyecciones de Futamura" (especializacion de programas) y de Effect-BPTT, una propuesta de retropropagacion de resultados de ejecucion verificados a traves de pasos latentes en un modelo recurrente por fragmentos, que en esta ficha corresponde a trabajo futuro y no a capacidades ya presentes en el adaptador.

## Capacidades

- Ejecucion directa de codigo en mas de 30 lenguajes (JavaScript, TypeScript, Python, C, C++, Rust, Go, Java, Zig, WASM, Ruby, PHP, Haskell, OCaml, Erlang, Prolog, Forth, Racket, Bash, Perl, Lua, Tcl, AWK, jq, SQL/SQLite, Janet, Nim, Elixir) emitiendo llamadas de efectos en lugar de invocar un interprete.
- Transferencia zero-shot declarada a 50 lenguajes exoticos no vistos, medida con el banco propio AlienLangBench v1.
- Emision de efectos secundarios del sistema operativo ordenados causalmente: `fs.*`, `http.request`, `db.exec`, `db.query`, `env.*`, `kv.*`, `proc.*`, `net.*`, `event.recv`, `dom.commit`, `storage.*`, `worker.*`, respetando dependencias RAW/WAR/WAW y concurrencia conmutativa.
- Optimizacion numerica y HPC sobre kernels reales en C++, Rust, Go y Python (solvers SIMD y multihilo, EDP, SLAM, algebra lineal, procesado de senal), con una puntuacion media de optimalidad declarada de 1,1651 en tareas reservadas.
- Transformaciones multi-fichero de repositorios y gestion de desbordamiento de contexto en repos grandes (mega-OOC handover).
- Corrutinas persistentes y reanudables (`coro.spawn`, `coro.resume`, `coro.fork`) para razonamiento agentico multi-paso.
- Entrada multimodal imagen-texto heredada del modelo base.
- Soporte de tool calling mediante el esquema de efectos descrito; no se detalla un formato function calling estandar.
- Capacidad de "thinking mode": no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion y verificacion de codigo sin interprete externo: el modelo emite directamente la secuencia de llamadas `fs.*`, `proc.*` y `db.*` que reproduce el comportamiento de un programa, lo que permite validar semanticamente el resultado sin levantar un runtime completo.
- Migracion y traduccion entre lenguajes: dado que cubre mas de 30 lenguajes con verificacion semantica, puede reescribir modulos entre, por ejemplo, Python y Rust manteniendo el contrato de efectos y comprobando el estado final del mundo.
- Optimizacion de kernels numericos: en escenarios de HPC puede proponer y evaluar variantes SIMD o multihilo de solvers y comparar su optimalidad frente a la referencia open source, segun la puntuacion declarada por el autor.
- Orquestacion agentica con corrutinas: el soporte de `coro.spawn` y `coro.resume` permite mantener subagentes persistentes que reanudan trabajo tras pausas, util para pipelines de larga duracion con estado intermedio.
- Automatizacion de operaciones sobre repositorios grandes: la capacidad de transformacion multi-fichero y el manejo de desbordamiento de contexto facilitan tareas de refactorizacion o actualizacion de dependencias en arboles de codigo extensos.
- Pruebas de integracion con efectos de red y base de datos: la emision de `http.request` y `db.exec` ordenados causalmente sirve para generar y validar tests de integracion contra un SQLite o un servidor loopback en sandbox.
- Simulacion de interacciones con navegador: mediante `dom.commit` y `storage.*` puede modelar el estado reactivo de una pagina para pruebas de extremo a extremo sin navegador real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona de forma cualitativa que el modelo supera a su base en retencion general y en lenguajes fuera de distribucion, y cita una puntuacion media de optimalidad de 1,1651 en tareas numericas reservadas, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- El repositorio pesa 1,5 GB, lo que corresponde al adaptador LoRA y no a los pesos completos; la inferencia requiere cargar el modelo base Inkling-2-Mini (26,4B totales, 3,4B activos) ademas del adaptador.
- VRAM estimada para el modelo base en precision completa: no disponible en la informacion proporcionada; por el recuento de parametros, en FP16 serian necesarios del orden de 50 GB o mas, aunque esta cifra es una estimacion general y no un dato del autor.
- GPU recomendadas: no disponible. Por el perfil MoE, cabria esperar A100/H100 de 80 GB para el modelo completo, pero el autor no lo especifica.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en si es ligero, pero el modelo base condiciona el requisito.
- Opciones de despliegue: PEFT sobre el modelo base; el autor ofrece un checkpoint Tinker "zero-GPU" listo para muestrear. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Futamura-26B | 26,4B totales / 3,4B activos | no disponible | LoRA sobre Inkling-2-Mini para ejecucion semantica de codigo | Apache 2.0 | Hugging Face y checkpoint Tinker |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Modelo multimodal imagen-texto | no disponible en esta ficha | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables en la misma categoria (ejecucion semantica de codigo con verificacion de efectos); el autor no cita alternativas ni resultados frente a ellas.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica, lo que impide planificar cargas con repositorios o conversaciones largas.
- El proyecto es experimental y de autor unico (vitamin-browser); el repositorio registra cero descargas y cero likes en el momento de la consulta, sin validacion independiente de las capacidades declaradas.
- Las afirmaciones sobre superacion del modelo base, transferencia zero-shot a 50 lenguajes y optimalidad numerica proceden exclusivamente de la model card y no estan respaldadas por benchmarks publicos verificables.
- La fase de RL y OPSD figuraba en curso (paso 20 de 24) en el momento de la publicacion, por lo que el checkpoint puede no ser el definitivo.
- Riesgo de alucinacion en la emision de llamadas de efectos: un modelo que genera `fs.*`, `http.request` o `db.exec` puede producir secuencias plausibles pero incorrectas; en produccion es imprescindible un sandbox y verificacion posterior.
- Aunque la licencia es Apache 2.0, la del modelo base debe comprobarse por separado, ya que puede imponer restricciones adicionales al uso comercial del conjunto.
- El uso de efectos de red y sistema de ficheros exige aislamiento estricto (contenedores, proxies loopback) para evitar danos reales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/futamura-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checkpoint Tinker: `tinker://fdbf675e-79f2-5089-9978-d67dbb97f2ae:train:0/sampler_weights/stage17-final-000006`
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
