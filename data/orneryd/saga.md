# OrneryD/SAGA

## Resumen

SAGA 2.7B for Heimdall es un experimento de OrneryD construido sobre el modelo base `ridger/MMfreeLM-2.7B`. Se trata de un clasificador ternario extremadamente pequeno (25.600 pesos) que selecciona la accion del asistente dentro de NornicDB, un motor de grafos, mediante el plugin Heimdall escrito en Go. El modelo esta etiquetado como experimental y su interfaz difiere por completo de la version anterior v0.2, que queda archivada con su licencia MIT original.

La propuesta es inusual: en lugar de un LLM generativo convencional, el pipeline combina un decodificador de texto libre con una cabeza clasificadora de 38.168 bytes que interpreta la ultima intervencion del usuario y decide que accion tomar (consultar herramienta, responder, rechazar, etc.). El historial verificado lo mantiene Heimdall, no el modelo, porque no existe cache KV creciente y cada peticion se reproduce desde cero con un limite de 2.048 posiciones heredado de la configuracion del checkpoint base.

Su relevancia es acotada pero clara para quien trabaja con agentes sobre grafos y quiere ejecutar inferencia embebida en Go sin depender de Python. Los datos publicados miden etiquetas de accion, no calidad de respuesta libre, y el propio autor advierte de que tanto las respuestas sin asistencia como la generacion de Cypher siguen siendo debiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ternario recurrente derivado de MMfreeLM-2.7B, con cabeza clasificadora de 25.600 pesos que agrupa estados de token normalizados |
| Parametros totales | 2.700 millones (modelo base); la cabeza clasificadora anade 25.600 pesos / 38.168 bytes |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 posiciones segun la configuracion del checkpoint; sin cache KV creciente |
| Tipos de cuantizacion | Ternaria (pesos en {-1, 0, 1}); no se documentan otros formatos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (la version v0.2 archivada mantiene MIT) |
| Formato de pesos | Pesos binarios propios cargados por el plugin Go Heimdall; tamano de repo 0.9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura recurrente de MMfreeLM-2.7B con pesos ternarios, lo que explica su huella reducida en disco (0,9 GB para 2.700 millones de parametros). Sobre esa base, SAGA anade una cabeza clasificadora de 25.600 pesos que agrupa los estados de token normalizados del ultimo mensaje del usuario para predecir la accion del asistente. La inferencia se ejecuta de forma nativa en Go mediante el plugin Heimdall de NornicDB, con Vulkan opcional como backend acelerado; el entrenamiento se realizo en Python con MLX sobre Apple Silicon.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion declarada es el cambio de tarea despues de una llamada a herramienta: frente a la version previa, que repetia conteos anteriores, el clasificador nuevo mira solo el ultimo turno del usuario mientras Heimdall conserva el historial verificado (argumentos, valores previos y comparaciones). La evaluacion publicada es comparativa entre las politicas 2.7B anterior y actual sobre 53 preguntas retenidas, no un benchmark estandar.

## Capacidades

- Seleccion de acciones del asistente dentro de NornicDB: responder, invocar herramienta, solicitar explicacion o rechazar.
- Gestion de cambio de tarea despues de una llamada a herramienta, usando el historial que mantiene Heimdall.
- Repeticion, comparacion y recuperacion de valores previos a partir del historial verificado (14/15 en la evaluacion del autor).
- Generacion de texto libre mediante el decodificador base de MMfreeLM-2.7B, en ingles.
- Inferencia embebida en Go sin dependencia de Python en tiempo de ejecucion.
- Integracion con tool calling a traves de las propuestas de accion que produce la cabeza clasificadora.
- Capacidad multilingue limitada al ingles.
- No se documentan vision, audio, modo thinking ni function calling con esquemas arbitrarios.

## Casos de uso

- Asistente de consultas sobre grafos en NornicDB: el modelo decide si debe responder o proponer una llamada a herramienta, y Heimdall ejecuta la consulta con el historial verificado. Adecuado porque el clasificador de 25.600 pesos esta disenado exactamente para separar acciones en ese entorno.
- Agente con memoria de resultados de herramientas: si el usuario pide comparar o recordar conteos previos, Heimdall aporta los valores y el modelo solo selecciona la accion (14/15 en repeticion, valor previo o diferencia). Util en flujos de verificacion de readiness o inventarios.
- Enrutado de tareas en un pipeline interno: antes de invocar un servicio, el modelo clasifica la intencion del ultimo turno. Sirve como filtro preliminar siempre que se confirme la intencion y el acceso antes de ejecutar.
- Despliegue embebido en aplicaciones Go: proceso con RSS alrededor de 450 MiB tras la cuarta peticion con Vulkan y 1.774 MiB en CPU segun el autor, lo que permite incrustar el asistente en un binario de servidor sin stack Python.
- Prototipos de investigacion sobre modelos ternarios recurrentes: el repo de 0,9 GB permite probar decodificacion ternaria y politica de acciones con hardware modester (Radeon VII Vega 20 de 16 GB en la medicion publicada).
- Evaluacion de agentes con politicas conservadoras: el filtro de texto en Go veta las 6 propuestas erroneas de 28 casos negativos, lo que da un patron de rechazo previo a la ejecucion para dominios de solo lectura.

## Benchmarks y rendimiento

La unica comparacion publicada es interna entre la politica 2.7B anterior y la actual, sobre acciones, no sobre calidad de respuesta.

| Seleccion de accion | Anterior 2.7B | Actual 2.7B |
|---|---:|---:|
| Todas las decisiones | 41/91 | 82/91 |
| Aisladas | 25/38 | 34/38 |
| Despues de dos conteos | 16/53 | 48/53 |
| Cambio de etiqueta o servicio tras conteos | 2/24 | 23/24 |
| Repeticion, valor previo o diferencia | 11/15 | 14/15 |
| Explicacion o rechazo (ambos contextos) | 7/28 | 22/28 |

La evaluacion se hizo en MLX sobre 53 preguntas retenidas distintas, 38 de ellas tambien sin el historial compartido de dos conteos. El autor advierte de que el clasificador no ve turnos anteriores, por lo que las preguntas repetidas no son independientes, y que la coincidencia con la politica anterior en los 27 turnos de usuario del conjunto original de 33 casos es alta. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

Rendimiento nativo en Go sobre Radeon VII Vega 20, Linux amd64, Ryzen 5 3600:

| Medicion | Vulkan | CPU |
|---|---:|---:|
| Apertura + verificacion + asignacion | 1,31 s | 1,17 s |
| Primera peticion tras apertura | 7,80 s | 32,45 s |
| Primera decision en caliente | 4,23 s | 17,59 s |
| Decodificacion en caliente (tokens/s) | 8,53 | 2,03 |
| Decodificacion completa de respuesta | 7,76 s | 32,51 s |
| Salida extremo a extremo (tokens/s) | 3,87 | 0,92 |
| Heap tras carga + GC | 167,8 MiB | 870,3 MiB |
| RSS tras cuarta peticion | 450,4 MiB | 1.774,2 MiB |
| Cambio de VRAM tras carga | 1,0 MiB | 0,0 MiB |
| Cambio de GTT tras carga | 703,5 MiB | 0,0 MiB |

La ventana de decodificacion observada fue de 8,37 a 8,69 tokens/s en Vulkan y de 2,01 a 2,03 tokens/s en CPU. Un ejemplo embebido en NornicDB completo (arranque, dos instantaneas aleatorias, comprobaciones de denegacion, conversacion de tres turnos y apagado) tardo 75,6 s con un pico de RSS de 1.489,6 MiB. El autor aclara que en esa maquina casi todos los pesos Vulkan residieron en GTT (memoria de sistema accesible por GPU) y no en VRAM, por lo que el cambio de VRAM de 1 MiB no debe interpretarse como que el modelo quepa en 1 MiB.

## Requisitos de hardware

- VRAM/TTL: el informe recoge un cambio de GTT de 703,5 MiB y un pico de RSS de 1.126,9 MiB en la prueba de prompt largo; el modelo completo no cabe en VRAM segun los propios datos, y el proceso necesita entre 450 MiB y 1.774 MiB de RSS segun backend.
- Acelerador recomendado: Radeon VII Vega 20 de 15,98 GiB con Mesa RADV es la plataforma medida; no se documentan resultados en NVIDIA ni Apple.
- GPU consumer: cabida plausible en cualquier GPU con varios GB de VRAM o en CPU, dado el tamano ternario, pero no hay especificacion minima oficial.
- Despliegue: plugin Go Heimdall dentro de NornicDB, con Vulkan opcional; el entrenamiento usa Python y MLX en Apple Silicon. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,53 tokens/s en decodificacion en caliente con Vulkan (8,37-8,69) y 2,03 tokens/s en CPU; salida extremo a extremo de 3,87 y 0,92 tokens/s respectivamente.
- Arranque: primera peticion 7,80 s (Vulkan) y 32,45 s (CPU) en la estacion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGA 2.7B for Heimdall | 2,7B totales, 25.600 en la cabeza clasificadora | 2.048 posiciones | 82/91 en seleccion de accion (evaluacion propia) | Apache 2.0 | Hugging Face, 0 descargas y 1 like; repo de 0,9 GB |
| ridger/MMfreeLM-2.7B | 2,7B | 2.048 posiciones | No disponible en la informacion proporcionada | No disponible | Hugging Face |
| SAGA v0.2 router (archivada) | No disponible | No disponible | No disponible | MIT | Repo archivado `archive/v0.2` |

No se identifican en la informacion proporcionada otros modelos ternarios recurrentes comparables en tarea (clasificacion de acciones sobre grafos). No hay benchmarks estandar con los que comparar frente a modelos densos de 2-3B.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo senala como tal y advierte de que la calidad de respuestas sin asistencia y de Cypher generado es debil.
- Contexto: la configuracion fija 2.048 posiciones y no hay cache KV creciente; con 128 tokens de respuesta quedan 1.920 de entrada incluyendo formato y con 512 quedan 1.536. El autor afirma que no se ha establecido una longitud de contexto general fiable.
- Alucinacion y recall: en el control de posicion, de 53 predicciones erroneas por colocacion tardia, 48 tenian probabilidad top de al menos 0,5 y no habrian activado la heuristica de incertidumbre; mover la frase junto a la pregunta no corrigio el recall.
- Clasificacion erratica con contexto no declarado: una peticion que dependa de informacion implicita puede etiquetarse mal. El modelo solo propuso llamadas en 6 de 28 casos negativos y el filtro conservador de Go puede tambien rechazar solicitudes legitimas.
- Dependencia de confirmacion externa: el asistente propone, pero el autor recomienda confirmar intencion y acceso antes de ejecutar cualquier llamada.
- Historico v0.2 incompatible: la interfaz, los archivos y la licencia (MIT) de la version anterior difieren; quien usara las rutas originales debe fijar la revision indicada.
- Idiomas: solo ingles; no se documenta soporte multilingue.
- Produccion: no hay benchmarks independientes, ni versionado semantico de pesos, ni caracteristicas de licencia revisadas para uso comercial mas alla de Apache 2.0.
- Sesgos: no se documentan evaluaciones de sesgo ni alineacion social en el material disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrneryD/SAGA
- Modelo base: https://huggingface.co/ridger/MMfreeLM-2.7B
- Configuracion del checkpoint base: https://huggingface.co/ridger/MMfreeLM-2.7B/blob/77deff0c1c9ac79aa51eb3ab7dd34fc375bf9324/config.json
- README de la version archivada: archive/v0.2/README.md (en el repositorio del modelo)
- Resultados por pregunta: access/user-eval.json (en el repositorio del modelo)
- Diagrama de runtime: architecture.svg (en el repositorio del modelo)
- Graficas de rendimiento y recall sintetico: performance.svg (en el repositorio del modelo)
- Revision fijada para scripts antiguos: `hf download OrneryD/SAGA router-8.json --revision 07b8ef699cee6c81189fdf37b5f5b760d4622cbf --local-dir ./saga-weights`
