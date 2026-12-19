# PrinceAlhassanNasamu/nexus-planner

## Resumen
Nexus planner es un conjunto de adaptadores LoRA y artefactos derivados (LiteRT-LM y GGUF) construidos sobre la familia Qwen3.5 (0.8B, 2B y 4B) por Prince Nasamu Alhassan. Su proposito es actuar como planificador de un agente Android de accesibilidad para personas ciegas o con baja vision: recibe la peticion del usuario, el historial de pasos y el arbol de accesibilidad de la pantalla actual, y responde con una unica llamada a una herramienta de la app, una pregunta al usuario o un rechazo explicito.

El modelo no ejecuta acciones sensibles por si mismo: la confirmacion de envios, llamadas y operaciones monetarias la impone la capa de la aplicacion. Se distribuye como adaptadores LoRA (r=16, alpha=32 sobre todas las capas lineales), ficheros LiteRT-LM int8 para telefono y un GGUF Q8_0 para llama.cpp. Es un artefacto de investigacion experimental, no un producto, con licencia Apache-2.0 y solo ingles.

La relevancia actual radica en su enfoque: un planificador de agente muy pequeno (0.8B-4B) orientado a movil, con tool calling estructurado y entrenamiento sintetico etiquetado por un profesor (Claude Opus) combinado con datos publicos de function calling.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5) con adaptadores LoRA (r=16, alpha=32, todas las capas lineales) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el repo ocupa 17.0 GB e incluye varios runs y formatos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (LiteRT-LM) y Q8_0 (GGUF llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA), .litertlm (LiteRT-LM), GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5 en tres tamanos (0.8B, 2B y 4B) y se afina mediante LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales. Los adaptadores se fusionan con la base para producir ficheros LiteRT-LM int8 para ejecucion en telefono y un GGUF Q8_0 para llama.cpp. Ademas, el repositorio incluye un modelo propio de 22M parametros entrenado desde cero (family-w20-22m) cuya tarea es seleccionar el elemento a pulsar, con ficheros para el motor propio y para llama.cpp.

Los datos de entrenamiento son tareas sinteticas de telefono etiquetadas por un modelo profesor (Claude Opus), complementadas con datos publicos de tool calling: xLAM function-calling-60k (Salesforce, CC BY 4.0) y Mobile Actions de Google (CC BY 4.0). A partir de la version v8 se incorporan pantallas y pulsaciones reales del split de entrenamiento de AndroidControl (Google, Apache-2.0). Las tareas de benchmark se excluyen por coincidencia exacta de formulacion. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades
- Generacion de una unica llamada a herramienta (tool calling / function calling) a partir de la peticion del usuario, el historial y el arbol de accesibilidad de la pantalla.
- Planificacion de agente de un solo paso: elegir accion, pedir aclaracion al usuario o declarar que no puede actuar.
- Interpretacion de listas numeradas de elementos de accesibilidad (arbol de accesibilidad Android).
- Soporte de razonamiento multi-paso limitado a traves del historial de pasos previos.
- Ejecucion en dispositivo via LiteRT-LM (Android) y llama.cpp (GGUF).
- Capacidad multilingue: solo ingles.
- No incluye vision, audio ni modo de pensamiento explicito.

## Casos de uso
- Asistente de accesibilidad en Android: el modelo recibe el arbol de accesibilidad de la pantalla activa y devuelve una unica accion sobre un elemento concreto, permitiendo a usuarios ciegos o con baja vision operar aplicaciones mediante instrucciones en lenguaje natural.
- Automatizacion de tareas cotidianas en movil: planificador de acciones como abrir una app, rellenar un campo o navegar menus, con la app imponiendo confirmacion en operaciones sensibles.
- Investigacion en agentes pequenos en dispositivo: banco de pruebas para estudiar tool calling con modelos de 0.8B-4B y cuantizacion int8/Q8_0 en telefono.
- Evaluacion de destilacion sintetica: comparar adaptadores LoRA entrenados con etiquetas de un profesor (Claude Opus) frente a datos publicos de function calling.
- Integracion en pipelines de agentes moviles: el planificador puede incrustarse en un bucle de control donde el entorno (la app) valida y ejecuta cada accion.
- Seleccion de elemento a pulsar: el modelo auxiliar de 22M parametros (family-w20-22m) puede usarse como componente ligero para elegir el objetivo de un toque en pantallas densas.
- Prototipado de interfaces conversacionales accesibles: generar respuestas de aclaracion o rechazo cuando la peticion es ambigua o no ejecutable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada; el repo ocupa 17.0 GB e incluye multiples runs y formatos, por lo que no debe inferirse el tamano de pesos a partir de ese dato.
- GPU recomendadas: no disponible.
- Ejecucion en consumer GPU: no confirmada; los formatos int8 (LiteRT-LM) y Q8_0 (GGUF) estan pensados para telefono y CPU/GPU de gama baja, pero no se aportan cifras.
- Opciones de despliegue: LiteRT-LM (Android), llama.cpp (GGUF Q8_0), adaptadores LoRA sobre Qwen3.5 via safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus planner (Qwen3.5 + LoRA) | No disponible (base 0.8B/2B/4B) | No disponible | Planificador de agente Android accesible, tool calling | Apache-2.0 | Hugging Face (adaptadores, LiteRT-LM, GGUF) |
| Qwen3.5-0.8B / 2B / 4B (base) | 0.8B / 2B / 4B | No disponible | LLM generalista | No disponible en la informacion | Hugging Face |
| xLAM function-calling-60k (dataset) | No aplica (dataset) | No aplica | Datos de function calling | CC BY 4.0 | Publico |
| Mobile Actions (dataset) | No aplica (dataset) | No aplica | Datos de acciones moviles | CC BY 4.0 | Publico |

## Limitaciones y advertencias
- Artefacto de investigacion experimental, no un producto; no debe usarse para actuar sobre dinero, borrado o mensajes sin la capa de confirmacion de la aplicacion.
- Solo soporta ingles.
- Entrenado principalmente con datos sinteticos etiquetados por un profesor, lo que puede introducir sesgos y errores sistematicos del profesor.
- Riesgo de alucinacion en la seleccion de elementos o herramientas cuando el arbol de accesibilidad es ambiguo o incompleto.
- Longitud de contexto no documentada; el rendimiento con historiales largos no esta caracterizado.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para estimar VRAM.
- Licencia Apache-2.0 permite uso comercial, pero el caracter experimental y la dependencia de la capa de confirmacion de la app limitan su uso directo en produccion.
- El modelo base Qwen3.5 y sus condiciones deben verificarse por separado antes de un despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/PrinceAlhassanNasamu/nexus-planner
- Codigo de la app Nexus: https://github.com/NasamuAlhassan/Nexus
- Autor: https://prince-alhassan.vercel.app/
- Dataset xLAM function-calling-60k (Salesforce, CC BY 4.0)
- Dataset Mobile Actions (Google, CC BY 4.0)
- Dataset AndroidControl (Google, Apache-2.0)
