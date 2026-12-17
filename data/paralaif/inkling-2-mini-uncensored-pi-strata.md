# paralaif/Inkling-2-Mini-Uncensored-pi-Strata

## Resumen

Inkling-2-Mini-Uncensored-pi-Strata es un modelo multimodal de texto e imagen derivado de Inkling-2-Mini, publicado por el usuario paralaif como un archivo `.strata` v1.1 (formato propietario del motor Strata, no compatible con safetensors, GGUF, vLLM, llama.cpp, Ollama ni transformers). El modelo resulta de fusionar el adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted` (entrenado con RL, TRL AsyncGRPO, para el agente de programacion pi con esfuerzo de razonamiento `high`) sobre la base `RX5950XT/Inkling-2-Mini-Uncensored-Strata` en cuantizacion SQ-15, pensada para tarjetas de 16 GB de VRAM.

La relevancia de esta ficha es acotada: el artefacto solo es utilizable dentro del ecosistema Strata (version 0.2.22 o posterior, motor Inkling 0.1.69) y su proposito es servir el adaptador sin que el motor tenga que soportar LoRA en tiempo de ejecucion. El autor reporta que el adaptador eleva Terminal-Bench 2.1 del 44,2 % al 56,9 % con un limite de una hora por tarea, atribuyendo la mejora a un menor numero de llamadas a herramientas y de tokens, no a una mayor capacidad sin limite de tiempo.

El repositorio ocupa 15,0 GB e incluye el archivo principal de 14,35 GB, el modulo de vision oficial de 0,64 GB, el tokenizador, la plantilla de chat y el script de fusion. No se dispone de datos sobre idiomas soportados, parametros ni contexto maximo en la informacion proporcionada, salvo la referencia a `--max-context 98304` en las instrucciones de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se mencionan 24 capas, proyecciones de atencion y "expertos", lo que sugiere arquitectura MoE, sin confirmar) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 98.304 tokens (valor de `--max-context` usado en las pruebas del autor; no confirmado como maximo del modelo) |
| Tipos de cuantizacion | SQ-15 (formato `.strata`); matrices internas en BF16 y Q8_ROW (int8 con una escala f32 por fila, absmax/127) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.1 (propietario del motor Strata); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible describe el proceso de fusion, no la arquitectura completa del modelo base. El adaptador es un PEFT LoRA con rango r = 32 y alpha = 64 aplicado exclusivamente a las proyecciones de atencion `wq_du`, `wk_dv`, `wv_dv` y `wo_ud` de las 24 capas (96 matrices en total). La fusion consiste en sumar `2 · B·A` a esas matrices y reescribirlas en el formato que ya usaba el archivo `.strata`; el resto de bytes (expertos, borrador DSpark, embeddings) permanece identico y el tamano del archivo no cambia.

El detalle tecnico mas relevante es el tratamiento de las matrices cuantizadas en 8 bits (Q8_ROW): como el cambio del LoRA representa aproximadamente el 0,15 % del peso, muy por debajo de un paso de int8, sumarlo sobre los valores desquantizados y redondear de nuevo lo eliminaria por completo (el autor midio que sobrevivia el 0 %). Por eso se parte del peso en precision completa de `thinkingmachines/Inkling-2-Mini` para las matrices no editadas y de `OpenUncensored/Inkling-2-Mini-Uncensored` (commit `4e5f06d7`) para las 20 matrices `wo_ud` de las capas 4 a 23 modificadas por el proceso de "uncensoring". Tras la fusion, el autor verifica que el cambio completo del LoRA esta presente en las matrices de 8 bits (ganancia aproximada de 1,0 frente a `2 · B·A`) y alrededor del 70 % en las BF16, perdida habitual en cualquier fusion en bf16. El adaptador se entreno con aprendizaje por refuerzo (TRL AsyncGRPO) para el agente pi con esfuerzo `high`.

## Capacidades

- Generacion de texto conversacional y multimodal de entrada imagen-texto (pipeline `image-text-to-text`), con modulo de vision oficial incluido en el repositorio.
- Razonamiento con niveles de esfuerzo configurables (`reasoning_effort`); el adaptador esta entrenado especificamente para `high`.
- Uso como agente de programacion (coding agent) dentro del harness pi, con capacidad de invocar herramientas y ejecutar tareas de varios pasos.
- Soporte de tool calling a traves de la API Chat Completions de Strata (el adaptador no se entreno con la API Responses).
- Capacidades multilingues: no disponible.
- Modo "uncensored" / abliterated: el modelo base ha sido modificado para reducir rechazos, con implicaciones que se detallan en limitaciones.

## Casos de uso

- Agente de programacion en terminal: el modelo esta entrenado para operar como backend del agente pi con esfuerzo `high`, resolviendo tareas de Terminal-Bench 2.1 con menos llamadas a herramientas y menos tokens que la base, lo que reduce coste y latencia en flujos de trabajo acotados en tiempo.
- Automatizacion de tareas de desarrollo en local: al caber en una GPU de 16 GB (probado en RTX 5060 Ti 16 GB con 62 GB de RAM del sistema y contexto de 98.304 tokens), permite ejecutar un agente de codigo en una estacion de trabajo sin depender de APIs externas.
- Asistencia sobre capturas de pantalla o diagramas: el modulo de vision permite alimentar imagenes junto con texto, util para interpretar errores en pantalla, interfaces o documentacion grafica dentro de un flujo de depuracion.
- Experimentacion con modelos sin censura en investigacion: util para estudiar comportamiento de modelos abliterated en tareas de red teaming o evaluacion de sesgos, siempre dentro del marco legal y etico aplicable.
- Integracion en pipelines propios mediante la API Chat Completions de Strata (`http://127.0.0.1:8081/v1`), con soporte de `reasoning_effort` y `max_tokens` como campos de compatibilidad.
- Evaluacion comparativa de adaptadores: el repositorio hermano con el adaptador de esfuerzo `none` permite comparar el efecto del nivel de razonamiento sobre la misma base en tareas de agente.

## Benchmarks y rendimiento

El unico dato publicado en la informacion disponible es el reportado por los autores del adaptador:

| Benchmark | Base | Con adaptador pi (effort high) | Condiciones |
|---|---|---|---|
| Terminal-Bench 2.1 | 44,2 % | 56,9 % | Limite de una hora por tarea |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El autor del adaptador atribuye la mejora a un menor numero de llamadas a herramientas y de tokens, no a una mayor capacidad sin limite de tiempo.

## Requisitos de hardware

- VRAM estimada: el archivo SQ-15 esta disenado para tarjetas de 16 GB; el autor lo probo en una RTX 5060 Ti de 16 GB con 62 GB de RAM del sistema, lo que implica descarga de expertos a memoria del sistema.
- GPU recomendadas: no hay datos para A100, H100 u otras; el unico hardware verificado es RTX 5060 Ti 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas, con RAM del sistema suficiente (62 GB en la prueba).
- Opciones de despliegue: exclusivamente el motor Strata (version 0.2.20 o posterior; probado con Strata 0.2.22 e Inkling engine 0.1.69) mediante `strata launch --family inkling-2-mini`. vLLM, llama.cpp, Ollama y transformers no pueden cargar el archivo `.strata`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-pi-Strata (este) | No disponible | 98.304 (configurado) | Terminal-Bench 2.1: 56,9 % | Apache 2.0 | Solo motor Strata |
| Inkling-2-Mini-Uncensored-pi-preview-Strata | No disponible | No disponible | No disponible | Apache 2.0 | Solo motor Strata (adaptador effort `none`) |
| RX5950XT/Inkling-2-Mini-Uncensored-Strata | No disponible | No disponible | No disponible | Apache 2.0 | Solo motor Strata (base sin adaptador pi) |
| harness-hub/Inkling-2-Mini-pi-adapted | No disponible | No disponible | Terminal-Bench 2.1: 56,9 % (reportado por sus autores) | No disponible | Adaptador LoRA PEFT/vLLM |

La comparativa se limita a variantes del mismo linaje, ya que no hay datos de parametros ni de rendimiento frente a modelos de otras familias.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo `.strata` v1.1 solo funciona con el motor Strata; no es cargable en vLLM, llama.cpp, Ollama ni transformers, lo que descarta su uso en la mayoria de stacks de produccion.
- Version minima del motor: se requiere Strata 0.2.20 o posterior; versiones anteriores del motor Inkling tienen un bug conocido de lectura de prompt cuando los expertos residen en memoria del sistema.
- Nivel de razonamiento: el adaptador esta entrenado para `reasoning_effort: high`, pero el valor por defecto de Strata para Inkling es `low`; si no se configura explicitamente, el rendimiento esperado no se alcanza.
- API: el adaptador no se entreno con la API Responses; hay que usar Chat Completions.
- Modelo "uncensored"/abliterated: la reduccion de rechazos implica mayor probabilidad de generar contenido sensible o inapropiado; requiere filtros y politicas de uso adicionales en cualquier despliegue.
- Riesgo de alucinacion: no hay datos especificos publicados; aplica el riesgo general de los modelos de lenguaje, agravado en tareas de agente donde los errores se propagan entre pasos.
- Perdida de la fusion: la fusion del LoRA conserva aproximadamente el 70 % del cambio en las matrices BF16, por lo que el comportamiento puede diferir ligeramente del adaptador original aplicado en tiempo de ejecucion.
- Sesgos e idiomas: no disponible; no se documentan sesgos conocidos ni lista de idiomas soportados.
- Licencia: Apache 2.0 en el repositorio, pero las condiciones de las fuentes base (`thinkingmachines/Inkling-2-Mini`, `OpenUncensored/Inkling-2-Mini-Uncensored`) no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/paralaif/Inkling-2-Mini-Uncensored-pi-Strata
- Repositorio hermano (adaptador effort `none`): https://huggingface.co/paralaif/Inkling-2-Mini-Uncensored-pi-preview-Strata
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base de la fusion: https://huggingface.co/RX5950XT/Inkling-2-Mini-Uncensored-Strata
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo sin censura de referencia: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Motor Strata: https://github.com/Niko1221/Strata
- Agente pi: https://github.com/earendil-works/pi
