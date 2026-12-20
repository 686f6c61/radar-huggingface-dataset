# OSMIA/OSM-IA-Dexter-1-0.8B

## Resumen

OSM-IA-Dexter-1-0.8B es un modelo Vision-Language-Action (VLA) de 0,8B parametros orientado a "computer use": recibe una instruccion corta en lenguaje natural (por ejemplo, `Click the "Apply" button`) y percibe la pantalla como flujo de video para ejecutar clics, arrastres, scrolls y otros gestos del raton controlando directamente el cursor. El modelo lo desarrollo Steelman Labs bajo el nombre Dexter-1 0.8B y esta ficha corresponde a un re-upload del repositorio original por parte de OSMIA, publicado con licencia Apache 2.0.

Se trata de un fine-tune de Hcompany/Holo-3.1-0.8B, un backbone VLM construido sobre Qwen 3.5 0.8B. Su papel principal es actuar como "manipulador" de bajo nivel para un planificador LLM: el planificador decide que hacer a alto nivel y Dexter-1 se encarga de la ejecucion precisa del raton. Es relevante porque demuestra que un modelo sub-1000M puede igualar o superar a agentes de navegador basados en modelos frontera en tareas de interaccion GUI, con un coste de inferencia muy inferior y ejecucion local.

La arquitectura es un VLM unico que procesa en un solo forward pass la instruccion, el frame actual y otro de 200 ms antes, un recorte ampliado alrededor del cursor, los ultimos 2 segundos de estados del raton y 4 tokens aprendidos; a partir de ahi un clasificador emite el estado de la tarea y dos cabezas predicen la posicion objetivo y el tipo de gesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLM backbone + clasificador de estado + dos cabezas de accion) |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada multimodal por paso: instruccion + 2 frames + crop + 2 s de estados de raton + 4 tokens aprendidos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Hcompany/Holo-3.1-0.8B (a su vez sobre Qwen 3.5 0.8B) |
| Pipeline | robotics |
| Tamano del repositorio | 4,4 GB |
| Fecha de publicacion | 2026-12-10 (original); re-upload 2026-12-20 |

## Arquitectura y entrenamiento

El modelo sigue un diseno de VLA orientado a control de cursor. En cada paso lee una secuencia multimodal unica compuesta por la instruccion textual, el frame de pantalla mas reciente junto a otro tomado 200 ms antes, un recorte con zoom alrededor del cursor, los ultimos 2 segundos de estados del raton y 4 tokens aprendidos. Un backbone VLM procesa toda la secuencia en un solo forward pass. Sobre esa representacion, un clasificador determina el estado de la tarea (en progreso, completada o imposible) y dos cabezas predicen la siguiente accion del cursor: una regresiona la posicion objetivo y la otra clasifica el tipo de gesto entre move, hold, click, double click, right click, scroll up y scroll down.

El servidor convierte cada prediccion en 4 estados de raton separados 33 ms, generando una nueva prediccion aproximadamente cada 133 ms (o tan rapido como permitan la red y la GPU). El modelo esta pensado para operar como manipulador de un planificador LLM, aunque puede usarse de forma autonoma. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Percepcion visual de la pantalla como flujo de video, con memoria corta de 200 ms entre frames.
- Ejecucion de acciones de raton de bajo nivel: move, hold, click, double click, right click, scroll up y scroll down.
- Prediccion de la posicion objetivo del cursor y del tipo de gesto en cada paso.
- Clasificacion del estado de la tarea: en progreso, completada o imposible.
- Uso como manipulador subordinado a un planificador LLM (patron planner + executor).
- Control de cursor sobre GUI y navegador (computer use, browser use, GUI agents).
- Seguimiento de instrucciones cortas en ingles.
- Integracion mediante servidor WebSocket y un MCP incluido en el repositorio de codigo.

## Casos de uso

- Automatizacion de tareas de navegador: el modelo ejecuta clics y scrolls guiados por un planificador LLM para rellenar formularios, navegar por menus o completar flujos de compra, con una tasa de exito del 98,9% en ComponentBench cuando se combina con un planificador.
- Agentes de escritorio para RPA: sustituye scripts fragiles basados en selectores por un controlador visual que interpreta la pantalla y actua sobre el cursor, reduciendo el mantenimiento ante cambios de UI.
- Testing de interfaces GUI: un planificador genera casos de prueba y Dexter-1 los ejecuta fisicamente sobre la aplicacion, permitiendo validar flujos de usuario de extremo a extremo.
- Asistencia a personas con movilidad reducida: el modelo traduce instrucciones verbales o textuales en movimientos precisos del raton, actuando como capa de accesibilidad sobre sistemas operativos convencionales.
- Automatizacion de tareas administrativas repetitivas: procesar bandejas de entrada, descargar documentos o actualizar registros en aplicaciones de escritorio sin API, donde el modelo actua como operador visual.
- Orquestacion multi-agente: Dexter-1 se integra como herramienta MCP dentro de un agente mayor que delega en el las acciones fisicas de raton, manteniendo el razonamiento de alto nivel en el planificador.
- Ejecucion local en estaciones de trabajo: al ser un modelo de 0,8B, puede desplegarse en una GPU consumer (clase RTX 4090) y operar sin enviar capturas de pantalla a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en HardBench, comparados con el leaderboard de Stagehand del 2026-11-18 (el coste es el precio de lista de tokens del planificador; no incluye el tiempo de GPU de Dexter-1):

| Puesto | Harness | Modelo | Precision | Coste por tarea | Tiempo medio por tarea |
|---|---|---|---|---|---|
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92,1% | 0,80 USD | 120 s |
| 2 | Claude Code | claude-fable-5-2 | 92,0% | 1,24 USD | 378 s |
| 7 | Codex | gpt-6.2-sol | 87,0% | 0,39 USD | 267 s |
| 14 | Codex | gpt-6.1-terra | 79,0% | 0,12 USD | 312 s |

Resultados en ComponentBench, comparados con los publicados en componentbench.com/results:

| Puesto | Harness | Modelo | Tasa de exito | Tiempo medio por tarea |
|---|---|---|---|---|
| - | Baseline humano | - | 100% | 4,8 s |
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98,9% | 9,1 s |
| 2 | Browser-Use | gemini-3-flash | 95,2% | 46,2 s |

Ambos resultados se obtuvieron con el harness de Steelman Labs, donde gpt-6.2-sol en modo high actua como planificador y Dexter-1 ejecuta el trabajo de raton. No se han publicado resultados de benchmarks en solitario (sin planificador).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,8B parametros en safetensors el peso ronda los 1,6 GB en fp16, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: el autor indica una GPU de clase RTX 4090 para ejecucion en tiempo real; no se especifican A100 ni H100.
- Ejecucion en Apple silicon: el autor advierte de que cada paso tarda 700 ms o mas, lo que degrada la calidad y provoca fallos en algunos gestos.
- Opciones de despliegue: servidor y cliente propios del repositorio Steelman-Labs/dexter sobre WebSocket (`ws://<host>:8765/ws`), con MCP incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una nueva prediccion aproximadamente cada 133 ms en GPU; cada prediccion se traduce en 4 estados de raton separados 33 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1 0.8B (OSM-IA-Dexter-1-0.8B) | 0,8B | no disponible | HardBench 92,1%; ComponentBench 98,9% (con planificador gpt-6.2-sol) | Apache 2.0 | Hugging Face + repo GitHub |
| claude-fable-5-2 (via Claude Code) | no disponible | no disponible | HardBench 92,0% | propietaria | API comercial |
| gpt-6.2-sol (via Codex) | no disponible | no disponible | HardBench 87,0% | propietaria | API comercial |
| gemini-3-flash (via Browser-Use) | no disponible | no disponible | ComponentBench 95,2% | propietaria | API comercial |

La comparativa publicada por el autor no incluye modelos de la misma categoria (VLA de computer use) en solitario; solo compara harness completos donde Dexter-1 actua como manipulador. No hay datos disponibles sobre alternativas open source equivalentes.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- La calidad depende criticamente de la latencia: en Apple silicon (700 ms o mas por paso) el autor reconoce que la calidad se degrada y algunos gestos fallan.
- El modelo esta disenado para trabajar bajo un planificador LLM; su rendimiento en solitario no esta documentado con benchmarks.
- Riesgo de alucinacion no evaluado de forma especifica; el clasificador puede emitir "impossible" cuando la tarea si es viable o "done" de forma prematura.
- El coste reportado en HardBench excluye el tiempo de GPU de Dexter-1, por lo que la comparacion economica con APIs comerciales no es directa.
- Ventana de memoria corta (200 ms entre frames y 2 s de estados de raton): tareas que requieran contexto visual o de interaccion mas largo pueden degradar el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Hcompany/Holo-3.1-0.8B por si impone condiciones adicionales.
- Es un re-upload de OSMIA del repositorio original de Steelman Labs; para soporte y actualizaciones conviene consultar el repositorio original.
- El modelo no tiene descargas ni likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/OSMIA/OSM-IA-Dexter-1-0.8B
- Repositorio original: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Codigo (servidor, cliente y MCP): https://github.com/Steelman-Labs/dexter
- Blog de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Web de Steelman Labs: https://steelmanlabs.com
- Leaderboard Stagehand: https://www.stagehand.dev/evals
- Resultados ComponentBench: https://componentbench.com/results
- Discord: https://discord.gg/hKrYsatX9X
