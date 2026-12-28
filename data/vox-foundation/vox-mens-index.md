# vox-foundation/vox-mens-index

## Resumen

Vox Mens Index (`vox-foundation/vox-mens-index`) es un punto de entrada del ecosistema Vox Mens, un conjunto de modelos abiertos afinados sobre checkpoints Qwen para asistir en el desarrollo de Vox, un lenguaje que compila un unico fichero full-stack (tablas, consultas, mutaciones, vistas de UI y flujos de trabajo) a Rust y TypeScript. El repositorio pertenece a la organizacion `vox-foundation` y esta etiquetado con los identificadores `vox`, `vox-mens`, `qwen3-5`, `qwen3-8`, `qlora`, `code`, `conversational` e `index`.

El planteamiento tecnico es una arquitectura de "hub and spoke": un modelo base fijado en memoria por tamano y adaptadores LoRA/QLoRA especializados que se cargan solo para la tarea que los requiere. Cada adaptador se evalua frente a su base sin adaptar en comprobaciones de tarea en vivo; si no supera el umbral, el enrutado permanece en el modelo base. La familia cubre rangos de 0,8B a 27B y declara comprobaciones de compilador, tipos y razonamiento antes de publicar un checkpoint.

Es relevante ahora porque propone un patron de despliegue poco habitual: varios adaptadores pequenos sobre un unico base en memoria, con cache de prompt compartida (reduccion del 35,9% en tiempo mediano de respuesta, de 1,8 s a 1,2 s, con 7680 tokens reutilizados) y enrutado condicionado por evaluacion. No obstante, la propia model card advierte de que ningun checkpoint de Vox Mens ha completado la verificacion de release en `vox-foundation`, y el repositorio index tiene 0 descargas, 0 likes y un tamano de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (checkpoints Qwen afinados con QLoRA); arquitectura exacta del base no disponible |
| Parametros totales | No disponible para el indice; la familia Vox Mens cubre 0,8B-27B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se mencionan 7680 tokens de prompt cacheado reutilizados, no el maximo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,0 GB; libreria `vox`, no se declara safetensors ni GGUF) |

## Arquitectura y entrenamiento

Vox Mens se organiza como un hub de modelos base con spokes o adaptadores. Segun la documentacion, un unico modelo base fijado permanece en memoria por cada tamano y los adaptadores especialistas se cargan solo cuando la tarea los necesita. El afinado se realiza con QLoRA sobre checkpoints Qwen (se citan `Qwen/Qwen3.5-9B`, `Qwen/Qwen3.5-4B` y el tag `qwen3-8`). Los adaptadores publicados o en evaluacion son `vox-lang` (escritura y reparacion de ficheros Vox full-stack), `oratio` (dictado de desarrollador a transcripcion o codigo Vox), `vox-arch` (crates Rust del workspace Vox), `harness` (bucle de agente con tool calling, reparacion de esquemas, condensacion de sesiones y bloqueo de inyeccion de prompts), `ui-interop` (puentes entre vistas web Vox e islas TypeScript tipadas) y `predict` (prediccion estructurada de siguiente edicion y acciones de flujo). Los spokes `rust`, `tool-selection` y `argument-generation` estan retirados o fusionados en `harness`. El `embedder` usa `Qwen/Qwen3-Embedding-0.6B` en `POST /v1/embeddings` para rankear herramientas y skills.

El mecanismo de seleccion es una evaluacion head-to-head: cada adaptador se puntua contra su base sin adaptar en comprobaciones de tarea en vivo y, si no supera la barra, el enrutado se queda en el base. El estado publicado indica que `harness`, `ui-interop` y `predict` usan el modelo base porque sus adaptadores no superaron el gate, mientras que `vox-lang`, `oratio` y `vox-arch` tienen adaptadores publicados. Se menciona tambien una cache de prompt compartida que reutiliza el prompt de sistema: el tiempo mediano de respuesta baja de 1,8 s a 1,2 s (1,56x, 35,9% de reduccion) con 12/12 salidas identicas. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y codigo en dominio especifico Vox (`.vox`, Rust del workspace, TypeScript de interop).
- Razonamiento con modo think: la documentacion cita `math500_think_init` y `gsm8k` con inicializacion en modo thinking, lo que implica soporte de etiquetas think.
- Tool calling y function calling en bucle de agente multi-turno (spoke `harness`), con reparacion de deriva de esquema y condensacion de sesiones largas.
- Bloqueo de inyeccion de prompts dentro del bucle de agente (funcion declarada del spoke `harness`).
- Generacion estructurada: prediccion de siguiente edicion y acciones de flujo con validacion de JSON en `POST /serve` (spoke `predict`).
- Recuperacion semantica de herramientas y skills mediante `Qwen/Qwen3-Embedding-0.6B` en `/v1/embeddings`.
- Transcripcion y limpieza de dictado tecnico (spoke `oratio`).
- Capacidad multilingue limitada: solo ingles declarado; no hay soporte de espanol ni de otros idiomas en la ficha del modelo.
- No se declara vision, audio ni multimodalidad del propio modelo generador.

## Casos de uso

- Generacion y reparacion de codigo Vox en local: el adaptador `vox-lang` escribe ficheros full-stack Vox sin adivinar sintaxis Rust o TypeScript, lo que encaja en un flujo de edicion donde el modelo debe emitir codigo que pase el compilador. En el canary de 0,8B (`v12.2`), `heldout_bench` pasa de 0/52 a 16/52 (30,8%) y `humaneval_vox_control` de 2/48 a 16/48 (+29,2 pp).
- Bucle de agente con herramientas: el spoke `harness` ejecuta tool calls, corrige esquemas y condensa sesiones largas en un unico bucle, adecuado para agentes que alternan lectura de codigo, ejecucion de comandos y edicion de ficheros. El base `Qwen3.5-9B` obtiene 61/72 (84,7%) en tareas de herramientas multi-turno.
- Dictado tecnico a codigo: `oratio` convierte dictado de desarrollador en transcripcion limpia o codigo Vox compilable sin tocar comandos explicitos (canary 0,8B: 18/108 a 72/108, +50,0 pp), util en entornos de desarrollo manos libres.
- Mantenimiento de crates Rust del workspace Vox: `vox-arch` escribe y repara crates a traves de fronteras de secretos, criptografia, firewall de evaluacion y pases de compilador (canary 0,8B: 19/108 a 36/108, +15,7 pp).
- Puente entre vistas web Vox e islas TypeScript tipadas: `ui-interop` genera primitivas de layout y tipado de interop, aunque su adaptador sigue retenido en el base hasta que un tamano 2B/4B supere el gate (canary 0,8B: 0/108 a 25/108).
- Prediccion de siguiente edicion y acciones de flujo: `predict` emite JSON estructurado de siguiente edicion y acciones de flujo, con canary 0,8B de 78/108 a 105/108 (+25,0 pp) y validacion de JSON en `/serve`.
- Despliegue en hardware modesto o endpoint alojado: al cubrir de 0,8B a 27B con adaptadores QLoRA y hub compartido, permite servir un base unico en memoria y cargar adaptadores por tarea, con ahorro de tiempo mediano del 35,9% por cache de prompt reutilizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo `vox-mens-index` como tal; se recogen los datos del ecosistema Vox Mens publicados en la model card, con la advertencia de que corresponden a canaries de 0,8B y a los modelos base, no a un checkpoint verificado de este repo.

| Modelo / checkpoint | Tarea | Resultado |
|---|---|---|
| `Qwen/Qwen3.5-9B` (base) | 72 tareas de herramientas multi-turno | 61/72 (84,7%) |
| `microsoft/FrogNano-4B-2609` | 72 tareas de herramientas multi-turno | 55/72 (76,4%) |
| `Qwen/Qwen3.5-4B` | 72 tareas de herramientas multi-turno | 54/72 (75,0%) |
| `XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B` | 72 tareas de herramientas multi-turno | 26/72 (36,1%) |
| `Qwen/Qwen3.5-9B` (base) | 40 tareas Rust | 30/40 (75,0%) |
| `microsoft/FrogNano-4B-2609` | 40 tareas Rust | 22/40 (55,0%) |
| `Qwen/Qwen3.5-4B` | 40 tareas Rust | 20/40 (50,0%) |
| `XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B` | 40 tareas Rust | 17/40 (42,5%) |
| Vox Mens 0,8B `v12.2` canary, `vox-lang` | `heldout_bench` | 0/52 a 16/52 (30,8%) |
| Vox Mens 0,8B `v12.2` canary, `vox-lang` | `humaneval_vox_control` | 2/48 a 16/48 (+29,2 pp) |
| Vox Mens 0,8B, `vox-lang` | VUV v2 | 0/108 a 10/108 (por debajo del suelo 0,25) |
| Vox Mens 0,8B, `vox-lang` | `math500_think_init` | 100,0% a 88,3% |
| Vox Mens 0,8B canary, `oratio` | Tarea propia | 18/108 a 72/108 (+50,0 pp; sealed 24/36) |
| Vox Mens 0,8B canary, `vox-arch` | Tarea propia | 19/108 a 36/108 (+15,7 pp; sealed 13/36) |
| Vox Mens 0,8B canary, `harness` | Tarea propia | 2/108 a 48/108 (+42,6 pp; sealed 17/36) |
| Vox Mens 0,8B canary, `harness` | `taubench` | 8/108 a 35/108 |
| Vox Mens 0,8B canary, `ui-interop` | Tarea propia | 0/108 a 25/108 (+23,1 pp; sealed 9/36) |
| Vox Mens 0,8B canary, `predict` | Tarea propia | 78/108 a 105/108 (+25,0 pp; sealed 36/36) |
| Vox Mens 0,8B canary, `predict` | `gsm8k_think_init` | 94,5% a 96,9% |
| Vox Mens 0,8B canary, `rust` (retirado) | Tarea propia | 10/108 a 10/108 (sealed 3/36) |
| Vox Mens `tool-selection` (fusionado) | 72 tareas de herramientas multi-turno | 28/72 (38,9%) |
| Vox Mens `argument-generation` (fusionado) | 72 tareas de herramientas multi-turno | 44/72 (61,1%) |
| Adaptador tool de `Qwen3.5-9B` | 72 tareas de herramientas multi-turno | 57/72 (79,2%) |
| Adaptador Rust de `Qwen3.5-9B` | 40 tareas Rust | 23/40 (57,5%) |
| Adaptador tool de `Qwen3.5-4B` | 72 tareas de herramientas multi-turno | 55/72 (76,4%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el indice. Como referencia de la familia, los rangos declarados van de 0,8B a 27B; el base activo documentado es `Qwen/Qwen3.5-9B`, y los adaptadores son QLoRA, lo que anade solo decenas o centenas de MB sobre el base segun el spoke.
- GPU recomendadas: no disponible en la informacion proporcionada. No se citan A100, H100 ni RTX 4090.
- Aptitud para GPU de consumo: no confirmada; el rango de 0,8B a 4B de la familia sugiere viabilidad en consumer GPU, pero no hay datos de VRAM publicados.
- Opciones de despliegue: la model card menciona un servidor compatible con endpoints `/v1/embeddings` y `/serve` (HTTP 200 verificado en canaries) y una `Vox Mens Playground Space` en Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con cache de prompt compartida y 7680 tokens reutilizados, el tiempo mediano de respuesta baja de 1,8 s a 1,2 s (1,56x, 35,9% de mejora) con 12/12 salidas identicas. No hay datos de throughput en tokens por segundo.
- Nota: el repositorio del indice ocupa 0,0 GB, por lo que no contiene pesos desplegables por si mismo.

## Comparativa con modelos similares

| Modelo | Licencia | Tool tasks multi-turno (72) | Rust (40) | Contexto | Contexto de comparacion |
|---|---|---|---|---|---|
| `vox-foundation/vox-mens-index` | Apache 2.0 | No disponible (index) | No disponible (index) | No disponible | Repo de indice, sin pesos (0,0 GB) |
| `Qwen/Qwen3.5-9B` | Apache 2.0 | 61/72 (84,7%) | 30/40 (75,0%) | No disponible | Base activo de Vox Mens; su adaptador tool (57/72) quedo retenido |
| `Qwen/Qwen3.5-4B` | Apache 2.0 | 54/72 (75,0%) | 20/40 (50,0%) | No disponible | Base activo de Vox Mens en rango 4B |
| `microsoft/FrogNano-4B-2609` | Apache 2.0 | 55/72 (76,4%) | 22/40 (55,0%) | No disponible | Base activo de Vox Mens; su adaptador tool (52/72) quedo retenido |
| `XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B` | MIT | 26/72 (36,1%) | 17/40 (42,5%) | No disponible | Evaluado y descartado como base |
| Vox Mens 0,8B canary (spokes) | Apache 2.0 | No disponible | No disponible | No disponible | Canaries por tarea propia, no comparables en las mismas 72/40 tareas |

## Limitaciones y advertencias

- Estado de release: la model card advierte explicitamente de que ningun checkpoint de Vox Mens ha completado la verificacion de release en `vox-foundation`; este repo index no es un modelo desplegable.
- Repositorio vacio: tamano de 0,0 GB, 0 descargas y 0 likes; no contiene pesos ni cuantizaciones.
- Rendimiento en 0,8B por debajo de umbral en varios spoke: `vox-lang` VUV v2 queda en 10/108 por debajo del suelo 0,25 y `ui-interop` en 25/108, por lo que el enrutado permanece en el modelo base en esos casos.
- Regresion en razonamiento: el canary `vox-lang` de 0,8B baja `math500_think_init` de 100,0% a 88,3%, lo que indica posible perdida de capacidad matematica tras el afinado.
- Idiomas: solo ingles declarado; no hay soporte documentado de espanol ni de otros idiomas para generacion.
- Alucinacion: no se publican tasas de alucinacion; el uso en codigo Vox depende de comprobaciones de compilador, tipos y razonamiento como red de seguridad, no de garantias del modelo.
- Sesgos: no se documenta evaluacion de sesgos en la informacion proporcionada.
- Licencia Apache 2.0 permitida para uso comercial, pero la ausencia de release verificado y de pesos en este repo impide su uso en produccion tal cual.
- Dependencia de dominio: los adaptadores estan afinados para Vox y su toolchain (Rust, TypeScript de interop); su rendimiento fuera de ese dominio no esta documentado.
- Advertencia de seguridad: el bloqueo de inyeccion de prompts existe como funcion declarada del spoke `harness`, pero no se han publicado resultados de eval de guardas en este repo; no asumir proteccion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-index
- Space de comparacion: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Web del lenguaje Vox: https://voxlang.org
- Que es MENS: https://voxlang.org/reference/mens-models/#what-mens-is
- Capability lanes: https://voxlang.org/reference/mens-models/#hub-and-spoke
- Checks de release: https://voxlang.org/reference/mens-models/#gating
