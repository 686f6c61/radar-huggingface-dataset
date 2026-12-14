# Sudhendra/infer-climb-glm53-gspo-v3

## Resumen

`infer-climb-glm53-gspo-v3` es un adaptador LoRA publicado por el usuario Sudhendra sobre el modelo base `zai-org/GLM-5.3-Flash`, un transformer de tipo mezcla de expertos (MoE) con 320 000 millones de parametros totales y 18 000 millones de parametros activos por token. El adaptador se entrena especificamente para tareas de triaje y recuperacion en ingenieria de sistemas GPU Hopper (`sm_90a`), incluyendo depuracion de kernels CUDA, ajuste de rendimiento y diagnostico de fallos en entornos de servicio de inferencia.

El objetivo del entrenamiento es mejorar la fiabilidad del modelo base en un dominio muy concreto: identificar la causa raiz de incidencias en despliegues de GPU y proponer correcciones verificables. Para ello se combina un calentamiento supervisado (ReST-EM v3) con aprendizaje por refuerzo GSPO a nivel de secuencia, usando un verificador real ejecutado en GPU (Modal 1x NVIDIA L4) que valida exactitud numerica, uso de memoria y tiempos de ejecucion.

La relevancia de esta publicacion es doble: por un lado, demuestra que un adaptador LoRA de rango 32 puede igualar en precision de triaje a modelos frontera propietarios (Claude Opus 5.5 y Gemini 4 Neon, ambos con 93,3% en el conjunto de 30 casos) a un coste de API muy inferior; por otro, se presenta explicitamente como una ablacion cientifica que documenta un compromiso negativo: el replay de SFT sin filtrar recupera la precision pero comprime los tokens de razonamiento aproximadamente 6 veces y reduce la mejora de velocidad de kernel respecto a versiones anteriores del mismo linaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) sobre `zai-org/GLM-5.3-Flash`; adaptador LoRA (r=32, alpha=32) |
| Parametros totales | 320 000 millones (modelo base); tamano del repo del adaptador: 5,1 GB |
| Parametros activos | 18 000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `zai-org/GLM-5.3-Flash`, un modelo MoE de 320 000 millones de parametros totales con 18 000 millones activos. El adaptador en si es un LoRA de rango 32 y alpha 32, entrenado con la libreria PEFT y orientado a modificar el comportamiento del modelo base en tareas de triaje de sistemas GPU. El repositorio ocupa 5,1 GB, coherente con un adaptador de ese rango sobre un modelo de gran tamano.

El entrenamiento sigue una receta en dos fases. La primera es un calentamiento con `Sudhendra/infer-climb-glm53-restem-v3`, un SFT auditado de tipo ReST-EM sobre mezclas de rollouts con y sin base de conocimiento (KB). La segunda fase aplica GSPO (objetivo de optimizacion de politica a nivel de secuencia, `loss_fn="gspo"`) sobre tareas disjuntas de KernelBench L1 y L2, con un 50% de rollouts mezclados bare+KB y replay periodico de SFT sin filtrar. El verificador se ejecuta en un contenedor aislado de Modal con una NVIDIA L4 (`block_network=True`, `restrict_modal_access=True`) e incluye lint AST y de grafo CUDA, huella de tensores de entrada, exactitud multi-semilla, control de VRAM pico y temporizacion ABBA emparejada con limpieza de cache L2 y umbral de ruido de al menos 0,5%.

La innovacion tecnica destacable no es arquitectonica sino metodologica: el uso de un verificador real en GPU como recompensa del RL, lo que permite optimizar directamente metricas de velocidad y correccion de kernels en lugar de proxies. El propio autor documenta el resultado como una ablacion: el replay sin filtrar eleva la precision de triaje al techo de los modelos frontera, pero comprime los tokens de razonamiento de 150 000 a 15 000-25 000 y reduce la mejora de velocidad de kernel frente a `infer-climb-glm53-rl-v1` (1,81x / 2,71x en L2) y `infer-climb-glm53-gspo6-v2` (1,82x con KB / 2,00x bare en L1).

## Capacidades

- Generacion de texto y razonamiento tecnico en ingles, orientado a diagnostico de sistemas.
- Triaje de incidencias en GPUs Hopper (`sm_90a`): identificacion de causa raiz en fallos de servicio y de kernels.
- Ingenieria y depuracion de kernels CUDA y Triton, con verificacion de exactitud numerica y uso de memoria.
- Razonamiento multi-paso con verificacion en GPU real (el entrenamiento usa un verificador ejecutable, no solo preferencias humanas).
- Generacion de codigo de kernel con objetivos de velocidad medibles (single-op y operaciones fusionadas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente autonomo: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Triaje automatizado de incidencias en clusters de GPU: el adaptador esta entrenado especificamente para diagnosticar fallos en entornos Hopper, por lo que puede clasificar y priorizar incidencias de servicio con una precision del 93,3% en el conjunto de evaluacion del autor.
- Asistencia a ingenieros de rendimiento en depuracion de kernels CUDA: dado un kernel lento o incorrecto, el modelo propone correcciones y las valida contra un verificador, reduciendo el ciclo de iteracion manual.
- Generacion de kernels optimizados en pipelines de CI: el modelo puede integrarse en un paso de validacion que comprueba exactitud numerica multi-semilla y tiempos de ejecucion antes de fusionar cambios.
- Analisis de causa raiz en postmortems de produccion: con capacidad de razonamiento multi-paso, puede recorrer logs, trazas y configuraciones para identificar la causa de una caida en un servicio de inferencia.
- Formacion y evaluacion de equipos de sistemas: como tutor tecnico que explica diagnosticos paso a paso, aunque con la advertencia de que el replay sin filtrar comprime el razonamiento y puede reducir la profundidad de las explicaciones.
- Automatizacion de pruebas de regresion de rendimiento: el modelo puede generar y ejecutar variantes de kernels comparando speedups con un umbral de ruido definido (0,5%), lo que encaja en un banco de pruebas automatizado.
- Optimizacion de coste en evaluacion de modelos: segun el autor, el adaptador logra resultados comparables a modelos frontera con un coste de API de 0,05 USD por ejecucion de 20 tareas, frente a 2,89 USD de Claude Opus 5.5 y 7,37 USD de Gemini 4 Neon.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La columna "Overall" promedia 19 operaciones; "All 20" incluye las 20 tareas; "Single-Op" y "Fused Ops" desglosan por tipo. "Tokens (Think)" indica tokens totales y, entre parentesis, tokens de razonamiento. "Cutoffs" cuenta respuestas truncadas. "Triage Acc" es la precision en 30 casos de triaje Hopper con 3 repeticiones cada uno (linea base mayoritaria 46,7%).

| Modelo | Metodo | Overall (19 ops) | All 20 | Single-Op (10) | Fused Ops (9) | Tokens (Think) | Coste API | Cutoffs | Triage Acc (30x3) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GLM-5.3-Flash | Base | 1,43x | 1,75x | 1,60x | 1,26x | 246k (150k) | 0,10 USD | 0 | 93,3% (1) |
| GLM-5.3-Flash | +Prompt y KB | 1,48x | 1,65x | 1,55x | 1,40x | 461k (304k) | 0,20 USD | 2 | 83,3% (11) |
| GLM-5.3-Flash | +RL (CISPO v1, bare) | 1,81x | 1,76x | 1,26x | 2,71x | 229k (99k) | 0,09 USD | 0 | 90,0% (0) |
| GLM-5.3-Flash | +RL (GSPO-6, bare / +KB) | 1,58x / 1,82x | 1,72x / 1,97x | 2,00x / 1,85x | 1,21x / 1,79x | 224k / 246k | 0,09 USD | 0 / 1 | 90,0% (0) |
| GLM-5.3-Flash | +ReST-EM v3 (bare / +KB) | 1,75x / 1,75x | 1,90x / 1,70x | 1,86x / 1,41x | 1,63x / 2,23x | 188k / 209k | 0,07 USD | 4 / 4 | 90,0% (0) |
| GLM-5.3-Flash | +RL (GSPO v3 + Replay, bare / +KB) (este adaptador) | 1,61x / 1,63x | 1,57x / 1,59x | 1,38x / 1,45x | 1,91x / 1,84x | 157k (25k) / 163k (15k) | 0,05 USD | 1 / 0 | 93,3% (0) |
| Inkling-2-Small | +RL (GSPO v4, 16k, bare) | 2,22x | 2,62x | 1,52x | 3,38x | 180k (47k) | 0,13 USD | 0 | 93,3% (0) |
| Claude Opus 5.5 | Base | 2,38x | 2,59x | 2,02x | 2,84x | 219k (53k) | 2,89 USD | 0 | 93,3% (0) |
| Gemini 4 Neon | Base | 2,26x | 2,47x | 1,93x | 2,70x | 561k (380k) | 7,37 USD | 3 | 93,3% (0) |

Los resultados exactos con cuatro decimales de las 34 ejecuciones verificadas estan archivados en `results/scoreboard_v4_complete.json` del repositorio.

## Requisitos de hardware

- El adaptador LoRA (5,1 GB) requiere cargar el modelo base completo `zai-org/GLM-5.3-Flash` (320 000 millones de parametros totales, 18 000 millones activos) para su uso.
- VRAM estimada para inferencia del modelo base: no disponible en la informacion proporcionada. Por el tamano del modelo, no cabe en GPUs de consumo en precision completa; requeriria cuantizacion agresiva o despliegue multi-GPU.
- GPUs recomendadas: el autor evalua sobre NVIDIA L4 (verificador) y menciona GPUs Hopper `sm_90a` (H100/H200) como entorno objetivo de las tareas. Para servir el modelo base se necesitarian GPUs de centro de datos con memoria suficiente; el dato concreto no esta disponible.
- Cabe en GPU de consumo: no disponible; por el tamano del modelo base es improbable sin cuantizacion extrema.
- Opciones de despliegue: no especificadas en la model card. El adaptador es compatible con el ecosistema PEFT, por lo que podria cargarse sobre el modelo base con bibliotecas estandar de inferencia; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste de API reportado (0,05 USD por ejecucion de 20 tareas, 157 000 tokens) es una metrica de coste, no de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Triage Acc | Overall | Coste API | Licencia |
|---|---|---:|---:|---:|---:|---|
| infer-climb-glm53-gspo-v3 (este) | 320B totales / 18B activos (LoRA r=32) | no disponible | 93,3% | 1,61x / 1,63x | 0,05 USD | Apache 2.0 |
| GLM-5.3-Flash (base) | 320B / 18B | no disponible | 93,3% (1 cutoff) | 1,43x | 0,10 USD | no disponible |
| Inkling-2-Small + GSPO v4 | no disponible | no disponible | 93,3% | 2,22x | 0,13 USD | no disponible |
| Claude Opus 5.5 | no disponible | no disponible | 93,3% | 2,38x | 2,89 USD | propietaria |
| Gemini 4 Neon | no disponible | no disponible | 93,3% | 2,26x | 7,37 USD | propietaria |

La comparativa se limita al conjunto de evaluacion del autor (30 casos de triaje Hopper y tareas KernelBench L1+L2). En ese conjunto, el adaptador iguala la precision de triaje de los modelos frontera con un coste de API entre 46 y 147 veces menor, pero obtiene peores speedups de kernel en el promedio global (1,61x-1,63x frente a 2,26x-2,38x).

## Limitaciones y advertencias

- Ablacion cientifica con compromiso documentado: el replay de SFT sin filtrar comprime los tokens de razonamiento aproximadamente 6 veces (de 150 000 a 15 000-25 000) y reduce la mejora de velocidad de kernel frente a `infer-climb-glm53-rl-v1` y `infer-climb-glm53-gspo6-v2`. El autor indica que la version v4 con filtrado resuelve este compromiso.
- Dominio muy estrecho: el adaptador esta entrenado para triaje de sistemas GPU Hopper y kernels CUDA/Triton. Su rendimiento fuera de ese dominio no esta evaluado.
- Idioma: solo ingles segun la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Conjunto de evaluacion pequeno: 30 casos de triaje con 3 repeticiones. La diferencia entre 93,3% y 90,0% equivale a un solo caso, por lo que la ventaja sobre las versiones anteriores no es estadisticamente solida con esos numeros.
- Riesgo de alucinacion: no evaluado explicitamente en la informacion disponible. En tareas de diagnostico tecnico, una causa raiz incorrecta puede tener consecuencias graves si se aplica sin verificacion humana.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero el modelo base `zai-org/GLM-5.3-Flash` tiene su propia licencia, no indicada en la informacion disponible; es necesario verificar las condiciones del modelo base antes de uso comercial.
- Dependencia de infraestructura: el entrenamiento y la evaluacion dependen de un verificador en GPU (Modal 1x L4) y de un entorno de ejecucion concreta; los resultados pueden no reproducirse en otras configuraciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso independiente ni validacion por terceros.
- El adaptador no incluye el modelo base: es necesario descargar `zai-org/GLM-5.3-Flash` por separado.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Sudhendra/infer-climb-glm53-gspo-v3
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Dataset de SFT: https://huggingface.co/datasets/Sudhendra/infer-climb-sft-v1
- Checkpoint de calentamiento ReST-EM v3: https://huggingface.co/Sudhendra/infer-climb-glm53-restem-v3
- Version v4 con filtrado de replay: https://huggingface.co/Sudhendra/infer-climb-inkling2s-v4-ceiling
- Codigo del harness, verificador y RL (infer-climb, Apache 2.0): no disponible la URL exacta en la informacion proporcionada
- Resultados completos (`results/scoreboard_v4_complete.json`): no disponible la URL exacta en la informacion proporcionada
