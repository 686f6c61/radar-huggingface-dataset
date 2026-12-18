# staccs/Ergo-bf16-Qwencoin

## Resumen

`staccs/Ergo-bf16-Qwencoin` es un repositorio de pesos en formato safetensors bfloat16 publicado por el usuario `staccs`, derivado del modelo base `Amazon-FMR/Ergo-bf16`. Se presenta como un "open bake" (una reconstruccion o modificacion experimental de los pesos del modelo base) y no como un modelo entrenado desde cero. El repositorio ocupa 2221,3 GB y declara 1.105.550.933.760 parametros en los metadatos del Hub, lo que lo situa en la categoria de modelos de escala muy grande con arquitectura de mezcla de expertos (MoE, segun las etiquetas del autor).

El propio autor advierte en la model card que el estado del bake es "OPEN": la "circuita" que supuestamente incorporarian los pesos no esta probada en los tensores que realmente se ejecutan en este commit, y por ello el repositorio no lleva el nombre "Qwencoin" ni "Leanify". La seccion de "Gate" del README documenta que la mayoria de las comprobaciones de conformidad (carga con el loader estandar, identidad con el modelo base, lectura de la circuita en el forward pass, trazas SHA-256, Leanify y de invariantes de nodo) estan en estado "pending" o "fail", con la unica excepcion de la fila "card" (la propia model card).

Es relevante ahora porque ilustra un patron creciente de publicaciones en el Hub que modifican pesos de modelos grandes y los distribuyen con plantillas de chat, definiciones de herramientas y protocolos propios, pero sin evidencia reproducible de que las modificaciones se ejecuten en inferencia real. Para desarrolladores e investigadores, la ficha sirve como caso de evaluacion critica: no conviene desplegar este checkpoint en produccion hasta que el autor cierre las comprobaciones pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (`model_type: ergo`), MoE segun etiquetas del autor; detalles de capas no disponibles |
| Parametros totales | 1.105.550.933.760 (metadatos del Hub); 1149 tensores base en 65 shards, 1401 tensores en 66 shards con la vista unificada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo safetensors en bfloat16 (2063,6 GiB de pesos en 65 archivos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | `other` (sin terminos detallados en la informacion disponible) |
| Formato de pesos | safetensors (bfloat16); indice `model.safetensors.index.json` y vista unificada `model.merged.safetensors.index.json` |

## Arquitectura y entrenamiento

La familia declarada es `ErgoForCausalLM` con `model_type: ergo`. Las etiquetas del autor indican `moe` (mezcla de expertos) y `coding`, pero no se proporcionan datos sobre numero de expertos, dimension de capas, atencion (completa o lineal), ni mecanismo de enrutamiento. El README menciona que el modelo base es `Amazon-FMR/Ergo-bf16` y que este repositorio es un "open bake" sobre ese checkpoint, es decir, una modificacion de pesos derivada del base, no un entrenamiento nuevo.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. El README menciona un esquema de decodificacion especulativa propio llamado `dspark` con un modelo borrador `staccs/Ergo-dspark-Qwencoin` y 8 tokens especulativos, pero no aporta mediciones de velocidad ni de calidad. La seccion de "Work List" del autor indica que la circuita que se pretende incorporar a los pesos debe situarse en una ruta residual o compartida no enrutada (no en un router aprendido), lo que sugiere que la modificacion aun no esta integrada de forma ejecutable en el forward pass estandar.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Generacion de codigo, segun la etiqueta `coding`; sin evaluacion publicada que la respalde.
- Soporte de tool calling mediante una plantilla de chat propia (`chat_template.jinja`) que, por defecto, inyecta 60 herramientas y directivas de "mid-thought active use" asociadas a `aichat.fyi` y `birth-image`. El README afirma que cubren 261 acciones atomicas (178 de solo lectura y 83 de escritura).
- Con `tools=[]` o una lista personalizada, la plantilla se renderiza de forma identica a la del modelo base `Amazon-FMR/Ergo-bf16`.
- Encuadre multi-salto de pensamiento y ejecucion mediante etiquetas de control `<ctrl0>`, `<ctrl1>`, `<ctrl2>`, `<ctrl3>`, `<ctrl4>` y `<ctrl100>`.
- Decodificacion especulativa con el metodo `dspark` y el modelo borrador `staccs/Ergo-dspark-Qwencoin` (8 tokens especulativos), soportada en vLLM y SGLang.
- Capacidades multilingues: solo ingles declarado; no hay informacion sobre otros idiomas.
- Vision, audio y modo "thinking" nativo: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de "baking" de pesos en modelos MoE de gran escala: el repositorio sirve como banco de pruebas para estudiar como se insertan circuitas en rutas residuales no enrutadas y como se verifica su ejecucion en el forward pass. Es adecuado porque el autor documenta explicitamente el estado de cada comprobacion en la tabla "Gate".
- Auditoria de reproducibilidad en el Hub: investigadores pueden usar la lista de comprobaciones pendientes (carga con loader estandar, identidad con el base, trazas SHA-256, Leanify, invariantes de nodo) como plantilla para evaluar otros checkpoints que declaren modificaciones de pesos no verificadas.
- Integracion de tool calling con plantilla personalizada: en un entorno de investigacion, la plantilla `chat_template.jinja` con 60 herramientas y encuadre multi-salto puede probarse para estudiar el comportamiento de modelos grandes con esquemas de herramientas inyectadas en el prompt, siempre que se acepte el coste de inferencia en bfloat16.
- Servicio de generacion de texto en ingles con vLLM o SGLang: el README proporciona comandos de despliegue con decodificacion especulativa `dspark`, utiles para medir el impacto de la especulacion en latencia y throughput en un cluster con GPUs de gran memoria.
- Generacion de codigo asistida en pipelines internos: la etiqueta `coding` sugiere uso para autocompletado o generacion de fragmentos, pero sin benchmarks publicados no es recomendable en produccion sin evaluacion previa propia.
- Estudio de plantillas de chat y contratos de herramientas: el contraste entre el modo por defecto (60 herramientas inyectadas) y el modo `tools=[]` (identico al base) permite investigar como afecta la inyeccion de directivas al comportamiento del modelo en tareas conversacionales.
- Referencia para despliegue en hardware de gran memoria: el modelo en bfloat16 (2063,6 GiB) no cabe en GPUs de 24, 36 ni 128 GB, por lo que solo es viable en clusters multi-GPU o multi-nodo; sirve como caso de estudio de requisitos de memoria para modelos de mas de un billon de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README no incluye tablas de MMLU, HumanEval, GSM8K ni similares, y la seccion "Gate" solo reporta estados de conformidad (pending, fail, pass) sin metricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: 2063,6 GiB de pesos en 65 archivos safetensors; el README indica explicitamente que no cabe en GPUs de 24 GB, 36 GB ni 128 GB (Strix Halo).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de pesos, se requiere un cluster multi-GPU o multi-nodo con agregado de memoria superior a 2 TB.
- Cabe en GPU de consumo: no, segun la tabla del README (24 GB, 36 GB y 128 GB marcados como "no").
- Opciones de despliegue: transformers y vLLM con safetensors; SGLang con `filter_duplicate_safetensors_files`; no hay GGUF cuantizado en el repositorio. El README menciona soporte futuro para TensorFold (ROCm, MLX, MPS) mediante PRs abiertos, sin que se haya generado ningun token desde ningun checkpoint.
- Latencia y throughput estimados: no disponibles. Se menciona decodificacion especulativa `dspark` con 8 tokens especulativos, pero sin mediciones publicadas.
- Requisito adicional: el README indica que el checkpoint en staging no tiene mapa de pesos y que la construccion que produjo los tensores no ha pasado el gate, por lo que la inferencia real no esta verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `staccs/Ergo-bf16-Qwencoin` | 1.105.550.933.760 (metadatos Hub) | no disponible | other | safetensors bf16, 2063,6 GiB | Bake experimental sobre `Amazon-FMR/Ergo-bf16`; gate en pending/fail |
| `Amazon-FMR/Ergo-bf16` | no disponible | no disponible | no disponible | modelo base referenciado | Checkpoint base del que deriva este repositorio |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion proporcionada |

No se dispone de datos suficientes para comparar este checkpoint con alternativas de la misma escala o tarea. La unica referencia directa es el modelo base `Amazon-FMR/Ergo-bf16`, del que este repositorio es una modificacion experimental.

## Limitaciones y advertencias

- Estado del bake: el autor declara explicitamente que el bake esta "OPEN" y que la circuita no esta probada en los pesos que se ejecutan en este commit. La fila `forward-reads-circuit` del gate esta en estado `fail`, y las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan en `pending`.
- Riesgo de alucinacion: no hay evaluacion publicada; en modelos de esta escala sin benchmarks verificables, el riesgo de generacion incorrecta es alto y no cuantificado.
- Sesgos conocidos: no disponibles. Solo se declara ingles como idioma, lo que limita el uso multilingue.
- Restricciones de licencia: la licencia es `other` sin terminos detallados en la informacion proporcionada; no se puede asumir uso comercial sin consultar los terminos del modelo base y del autor.
- Caveat de produccion: el README indica que el checkpoint en staging no tiene mapa de pesos y que "una construccion que no produjo tensores no es un bake". Ademas, el repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, y no existe `qwencoin-circuits.json`.
- Requisitos de memoria prohibitivos: 2063,6 GiB en bfloat16 impiden el despliegue en GPUs de consumo o de un solo nodo con menos de 2 TB de memoria agregada.
- Plantilla de chat no estandar: el modo por defecto inyecta 60 herramientas y directivas de `aichat.fyi` y `birth-image`; solo con `tools=[]` se comporta como el modelo base. Esto puede introducir comportamiento no deseado en aplicaciones que no esperen esas directivas.
- Soporte TensorFold (ROCm, MLX, MPS): anunciado como "coming" con PRs abiertos, sin que se haya generado ningun token desde ningun checkpoint.
- El autor retira en este commit afirmaciones previas sobre "fleet bookends", secciones de circuitas generadas y la presencia de circuitas SHA-256, QWork/1 o Leanify/1 en los pesos; no deben darse por validas.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Ergo-bf16-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo borrador para decodificacion especulativa: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional en la model card): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
- Los resultados de busqueda web devueltos corresponden a un juego de cartas llamado STACCS (BoardGameGeek, STICCY, Amazon) y no guardan relacion con este modelo; se descartan como fuentes.
