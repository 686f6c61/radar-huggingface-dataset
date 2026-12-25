# webmp3/Sakura-Agent-Venus-125BA6B-TQ-GGUF

## Resumen

Sakura-Agent-Venus-125BA6B-TQ es una cuantizacion GGUF experimental del modelo Agent-Venus-125BA6B de inclusionAI, publicada por el usuario webmp3. Se trata de un modelo Mixture of Experts (MoE) de aproximadamente 125.743.653.760 parametros, orientado a tareas de agente sobre ordenador (computer use), automatizacion de navegador, uso de herramientas y trabajo con terminal y ficheros. El modelo base esta disponible en ingles (en) y chino (zh) y tiene una ventana de contexto que el autor usa a 65536 tokens en el ejemplo de despliegue.

La relevancia por encima de esta version concreta esta en que convierte un modelo de 125B en un unico fichero GGUF de 34,0 GB, pensado para ejecutarse en maquinas con alrededor de 38 GB de memoria de GPU, fundamentalmente AMD Strix Halo con 64 GB de memoria, mientras que un despliegue convencional necesitaria bastante mas. Para ello los tensores de los expertos se almacenan en codigos trellis con aproximadamente 2 bits por peso, manteniendo el resto de tensores en Q6_K o superior.

Se trata de una publicacion de comunidad independiente que no corresponde a una version oficial de los autores originales, y que ademas exige un fork de llama.cpp con los tipos trellis de AgentionAI (TQ2_T, TQK7): no carga en llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); no disponible el detalle de capas y expertos |
| Parametros totales | 125.743.653.760 |
| Parametros activos | No disponible |
| Longitud de contexto | 65536 tokens (valor usado en el ejemplo de lanzamiento del autor; no se especifica el maximo oficial) |
| Tipos de cuantizacion | Fichero TQ: expertos en TQK7 (1,875 bits) y TQ2_T (2,125 bits); resto de tensores en Q6_K o superior; KV cache q8_0 en el ejemplo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Qwen Community License 1.0 (etiquetada como other) |
| Formato de pesos | GGUF, fichero unico de 34,0 GB; requiere runtime con tipos trellis (fork agentionai/llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, Agent-Venus-125BA6B, es un modelo de tipo image-text-to-text con arquitectura MoE y aproximadamente 125,7 mil millones de parametros totales, desarrollado por el Venus Team de inclusionAI. Esta orientado a agentes que operan ordenadores, navegadores y herramientas, e incorpora entrada de imagen mediante un projector separado (mmproj en F16). El modelo base parece derivar de la familia Qwen (la cuantizacion usa la importance matrix de Unsloth del modelo Qwen3.8-Flash-Next, que la model card identifica como base). No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta ficha es el esquema de cuantizacion. Los tensores de los expertos se rotan con una transformada de Hadamard normalizada en bloques de 128 y despues se codifican con codigos trellis: una matriz de errores relativa al cuadrado de 0,107 para los tensores de gate y up (TQK7, 1,875 bits) y de 0,076 para down (TQ2_T, 2,125 bits). El formato y el codebook son de AgentionAI (licencia MIT), aunque el codificador utilizado aqui es propio de webmp3 y no el codificador de produccion de AgentionAI, por lo que la calidad puede diferir de sus ficheros Gyro. El resto de tensores se cuantiza con la importance matrix de Unsloth del modelo base, lo que ayuda a preservar la fidelidad de las capas no expertas.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con soporte de entrada de imagen mediante el projector (mmproj) separado.
- Agente de computer use: el modelo base esta disenado explicitamente para operar interfaces graficas, con evaluaciones en OSWorld-Verified, OSWorld 2.1 y WeaveBench.
- Automatizacion de navegador y busqueda web: evaluado en SaaS-Bench, WebArena-Verified, VisBrowse, BrowseComp-V³ y MMSearch-Plus.
- Uso de herramientas (tool calling): evaluado en MCP-Atlas, Toolathlon-Verified, AutomationBench y GAIA2.
- Habilidades y agentes de un solo paso/multipaso: evaluado en SkillsBench y Skill-Use.
- Trabajo con terminal, ficheros y hojas de calculo: evaluado en Terminal-Bench 2.1 y 4.1, TUA-Bench, ALE-CLI, SpreadsheetBench 2 y Workspace-Bench-Lite.
- Multilinguee limitado a ingles y chino.
- Seguridad conductual: el modelo base reporta una media de 85,6 en su bateria de evaluaciones de seguridad.
- Compatible con API OpenAI en el runtime (http://127.0.0.1:8080/v1).
- No se incluye el draft head (MTP) para decodificacion especulativa en esta cuantizacion.

## Casos de uso

- Automatizacion de soporte en escritorio remoto: el modelo puede controlar un navegador o una interfaz de escritorio para resolver tareas de atencion al cliente de varios pasos; su fortaleza en OSWorld-Verified (85,9 en el modelo base) y MCP-Atlas (89,8) lo hace adecuado para flujos donde hay que interactuar con herramientas y aplicaciones reales.
- Agente de navegacion con busqueda web: para tareas de investigacion y extraccion de datos en sitios SaaS y motores de busqueda, gracias a sus resultados en SaaS-Bench (81,5) y BrowseComp-V³ (60,0).
- Automatizacion de pipelines de terminal y ficheros: para ejecutar secuencias de comandos, gestionar ficheros y correcciones de codigo en entornos de desarrollo; su puntuacion en Terminal-Bench 2.1 (88,8) indica un rendimiento alto para este tipo de tareas, aunque la ventana de contexto y el runtime deben ajustarse al caso.
- Agente de IA con una pila de herramientas (MCP): sirve como controlador central que decide que herramientas invocar en un flujo de trabajo multi-paso; los datos de MCP-Atlas (89,8) y Toolathlon-Verified (77,5) respaldan esta funcion.
- Automatizacion de hojas de calculo: puede manipular hojas de calculo y generar formulas o scripts; su puntuacion en SpreadsheetBench 2 (31,2) es la mejor de la comparativa aunque moderada, por lo que conviene usarlo con verificacion humana.
- Despliegue en hardware con memoria de GPU limitada: su proposito principal es ejecutar un modelo de 125B en un solo nodo con unos 38-40 GB de VRAM, incluidos equipos AMD Strix Halo de 64 GB de memoria unificada; encaja en escenarios de inferencia local por debajo de los 48 GB de una GPU profesional.
- Investigacion de tecnicas de cuantizacion: el propio fichero y su modelo de codificacion son un objeto de estudio para evaluar cuantizaciones trellis en MoE, aunque el autor no ha medido divergencia KL ni benchmarks cuantizados.

## Benchmarks y rendimiento

Resultados publicados por el Venus Team para el modelo original (sin cuantizar). Porcentajes, mayor es mejor; en negrita, la mejor puntuacion de cada fila. **No corresponden a esta cuantizacion**: los ficheros cuantizados puntuaran por debajo, en una cuantia no medida por el autor.

| Benchmark | Agent-Venus 125B | Qwen3.8-Flash-Next (base) | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| OSWorld-Verified | **85,9** | 74,2 | 75,2 | 78,6 | 72,2 | 61,2 |
| OSWorld 2.1 | **70,4** | 58,8 | 69,6 | 64,0 | 68,1 | 60,1 |
| WeaveBench | **83,6** | 68,4 | 80,4 | 77,9 | 57,4 | 55,7 |
| SaaS-Bench | **81,5** | 75,8 | 78,3 | 71,6 | 62,3 | 61,6 |
| WebArena-Verified | **67,2** | 64,9 | 67,1 | 62,1 | 66,1 | 65,5 |
| VisBrowse | **74,6** | 69,2 | 70,4 | 68,1 | 71,0 | 64,5 |
| BrowseComp-V³ | **60,0** | 58,3 | 56,0 | 55,7 | 58,7 | 52,3 |
| MMSearch-Plus | **65,2** | 63,9 | 61,9 | 59,0 | 62,9 | 55,8 |
| MCP-Atlas | **89,8** | 78,5 | 83,9 | 81,0 | 78,0 | 83,0 |
| Toolathlon-Verified | **77,5** | 73,5 | 75,3 | 75,3 | 73,5 | 73,1 |
| AutomationBench | **63,7** | 48,3 | 55,7 | 46,5 | 52,5 | 53,0 |
| GAIA2 | **64,1** | 61,0 | 58,5 | 61,0 | 60,9 | 60,3 |
| SkillsBench | **73,2** | 63,4 | 64,9 | 54,0 | 66,9 | 58,9 |
| Skill-Use | **76,3** | 70,1 | 75,7 | 72,9 | 75,1 | 67,8 |
| Terminal-Bench 2.1 | **88,8** | 86,5 | 87,6 | 84,3 | 83,1 | 85,4 |
| Terminal-Bench 4.1 | 34,3 | 24,2 | **39,4** | 25,3 | 11,6 | 5,6 |
| TUA-Bench | **69,5** | 57,2 | 67,8 | 61,4 | 67,2 | 64,0 |
| ALE-CLI | 34,9 | 26,7 | **36,0** | 29,1 | 31,4 | 27,9 |
| SpreadsheetBench 2 | **31,2** | 27,4 | 27,4 | 30,8 | 29,9 | 24,9 |
| Workspace-Bench-Lite | **71,7** | 68,7 | 63,8 | 68,3 | 66,3 | 65,8 |
| Media de los 20 | **68,2** | 61,0 | 64,7 | 61,3 | 60,8 | 57,3 |
| Seguridad conductual, media | **85,6** | 72,8 | 80,5 | 74,9 | 75,6 | 77,7 |

En esta cuantizacion concreta no se han publicado resultados de benchmarks. El autor solo verifico dos prompts cortos (ingles y aleman) respondidos correctamente en CPU; no se midieron divergencia KL, tool calling, computer use, entrada de imagen ni velocidad en GPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 38-40 GB para los pesos (el fichero pesa 34,0 GB) y unos 35 GB en funcionamiento con contexto de 64k, segun los calculos del autor a partir del tamano de fichero. Ademas hace falta el projector mmproj F16 para imagenes y la tabla compartida de n-gramas (28,8 GB) que permanece en SSD.
- Con 32 GB de memoria de GPU no es ejecutable: los pesos solos superan ese limite.
- Con 48 GB (una tarjeta o 2 x 24 GB) funciona con margen para mas contexto.
- AMD Strix Halo con 64 GB: es el objetivo para el que se construyo el fichero.
- Con mas de 64 GB de memoria de GPU, el autor recomienda usar los ficheros estandar en lugar de esta variante TQ.
- Opciones de despliegue: llama-server del fork agentionai/llama.cpp con tipos trellis TQ2_T/TQK7, usando las opciones --model-ple para la tabla n-gram, --mmproj para imagenes, -ngl 999, -fa on, --jinja, -c 65536, -ctk q8_0, -ctv q8_0, --temp 1.0, --top-p 0.95 y --top-k 20. La API compatible con OpenAI queda en http://127.0.0.1:8080/v1.
- No es compatible con llama.cpp estandar, vLLM ni TGI en el momento de publicacion de esta ficha, ya que dependen de soporte de los tipos trellis.
- Latencia y throughput: no medidos por el autor. No se dispone de datos de tokens por segundo.

## Comparativa con modelos similares

Comparativa en terminos de los datos publicados para los modelos base (no cuantizados), por tamano y por tarea de agente. Los valores de rendimiento corresponden a la media de los 20 benchmarks publicados en la model card del modelo original.

| Modelo | Parametros | Contexto | Media de 20 benchmarks (base) | Licencia | Disponibilidad en GGUF |
|---|---|---:|---:|---|---|
| Agent-Venus-125BA6B (este) | 125,7B (activos no disponibles) | 65536 en uso; maximo no disponible | 68,2 | Qwen Community License 1.0 | Si, cuantizacion TQ experimental de webmp3 |
| Qwen3.8-Flash-Next (base) | No disponible | No disponible | 61,0 | No disponible | No disponible |
| DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | 64,7 | No disponible | No disponible |
| GLM-5.3-Flash | No disponible | No disponible | 61,3 | No disponible | No disponible |
| Hy4-Flash | No disponible | No disponible | 60,8 | No disponible | No disponible |
| Qwen4-35B-A3B | 35B con 3B activos (segun el nombre) | No disponible | 57,3 | No disponible | No disponible |

En tareas de terminal y ficheros el modelo base no siempre lidera: DeepSeek-V4.1-Flash-1017 le supera en Terminal-Bench 4.1 (39,4 frente a 34,3) y en ALE-CLI (36,0 frente a 34,9), aunque queda por detras en el resto. En tareas de automatizacion, navegador y uso de herramientas Agent-Venus-125B es el mejor de la comparativa publicada.

## Limitaciones y advertencias

- Esta cuantizacion es experimental y de comunidad: no es una version oficial de inclusionAI y su calidad puede diferir de la del modelo original.
- No carga en llama.cpp upstream: exige un runtime con tipos trellis (agentionai/llama.cpp) y el uso de --model-ple en lugar de --ple.
- El codificador trellis es propio de webmp3, no el de produccion de AgentionAI, por lo que el resultado puede no equivaler a sus ficheros Gyro.
- No se han medido divergencia KL, benchmarks cuantizados, tool calling, computer use, entrada de imagen ni velocidad en GPU; las pruebas realizadas son dos prompts cortos en CPU.
- El draft head (MTP) no se incluye, por lo que no se puede usar decodificacion especulativa con este fichero.
- Idiomas soportados limitados a ingles y chino: la calidad en castellano no esta garantizada ni evaluada.
- Riesgo de alucinacion y de acciones erroneas en un agente que actua sobre el ordenador: el propio autor advierte de ejecutarlo con permisos limitados y revisar que acciones esta autorizado a realizar.
- Licencia Qwen Community License 1.0: las empresas que ofrezcan el modelo como servicio necesitan una licencia aparte de Qwen. Se trata de una licencia "other" con condiciones adicionales.
- Requiere dos ficheros adicionales compartidos (tabla de n-gramas de 28,8 GB y projector de imagenes) que ocupan espacio en disco y complican el despliegue.
- Depende de un fork de llama.cpp menos mantenido que el upstream, con riesgo de deriva de compatibilidad.
- En hardware con mas de 64 GB de memoria de GPU es preferible usar los ficheros GGUF estandar, mas precisos.
- El autor no ha medido consumo real de memoria ni rendimiento en GPU; los numeros de 38-40 GB son calculados a partir del tamano de fichero.

## Enlaces

- Ficha de esta cuantizacion en Hugging Face: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-TQ-GGUF
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Repositorio principal de cuantizaciones GGUF de webmp3: https://huggingface.co/webmp3/Sakura-Agent-Venus-125BA6B-GGUF
- Runtime con tipos trellis (agentionai/llama.cpp): https://github.com/agentionai/llama.cpp
- Importance matrix de Unsloth para Qwen3.8-Flash-Next: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Licencia Qwen Community License 1.0: licencia incluida en el repositorio (LICENSE)
