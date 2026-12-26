# ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-v2-GGUF

## Resumen

Qwen4-35B-A3B-Q2PLE-MTP-v2-GGUF es una cuantizacion GGUF en dos shards (21,49 GB en total) del modelo MoE Qwen4-35B-A3B de Qwen, publicada por ThakiCloud. El modelo combina el cuerpo cuantizado por ISTA-DASLab (GSQ-RCO IQ3_XXS e IQ2_S) con una capa MTP (multi-token prediction) para decodificacion especulativa en llama.cpp sin modificar. Es la version 2 de la cuantizacion de ThakiCloud, que sustituye el embedding de tokens en BF16 por Q4_K y reinvierte los 0,73 GB liberados en 14 tensores de expertos en IQ4_XS.

El objetivo del artefacto es ofrecer una cuantizacion agresiva de 2 bits por parametro activo que quepa en memoria de consumo o servidores modestos, manteniendo la calidad del modelo original en tareas de generacion de texto en coreano e ingles. La comparacion publicada por el autor con la version 1 y con el BF16 original reporta una mejora de +2,0 pp en un conjunto de 1.702 preguntas de opcion multiple.

Es relevante ahora porque demuestra que la cuantizacion con imatrix y capa MTP especulativa puede reducir errores de idioma mezclado en coreano con un tamano de solo 21,49 GB, aunque el autor advierte explicitamente de que el modelo no se ha evaluado en un test reservado y de que la lectura de logs con condiciones sigue 7,5 puntos por debajo del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), capa MTP integrada |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo indica 3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | GGUF: embedding en Q4_K, expertos en IQ4_XS, cuerpo en IQ3_XXS e IQ2_S, tabla PLE en n-gramas sobre disco |
| Idiomas soportados | Coreano y ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (`model-00001-of-00002.gguf`, `model-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

Se trata de una arquitectura MoE (mixture of experts) derivada de Qwen4-35B-A3B, cuantizada a un tamano de 21,49 GB mediante metodos GSQ-RCO aplicados por ISTA-DASLab, mas una capa MTP (multi-token prediction) que permite decodificacion especulativa tipo draft-mtp en llama.cpp. La version 2 modifica la asignacion de bits: el embedding de tokens pasa de BF16 a Q4_K y ese presupuesto se redistribuye a 14 tensores de expertos en IQ4_XS.

El proceso de cuantizacion incluyo una seleccion entre aproximadamente 20 builds, evaluados sobre 256 de las 1.702 preguntas de desarrollo; la ganancia frente a la version 1 en las 1.446 preguntas no usadas para elegir fue de +1,7 pp con intervalo del 95% [+0,7, +2,6]. El autor no documenta en la model card detalles del entrenamiento original (tokens de preentrenamiento, datos de composicion, RLHF/DPO); esos datos corresponderian al modelo base Qwen/Qwen4-35B-A3B. La tabla PLE (n-gram) permanece en disco y se lee por filas.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento de opcion multiple y tareas de respuesta libre, con datos de evaluacion publicados por el autor.
- Decodificacion especulativa mediante capa MTP (aceptacion del 73% de los tokens propuestos en CPU de 24 hilos con `--spec-draft-n-max 1`).
- Ejecucion en llama.cpp sin modificaciones, con soporte de endpoints compatibles segun las etiquetas del Hub.
- Modo de razonamiento (thinking) disponible mediante "etiquetas think", segun la model card (las pruebas publicadas se hicieron con thinking off).
- Ajuste de tareas a una planificacion (50,3% en el conjunto de 80 preguntas, frente a 36,2% de la version 1).
- Lectura de registros con varias condiciones (71,9% en conjunto de 80 preguntas).
- Sin codificador de vision.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto configurable (el ejemplo de uso fija `-c 8192`), con la precaucion de emplear temperatura baja, ya que en la version 1 el texto extranjero disperso subia del 34,5% con decodificacion greedy al 56,1% con temperatura 1,0.
- Generacion de texto en ingles y coreano en local: el tamano de 21,49 GB cabe en GPU de consumo con cuantizacion de este tipo y utiliza llama.cpp, permitiendo despliegues en estaciones de trabajo sin infraestructura de centro de datos.
- Ajuste de tareas a una planificacion (scheduling): el conjunto de evaluacion del autor con 80 preguntas muestra que el modelo acierta el 50,3%, util en herramientas de asistencia a planificadores de bajo coste.
- Procesado de registros con condiciones: lectura de logs con multiples criterios (71,9% de acierto), viable para triaje automatizado de registros de aplicacion.
- Inferencia acelerada con MTP en entornos sin GPU: en CPU de 24 hilos el modelo necesita 0,76 veces el tiempo por token con MTP activo, lo que resulta practico para prototipos y entornos de pruebas.
- Evaluacion comparativa y reproduccion de cuantizaciones: sirve como referencia de cuantizacion GGUF de 2 bits con calidad documentada frente a builds como KarLexAI, AtomicChat y qmint.
- Generacion de codigo y uso como soporte de agentes: la model card no documenta evaluaciones de tool calling ni modo agente especificas, aunque el modelo base y las etiquetas del Hub sugieren compatibilidad con tool calling; el dato no esta confirmado en la informacion disponible.

## Benchmarks y rendimiento

Resultados publicados por el autor, llama.cpp `ade310008647` en CPU, decodificacion greedy y thinking off:

| Tarea | BF16 original | Version 1 | Este modelo |
|---|---:|---:|---:|
| Opcion multiple (1.702 preguntas, MTP off) | 64,5% | 64,9% | 66,9% |
| Ajuste de tarea a una planificacion (80) | 47,2% | 36,2% | 50,3% |
| Valor valido en un log con varias condiciones (80) | 79,4% | 60,6% | 71,9% |
| Morfema coreano compartido (50) | 70,5% | 62,5% | 71,5% |
| Tareas de respuesta libre puntuadas (442), MTP off | 92,5% | 92,1% | 91,6% |
| Tareas de respuesta libre puntuadas (442), MTP on | no disponible | 91,4% | 93,7% |
| Respuestas en coreano con escritura extranjera dispersa (310), MTP off | 27,1% | 34,5% | 26,5% |
| Respuestas en coreano con escritura extranjera dispersa (310), MTP on | no disponible | 38,7% | 28,7% |
| Respuestas en bucle de repeticion (542), MTP off/on | 1 / no disponible | 3 / 1 | 2 / 0 |

Comparacion con otros builds publicos, mismo conjunto de 1.702 preguntas, MTP off:

| Build | Tamano | Opcion multiple (1.702) | Respuestas puntuadas (442) | Coreano con escritura dispersa (310) | Logs condicionales (80) |
|---|---:|---:|---:|---:|---:|
| Este modelo | 21,49 GB | 66,9% | 91,6% | 26,5% | 71,9% |
| qmint QM-IQ3_S-2bitPLE | 21,42 GB | 64,2% | 92,5% | 23,9% | 70,9% |
| AtomicChat AD-IQ1-Quality-v5 | 20,36 GB | 62,5% | 91,9% | 28,4% | 63,8% |
| KarLexAI KLX-IQ1_S | 19,29 GB | 65,3% | 94,8% | 17,1% | 63,4% |

Velocidad: para la version 1 (misma estructura y tamano), una H200 NVL alcanzo 167 tok/s con MTP off y 218 tok/s con MTP on y draft length 1. En CPU de 24 hilos, la version 2 necesita 0,76 veces el tiempo por token con MTP on [0,70, 0,82]; draft length 3 no acelera (0,82 [0,73, 0,91]).

## Requisitos de hardware

- VRAM estimada: la model card no da cifras de VRAM. El repo ocupa 21,5 GB, por lo que una GPU con 24 GB es el umbral practico con la tabla PLE en disco o en memoria del sistema.
- GPU recomendadas: H200 NVL segun la unica medida de velocidad publicada (version 1, 167/218 tok/s). No hay medidas publicadas en GPU de consumo.
- GPU de consumo: por tamano (21,49 GB), cabe en tarjetas de 24 GB o mas, aunque el dato de rendimiento en ellas no esta disponible.
- Despliegue: llama.cpp; ejemplos con `llama-server -m model-00001-of-00002.gguf -ngl 99 -c 8192 --jinja` y anadiendo `--spec-type draft-mtp --spec-draft-n-max 1` para decodificacion especulativa. Ambos shards deben estar en la misma carpeta.
- Latencia y throughput: 167 tok/s (MTP off) y 218 tok/s (MTP on) en H200 NVL de la version 1; 0,76x tiempo por token con MTP en CPU de 24 hilos.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (opciones multiples 1.702) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este build | 21,49 GB | no disponible | 66,9% | Apache 2.0 | Hugging Face, GGUF |
| qmint QM-IQ3_S-2bitPLE | 21,42 GB | no disponible | 64,2% | no disponible | Hugging Face, GGUF |
| AtomicChat AD-IQ1-Quality-v5 | 20,36 GB | no disponible | 62,5% | no disponible | Hugging Face, GGUF |
| KarLexAI KLX-IQ1_S | 19,29 GB | no disponible | 65,3% | no disponible | Hugging Face, GGUF |
| Qwen4-35B-A3B BF16 (original) | no disponible | no disponible | 64,5% | Apache 2.0 | Hugging Face |

Caveat: el build de este modelo se eligio usando parte de las preguntas de la tabla, lo que favorece sus resultados frente a los otros builds; en las preguntas de opcion multiple en coreano no se confirma diferencia frente a KarLexAI (+0,5 pp [-0,8, +1,7]).

## Limitaciones y advertencias

- El modelo no se ha ejecutado en un test reservado; la version 1 perdio 3,0 puntos en matematicas sobre ese test y no se sabe si ocurre lo mismo con la version 2.
- La lectura de logs con condiciones sigue 7,5 puntos por debajo del original [-12,5, -2,5].
- Un mayor acierto en opcion multiple no implica mejor conocimiento: la mayor parte de la mejora proviene de dos tareas (juegos de palabras en ingles y construccion de frases en coreano).
- La redaccion cambia con MTP, batch size y hardware: con MTP activo, ninguna de las 24 respuestas de prueba fue identica palabra por palabra al modo sin MTP.
- Las respuestas en CPU y GPU pueden diferir: en la version 1 coincidieron en un 94,0% de 400 peticiones; no medido en la version 2.
- En coreano debe usarse temperatura baja: en la version 1 el texto extranjero disperso paso del 34,5% al 56,1% con temperatura 1,0.
- No hay evaluacion de calidad en contexto largo, seguridad, ni idiomas distintos de coreano e ingles; tampoco de capacidades de vision.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivan de Qwen/Qwen4-35B-A3B y el texto de la model card advertido acaba truncado, por lo que debe revisarse la licencia del modelo base.
- No se han publicado medidas de velocidad en GPU para esta version concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 1: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-GGUF
- Cuantizacion de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- KarLexAI KLX-IQ1_S: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF
- qmint QM-IQ3_S-2bitPLE: https://huggingface.co/qmint-ai/Qwen4-35B-A3B-GGUF
- AtomicChat AD-IQ1-Quality-v5: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Tarjeta en coreano: ./MODEL_CARD.ko.md
- Guia de ejecucion: ./RUNNING.md
- Papers referenciados en las etiquetas: arxiv:2604.18556 y arxiv:2605.00649 (no se dispone de sus titulos en la informacion proporcionada)
