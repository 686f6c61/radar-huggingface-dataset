# totemlayer/totem-router-8b

## Resumen

Totem Router 8B es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario totemlayer y publicado bajo licencia Apache 2.0. Su funcion no es generar texto, sino actuar como clasificador de enrutamiento: recibe una tarea y un listado de agentes candidatos (con sus capacidades y el contexto compartido al que tienen acceso) y devuelve el identificador del agente mas adecuado, o bien indica que ningun agente encaja para derivar la tarea a una persona. El adaptador se publica junto con el paquete Python `totem_router`, que encapsula el formato exacto de prompt y la lectura de los scores de tokens concretos que requiere el modelo.

La relevancia del modelo reside en su enfoque de una sola pasada forward: frente a soluciones de orquestacion multiagente basadas en un LLM generativo que razona en varios turnos, este adaptador produce una decision determinista y acotada al conjunto de agentes proporcionado, lo que elimina la posibilidad de que el modelo invente un agente inexistente y reduce la latencia. El autor reporta 464 de 466 decisiones correctas sobre un benchmark interno de 233 peticiones en 20 escenarios de empresa, con cero cambios de respuesta al invertir el orden del listado de agentes.

El modelo esta orientado exclusivamente al idioma ingles y a tareas de clasificacion de texto (pipeline `text-classification`). El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA y no con los pesos completos de un modelo de 8.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, alpha 64, dropout 0,05) sobre transformer decoder Qwen3-8B |
| Parametros totales | Adaptador LoRA sobre modelo base de 8B (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el autor reporta inferencia en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B en la revision `b968826d9c46dd6066d109eabc6255188de91218`, con LoRA de rango 32 (alpha 64, dropout 0,05) insertado en todas las proyecciones de atencion y MLP. El modelo no genera texto libre: el paquete `totem_router` construye un prompt con formato exacto y el modelo lee los scores de tokens especificos para seleccionar un agente del listado o la opcion "none fits". Esto garantiza que la salida siempre pertenezca al conjunto de candidatos proporcionado y que el orden del listado no altere la decision.

El entrenamiento utilizo 11.897 peticiones de enrutamiento, con 2 epocas y una tasa de aprendizaje de 1,5e-4, completandose en aproximadamente 33 minutos sobre una unica RTX PRO 6000. La funcion de perdida maximiza la probabilidad total de cada respuesta aceptable, en lugar de entrenar contra una unica respuesta canonica. El autor declara que la resistencia a instrucciones ocultas en el texto de la tarea se entreno de forma implicita, pero no se valido con pruebas adversariales. El SHA-256 de `adapter_model.safetensors` es `d1d89b917de9099af00fbd891b2775bb76e9606a4bc000ca32bffc4fc7d2dfae`.

## Capacidades

- Enrutamiento de tareas a agentes: selecciona un agente de un listado de candidatos a partir de la tarea y de las capacidades declaradas de cada agente.
- Deteccion de "ningun agente encaja": devuelve `None` para derivar la tarea a una persona cuando ningun candidato es adecuado.
- Invariancia al orden del listado: la respuesta no cambia al reordenar los agentes candidatos (0 cambios en 466 decisiones segun el autor).
- Restriccion de salida al conjunto de candidatos: al no generar texto, no puede nombrar agentes que no esten en el listado.
- Soporte de contexto compartido por agente: cada candidato puede declarar `sharedContext` (registros, sistemas o regiones accesibles).
- Diferenciacion por tipo de tarea: el parametro `kind` distingue entre "orchestrator" (planificar y coordinar) y "specialist" (ejecutar el trabajo).
- Clasificacion de texto en ingles (pipeline `text-classification`).
- No soporta tool calling generativo, generacion de texto, vision, audio ni razonamiento multi-paso por si mismo: su funcion es exclusivamente la decision de enrutamiento.

## Casos de uso

- Enrutamiento de tickets en atencion al cliente: dado un mensaje de usuario y un listado de equipos o agentes (facturacion, identidad, soporte tecnico), el modelo devuelve el agente adecuado o deriva a un humano. Es adecuado por su latencia baja (90 ms con 5 agentes en una A10G en bf16) y por la garantia de no inventar agentes.
- Orquestacion de sistemas multiagente: en pipelines donde varios agentes especializados conviven, el router decide en una sola pasada forward que agente debe recibir cada subtarea, sin coste de generacion de texto.
- Triaje de solicitudes con contexto de datos: cuando los agentes tienen acceso a distintos sistemas o regiones (`sharedContext`), el router puede discriminar segun los permisos declarados, por ejemplo enviar una solicitud de facturas a un agente con acceso a "Invoices 2024-2025".
- Derivacion a revision humana: en flujos donde una decision automatica erronea tiene coste alto, la opcion "none fits" permite escalar a una persona cuando ningun agente cubre la tarea.
- Enrutamiento de tareas de planificacion frente a ejecucion: el parametro `kind` permite separar tareas que requieren un coordinador ("orchestrator") de tareas que requieren un ejecutor ("specialist"), util en arquitecturas jerarquicas de agentes.
- Servicio HTTP de enrutamiento: el repositorio incluye un servidor HTTP, lo que permite desplegar el router como microservicio interno que recibe tareas y listados de agentes y devuelve el identificador seleccionado.
- Evaluacion y monitorizacion de rosters de agentes: al ser determinista y acotado, el router sirve como componente estable para medir la cobertura de un conjunto de agentes sobre un flujo de tareas real.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 233 peticiones reservadas en 20 escenarios de empresa, cada una evaluada en dos ordenes opuestos del listado (466 decisiones en total), comparadas con una clave de respuestas incluida:

| Modelo | Correctas | Agente erroneo | Dijo "none fits" habiendo agente | Respuesta cambio al reordenar |
|---|---:|---:|---:|---:|
| Totem Router 8B | 464/466 | 0 | 2 | 0 |
| Claude Opus 5.5 | 464/466 | 1 | 1 | 3 |
| Claude Sonnet 5.5 | 463/466 | 3 | 0 | 4 |
| Claude Haiku 5.5 | 427/466 | 37 | 2 | 17 |

Latencia mediana en una A10G en bf16, segun el autor:

| Numero de agentes en el listado | Latencia mediana |
|---|---:|
| 5 | 90 ms |
| 12 | 149 ms |
| 32 | 285 ms |
| 64 | 469 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM generativo de proposito general.

## Requisitos de hardware

- VRAM estimada: el adaptador se carga junto con Qwen3-8B; en bf16 el modelo base requiere del orden de 16 GB de VRAM, mas el adaptador LoRA (repositorio de 0,3 GB). Las cifras exactas de VRAM no estan disponibles en la informacion proporcionada.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA A10G (24 GB) en bf16; el entrenamiento se realizo en una RTX PRO 6000.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la informacion disponible; un modelo de 8B en bf16 requiere al menos 16 GB de VRAM, por lo que encajaria en tarjetas con 24 GB o mas, pero no hay validacion publicada.
- Opciones de despliegue: el autor proporciona el paquete `totem_router` (Python) y un servidor HTTP en el repositorio de GitHub. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia mediana de 90 ms con 5 agentes, 149 ms con 12, 285 ms con 32 y 469 ms con 64 en una A10G en bf16. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enrutamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Totem Router 8B | Adaptador LoRA sobre Qwen3-8B | 8B (base) | No disponible | 464/466 en benchmark interno | Apache 2.0 | Hugging Face + GitHub |
| Claude Opus 5.5 | LLM propietario | No disponible | No disponible | 464/466 en el mismo benchmark | Propietaria | API de Anthropic |
| Claude Sonnet 5.5 | LLM propietario | No disponible | No disponible | 463/466 en el mismo benchmark | Propietaria | API de Anthropic |
| Claude Haiku 5.5 | LLM propietario | No disponible | No disponible | 427/466 en el mismo benchmark | Propietaria | API de Anthropic |

La comparativa se limita a los modelos incluidos por el autor en su evaluacion; no se dispone de datos de otros routers open source comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados del benchmark describen el rendimiento en el benchmark interno en ingles incluido por el autor; no hay validacion externa independiente.
- Los listados de mas de 36 agentes solo se midieron para velocidad, no para precision.
- Una sola decision por llamada: el modelo no planifica ni ejecuta el trabajo, solo selecciona.
- La resistencia a instrucciones ocultas en el texto de la tarea se entreno pero no se valido con pruebas adversariales; existe riesgo de manipulacion del enrutamiento mediante prompt injection.
- Soporte exclusivo de ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion acotado por diseno (no genera texto y solo puede devolver un identificador del listado o `None`), pero la seleccion puede ser incorrecta si las capacidades declaradas de los agentes son ambiguas o incompletas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tambien es Apache 2.0 y debe respetarse su aviso NOTICE.
- El adaptador depende de una revision concreta del modelo base (`b968826d9c46dd6066d109eabc6255188de91218`) y de un formato de prompt exacto; usarlo fuera del paquete `totem_router` puede producir resultados incorrectos.
- No se dispone de informacion sobre sesgos especificos ni sobre cuantizaciones validadas para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/totemlayer/totem-router-8b
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub (codigo, servidor HTTP, evaluacion y entrenamiento): https://github.com/brandontautuan/totem-router
