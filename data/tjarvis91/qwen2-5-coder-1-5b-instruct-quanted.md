# tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted

## Resumen

`tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted` es una cuantizacion extrema del modelo `Qwen/Qwen2.5-Coder-1.5B-Instruct` de Alibaba Qwen, publicada por el usuario tjarvis91 (JE Horizon). El objetivo es comprimir el checkpoint original de 2,875 GiB hasta 0,437 GiB (factor 6,57x) para que pueda ejecutarse en GPUs de consumo con 4, 6, 8 o 16 GB de VRAM y en portatiles, sin errores de memoria. La compresion efectiva es de 2,434 bits por peso, muy por debajo de los 4 bits tipicos de las cuantizaciones GGUF Q4.

La tecnica empleada combina transformadas de Hadamard aleatorizadas (Sylvester y Paley RHT) para dispersar los valores atipicos antes de cuantizar, un trellis por filas con 4.096 estados y busqueda de Viterbi (denominado `rtr2`/`rtr3`), y una asignacion de bits por rol basada en sensibilidad KL. El resultado se empaqueta en el formato propietario LookAtMyQuant (`lamq-1`), con ficheros `lamq.json` y bitstreams uint32, y requiere la libreria `lookatmyquant` para su carga.

El modelo base es un transformer denso de Qwen2.5-Coder orientado a generacion de codigo e instrucciones, con 1.500 millones de parametros. Esta ficha describe la version cuantizada, pero las capacidades funcionales heredan del modelo original. La relevancia actual radica en la posibilidad de ejecutar un modelo de codigo en hardware muy limitado, a costa de una perdida de calidad medible (perplejidad de 63,10 frente a 48,66 en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con atencion causal; pesos cuantizados con Hadamard RHT + trellis E-Means |
| Parametros totales | 118.301.056 (segun safetensors del repo cuantizado); el modelo base declara 1.500 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | 2,434 bits por peso efectivos; mezcla de 2, 3 y 4 bits por rol (`tr2`, `tr3`, `lm4`) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors + formato propietario LookAtMyQuant (`lamq.json` + bitstreams uint32 empaquetados) |
| Tamano del repo | 0,5 GB (checkpoint empaquetado: 0,437 GiB) |
| Matrices cuantizadas | 197 matrices, 1.543.569.408 pesos |
| Perplejidad (held-out BF16) | 48,6556 |
| Perplejidad (cuantizado) | 63,1006 |
| Divergencia KL vs BF16 | 0,59861 nats/token |
| RMSE relativo medio | 0,20403 |
| RMSE relativo maximo | 0,26331 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2.5, con atencion causal estandar y sin componentes MoE. La model card no detalla el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, fases de RLHF o DPO), por lo que esos datos no estan disponibles en esta ficha. Lo que si se documenta es el proceso de cuantizacion post-entrenamiento aplicado por el autor.

La cuantizacion consta de tres etapas. Primero, se aplican transformadas de Hadamard ortogonales con vectores de signo Rademacher deterministas (`s_in`) para convertir los valores atipicos de activaciones y pesos en gaussianas unitarias casi i.i.d. antes de cuantizar. Segundo, cada fila se codifica mediante busqueda de Viterbi sobre un trellis de registro de desplazamiento de 2^12 estados, ajustado con una media exponencial con decaimiento coseno (`e-means`), seguido de un reajuste de escala por minimos cuadrados. Tercero, se asigna un numero de bits distinto segun la sensibilidad de cada capa: las proyecciones `v_proj`, las puertas router/shared, la primera y ultima capa del decoder y las tablas de tokens retienen 3-4 bits, mientras que las proyecciones MLP interiores se comprimen a 2 bits.

La innovacion principal es el formato LookAtMyQuant (`lamq-1`), que empaqueta los pesos en bitstreams uint32 y se carga mediante la libreria homonima. El autor declara compatibilidad con CUDA y Apple Silicon MLX, y flujos de trabajo multi-GPU en Windows 11. La verificacion incluye comprobacion de integridad de shards y checksums (`lamq.json` + `quant_test_report.json`) y una prueba de generacion greedy que produce texto coherente.

## Capacidades

- Generacion de texto y codigo en ingles, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones conversacionales (pipeline `text-generation`, etiqueta `conversational`).
- Generacion de codigo en multiples lenguajes de programacion (capacidad del modelo base, no verificada de forma independiente en la version cuantizada).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta version cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card; el modelo base soporta mas idiomas, pero la cuantizacion declara solo `en`.
- Modo thinking: no disponible.
- Vision o audio: no soportado.
- Ejecucion en GPUs de consumo de 4-16 GB y en Apple Silicon via MLX.

## Casos de uso

- Prototipado de asistentes de codigo en portatiles: el checkpoint de 0,437 GiB permite cargar el modelo en un portatil con GPU integrada o una RTX de 4 GB, lo que facilita iterar sobre prompts y flujos de autocompletado sin depender de la nube.
- Generacion de tests unitarios en local: con 1.500 millones de parametros y contexto suficiente para ficheros de codigo medios, el modelo puede producir casos de prueba a partir de funciones existentes en entornos con recursos limitados.
- Educacion y formacion en IA local: sirve como ejemplo practico de cuantizacion extrema (2,434 bpw) y de las concesiones entre tamano y calidad, util para cursos sobre despliegue de modelos.
- Procesamiento por lotes de bajo coste: al ocupar menos de 0,5 GB, permite ejecutar multiples instancias en una sola GPU o en CPUs con suficiente RAM, util para tareas de generacion masiva de documentacion tecnica o comentarios de codigo.
- Experimentacion con el formato LookAtMyQuant: desarrolladores interesados en el ecosistema `lamq-1` pueden usar este checkpoint como referencia para validar sus propias herramientas de carga e inferencia.
- Despliegue en entornos air-gapped o sin conectividad: al ser un fichero unico y pequeno, se puede distribuir en USB o imagenes de contenedor para entornos con restricciones de red.
- Pruebas de regresion de pipelines de cuantizacion: la model card incluye metricas (perplejidad, KL, RMSE) que permiten comparar contra otras tecnicas de compresion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para la version cuantizada. Solo se publican metricas internas de fidelidad de la cuantizacion:

| Metrica | BF16 (referencia) | Cuantizado (2,434 bpw) |
|---|---|---|
| Perplejidad held-out | 48,6556 | 63,1006 |
| Divergencia KL vs BF16 | — | 0,59861 nats/token |
| RMSE relativo medio | — | 0,20403 |
| RMSE relativo maximo | — | 0,26331 |
| Tamano | 2,875 GiB | 0,437 GiB |
| Factor de compresion | — | 6,57x |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB para los pesos en 2,434 bpw; el overhead de activaciones y KV cache depende de la longitud de contexto y del runtime.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, GTX 1650, etc.); tambien cabe en GPUs de 6, 8 y 16 GB sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna y en muchas integradas con al menos 4 GB asignables.
- Apple Silicon: compatible via MLX segun la model card.
- Opciones de despliegue: la libreria `lookatmyquant` (pip install desde GitHub) es el unico runtime documentado; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI. El formato propietario `lamq-1` impide el uso directo con herramientas estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Multi-GPU: el autor menciona compatibilidad con Pool Forge para repartir capas entre GPUs NVIDIA RTX dispares en Windows 11 sin NVLink.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted | 1.500 M (base) | No disponible | lamq-1 (2,434 bpw) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.500 M | 32.768 tokens | safetensors BF16 | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-1.5B-Instruct en GGUF Q4_K_M | 1.500 M | 32.768 tokens | GGUF | Apache 2.0 | llama.cpp, Ollama, LM Studio |
| Qwen2.5-Coder-1.5B-Instruct en AWQ/GPTQ 4-bit | 1.500 M | 32.768 tokens | safetensors cuantizado | Apache 2.0 | vLLM, TGI, AutoAWQ |

La comparativa directa con otras cuantizaciones es dificil porque el formato `lamq-1` es propietario y no hay benchmarks de tareas publicados. Frente a GGUF Q4_K_M (aproximadamente 1 GB), esta version ocupa menos de la mitad, pero exige un runtime no estandar y no hay evidencia publica de su calidad en tareas de codigo mas alla de la perplejidad. La licencia del checkpoint cuantizado no se especifica, lo que anade incertidumbre frente al Apache 2.0 del modelo base.

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad sube de 48,66 a 63,10 (aproximadamente un 30% peor) y la divergencia KL de 0,599 nats/token indica una desviacion notable respecto al modelo original.
- Formato propietario: requiere la libreria `lookatmyquant` instalada desde GitHub; no es compatible con llama.cpp, Ollama, vLLM ni TGI, lo que limita su integracion en produccion.
- Licencia no disponible: no se especifica la licencia del checkpoint cuantizado, lo que impide confirmar si el uso comercial esta permitido. El modelo base es Apache 2.0, pero la cuantizacion no hereda automaticamente esa licencia.
- Solo ingles declarado: aunque el modelo base es multilingue, la model card solo declara `en`; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: inherente a modelos de 1.500 millones de parametros, agravado por la cuantizacion agresiva a 2,434 bpw.
- Sin benchmarks de tareas: no hay datos de HumanEval, MMLU ni GSM8K para esta version, por lo que no se puede evaluar su utilidad real en generacion de codigo.
- Comunidad practicamente inexistente: 0 descargas y 0 likes en el momento de la consulta; sin issues ni discusion publica que valide el checkpoint.
- Fecha de creacion futura (2026-12-11) en los metadatos de Hugging Face, lo que sugiere posibles inconsistencias en el registro.
- El tag `windows-11` y las herramientas del autor (PyRe GPU, Pool Forge) estan orientados a Windows, aunque se menciona compatibilidad con MLX en macOS.
- No se documenta soporte de tool calling ni de agentes en esta version cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio de la libreria LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del autor (JE Horizon): https://jehorizon.com/
- PyRe GPU (Microsoft Store): https://apps.microsoft.com/detail/9MZPG0LSZS31
- PyRe GPU (web): https://jehorizon.com/pyre/
- Pool Forge: https://jehorizon.com/poolforge/
- YouTube del autor: https://www.youtube.com/@J.E.HERIZONLLC
- Discord del autor: https://discord.gg/PtuHZDv5ju
