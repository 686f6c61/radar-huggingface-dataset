# peasantsmith/Inkling-2-Small-GGUF

## Resumen

Inkling-2-Small es un modelo multimodal de tipo image-text-to-text desarrollado por Thinking Machines, distribuido bajo licencia Apache-2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 593.722.948.608 parametros totales, según los datos de safetensors del modelo base. El repositorio que nos ocupa, `peasantsmith/Inkling-2-Small-GGUF`, es una cuantizacion comunitaria en formato GGUF pensada para su ejecucion con llama.cpp, no una publicacion oficial del autor original.

La relevancia de esta ficha radica en que ofrece dos variantes cuantizadas de gran tamano (150,0 GB y 129,7 GB) calibradas especificamente para preservar la calidad del modelo original, junto con el proyector de vision en F16 y el bloque de prediccion multi-token (MTP) en BF16. Esto permite desplegar un modelo MoE de casi 600.000 millones de parametros en hardware que, de otro modo, no podria albergarlo en precision completa, manteniendo una divergencia de distribucion (KLD) medida y documentada.

El modelo incorpora capacidades de razonamiento con esfuerzo configurable (`reasoning_effort` de `none` a `max`), procesamiento de imagen y texto, y soporte de tool calling a traves de plantilla de chat embebida. Su publicacion en formato GGUF con soporte para llama.cpp lo situa como una opcion practica para inferencia local o en servidores con memoria agregada GPU+CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 593.722.948.608 (593,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecucion; no se confirma el maximo oficial) |
| Tipos de cuantizacion | IQ2_XXS-mix (150,0 GB) e IQ1_S-mix (129,7 GB); proyector de vision F16; bloque MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multi-shard: 4 shards para IQ2_XXS-mix, 3 shards para IQ1_S-mix), mmproj F16, MTP BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, tal como indican las etiquetas del repositorio (`moe`) y la descripcion del proceso de cuantizacion, que distingue explicitamente entre "routed experts" y "every other tensor". La cuantizacion aplica tipos IQ1 e IQ2 calibrados y medidos unicamente a los expertos enrutados, mientras que el resto de tensores se mantiene en mayor precision. El modelo incluye un bloque de prediccion multi-token (MTP), denominado "DSpark speculator" por el autor de la cuantizacion, que actua como borrador para decodificacion especulativa; sus pesos se distribuyen sin modificar en BF16 (3,4 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el numero de expertos, el numero de expertos activos por token ni la dimension del modelo. La cuantizacion se valido sobre 159 conversaciones de chat, codigo, uso de herramientas, razonamiento y texto largo (incluyendo modo thinking), con 160.588 tokens puntuados, comparando la distribucion de salida del cuantizado contra la del modelo original en cada posicion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (valores de `none` a `max`, por defecto `high`), lo que permite ajustar el coste computacional del modo thinking.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision `mmproj-Inkling-2-Small-F16.gguf`.
- Generacion de codigo y uso de herramientas (tool use), segun la composicion del conjunto de validacion empleado en la cuantizacion.
- Razonamiento multi-paso y texto de formato largo.
- Decodificacion especulativa mediante el bloque MTP (DSpark), aunque el PR 32187 de llama.cpp no carga dicho bloque; el soporte real requiere los PR 32218 y 32217.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con una ventana de 32.768 tokens y modo thinking configurable, el modelo puede mantener conversaciones multi-turno con historial extenso y ajustar la profundidad de razonamiento segun la consulta.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados combinados con texto, usando el proyector de vision F16.
- Generacion de codigo en pipelines de desarrollo: el modelo fue validado en tareas de codigo y tool use, por lo que puede integrarse en flujos de autocompletado o revision asistida, siempre que el backend soporte la plantilla de chat embebida.
- Agentes con uso de herramientas: la plantilla de chat Jinja y el soporte de tool calling permiten construir agentes que invoquen funciones externas en varios pasos, ajustando el esfuerzo de razonamiento por llamada.
- Razonamiento complejo por lotes: para tareas de analisis que requieran cadena de pensamiento, el modo `reasoning_effort: max` ofrece la maxima profundidad, a costa de mayor latencia y tokens generados.
- Despliegue en servidores con memoria agregada: mediante `--n-cpu-moe` o `--cpu-moe`, se pueden mantener los expertos en RAM del sistema y el resto en GPU, lo que hace viable servir el modelo en configuraciones con VRAM limitada pero RAM abundante.
- Procesamiento de texto largo (resumen, extraccion, clasificacion): la validacion incluyo texto de formato largo, lo que respalda su uso en tareas de sintesis sobre documentos extensos dentro de la ventana de contexto.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de calidad de la cuantizacion frente al modelo original:

| Cuantizacion | Tamano (GB) | KLD media | KLD mediana | Mismo token top | PPL vs original |
|---|---|---|---|---|---|
| IQ2_XXS-mix | 150,0 | 0,053 | 0,0054 | 93,1% | +5,0% |
| IQ1_S-mix | 129,7 | 0,062 | 0,0061 | 92,6% | +6,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Los ficheros pesan 150,0 GB (IQ2_XXS-mix) y 129,7 GB (IQ1_S-mix); a ello se suman 0,66 GB del proyector de vision y 3,4 GB del bloque MTP.
- GPU recomendadas: no disponible. Por el volumen de pesos, se requiere agregacion de memoria entre GPU y RAM del sistema; no cabe en una unica GPU de consumo.
- Cabe en GPU de consumo: no. Los 129,7-150,0 GB exceden la VRAM de cualquier GPU consumer actual (RTX 4090: 24 GB).
- Opciones de despliegue: llama.cpp mediante `llama-server`, compilado con soporte de Inkling 2 (PR 32187 de ggml-org/llama.cpp, no fusionado en upstream segun la model card). El autor indica que el soporte DSpark requiere los PR 32218 y 32217, con un layout GGUF distinto que aun no esta publicado.
- Estrategias de memoria: `--n-cpu-moe N` para mantener los expertos de las primeras N capas en RAM del sistema, o `--cpu-moe` para todos los expertos.
- Parametros de muestreo recomendados en el ejemplo: `--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.0`, `-ngl 99`, `-c 32768`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, el propio modelo base (`thinkingmachines/Inkling-2-Small`) seria el termino de comparacion natural en precision completa, pero no se han facilitado sus metricas de rendimiento ni su huella de memoria.

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Small (IQ2_XXS-mix) | 593,7 mil millones | 32.768 (segun ejemplo) | Apache-2.0 | GGUF |
| Inkling-2-Small (IQ1_S-mix) | 593,7 mil millones | 32.768 (segun ejemplo) | Apache-2.0 | GGUF |
| Inkling-2-Small (original) | 593,7 mil millones | no disponible | Apache-2.0 | safetensors (presumible) |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: +5,0% de perplejidad en IQ2_XXS-mix y +6,2% en IQ1_S-mix respecto al original, con un 93,1% y 92,6% de coincidencia en el token top respectivamente.
- Requiere una build no fusionada de llama.cpp (PR 32187). El soporte DSpark (decodificacion especulativa) no esta operativo en esa build y requiere PR adicionales con otro layout GGUF.
- El bloque MTP se distribuye pero no se carga con el PR 32187, por lo que la aceleracion por decodificacion especulativa no esta disponible en la configuracion documentada.
- El modelo base tiene 593,7 mil millones de parametros; el despliegue exige agregacion GPU+CPU y planificacion cuidadosa de memoria.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto mas alla del valor de ejemplo (32.768 tokens).
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar la procedencia y las condiciones del modelo base en su repositorio original.
- El repositorio es una cuantizacion comunitaria (`peasantsmith`), no una publicacion oficial de Thinking Machines; la responsabilidad sobre la fidelidad de los pesos recae en el autor de la cuantizacion.
- No se han publicado evaluaciones estandar de capacidad (razonamiento, codigo, vision) para estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/peasantsmith/Inkling-2-Small-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- PR 32187 de llama.cpp (soporte Inkling 2, texto y vision): https://github.com/ggml-org/llama.cpp/pull/32187
- PR 32218 de llama.cpp (soporte DSpark para Inkling 2): https://github.com/ggml-org/llama.cpp/pull/32218
- PR 32217 de llama.cpp (base del soporte DSpark): https://github.com/ggml-org/llama.cpp/pull/32217
