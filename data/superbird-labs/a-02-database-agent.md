# superbird-labs/a-02-database-agent

## Resumen

A-02 Database Agent es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por superbird-labs dentro de su programa de "unidades de agente" de pequeno tamano. Su proposito concreto es responder preguntas en lenguaje natural sobre una base de datos SQLite (el dataset de ejemplo chinook, una tienda de musica) conduciendo un servidor MCP real: el modelo lista tablas, describe columnas, escribe SQL y devuelve la respuesta, sin haber visto nunca el esquema de antemano.

El modelo resuelve un problema muy especifico del razonamiento agente con modelos pequenos: evitar que el modelo divague, agote turnos o alucine respuestas en lugar de consultar la base de datos. Segun la model card, el entrenamiento con RL eleva la precision en el conjunto retenido de 184 preguntas del 48,4% (base) al 81,5% tras 30 pasos de GRPO, con un coste de entrenamiento de 55 minutos en una sola GPU L40S.

Es relevante ahora porque demuestra que un modelo de 2B parametros puede aprender un comportamiento agente fiable (tool calling multi-paso sobre MCP) con un presupuesto minimo, y porque publica la receta completa, el entorno y la funcion de recompensa bajo licencia Apache-2.0, lo que lo convierte en una plantilla reproducible para adaptar el mismo esquema a bases de datos propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hibrida: 24 capas en ritmo 3:1 (18 capas gated DeltaNet + 6 capas de atencion completa), ancho 2048; adaptador LoRA r16 sobre el modelo base |
| Parametros totales | 2B (modelo base Qwen3.5-2B); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan hasta 8 turnos de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida de 24 capas con un ritmo 3:1: 18 capas de gated DeltaNet, que actuan como memoria rapida en ejecucion, y 6 capas de atencion completa para la "mirada profunda" al contexto, con un ancho de 2048. Sobre este base se entrena un adaptador LoRA de rango 16 mediante GRPO, un algoritmo de aprendizaje por refuerzo que compara grupos de rollouts para optimizar la politica.

El entrenamiento consistio en 30 pasos de GRPO en una sola GPU L40S durante 55 minutos, con una tasa de aprendizaje de 5e-5 con decaimiento coseno hasta una decima parte, 16 preguntas por paso con 8 rollouts cada una y hasta 8 turnos de 512 tokens. La funcion de recompensa otorga 1 punto por la respuesta correcta en cualquier formulacion y 0 en caso contrario, exigiendo cifras exactas al centimo y nombres coincidentes palabra por palabra, de modo que las respuestas con conjeturas o hedging no reciben recompensa. Los datos de entrenamiento proceden del dataset chinook (MIT) servido a traves de mcp-server-sqlite con herramientas de solo lectura (list_tables, describe_table, read_query). La model card documenta ademas dos correcciones de la receta: puntuar la habilidad en lugar del formato de las etiquetas de respuesta, y sustituir una tasa de aprendizaje constante de 1e-4 (que provocaba un exceso de llamadas a herramientas) por la tasa con decaimiento coseno.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de base de datos.
- Tool calling / function calling sobre el protocolo MCP con tres herramientas de solo lectura: list_tables, describe_table y read_query.
- Razonamiento agente multi-paso: encadena hasta varios turnos de llamadas a herramientas hasta formular la consulta SQL y responder (media de 4,7 llamadas por pregunta en la evaluacion externa).
- Descubrimiento dinamico del esquema: no recibe el esquema por adelantado, lo obtiene consultando el servidor MCP.
- Respuestas verificables: cada respuesta se deriva de llamadas a herramientas registrables y reproducibles, no de memoria parametrica.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- Modo de pensamiento desactivado en el uso previsto (enable_thinking=False segun la model card).

## Casos de uso

- Consulta en lenguaje natural sobre bases de datos SQLite: apuntar el modelo a un servidor MCP sobre los datos propios y reformular las preguntas de entrenamiento para obtener un asistente de consultas; el kit esta disenado explicitamente para ese intercambio de base de datos.
- Asistente de analitica auditable: cada respuesta proviene de llamadas a herramientas que se pueden registrar y reproducir, lo que permite trazar el SQL ejecutado y verificar el resultado en entornos de analisis internos.
- Plantilla de RL para agentes: sirve como referencia limpia para observar como GRPO ensena a un modelo pequeno a dejar de explorar y comprometerse con una respuesta, reutilizable para otras tareas de agente.
- Despliegue en dispositivo (on-device): con 2B parametros y adaptador LoRA, es viable en hardware de consumo y en entornos sin conexion, segun la orientacion del autor.
- Automatizacion de informes sobre tiendas o catalogos: responder preguntas de duracion, recuentos o importes sobre un catalogo musical (caso chinook) mediante consultas SQL generadas dinamicamente.
- Integracion en pipelines de agentes con MCP: usar el adaptador como componente de consulta de datos dentro de un sistema mayor que exponga servidores MCP sobre SQLite, Postgres o APIs internas.
- Prototipado rapido de asistentes de datos: dado el bajo coste de entrenamiento (55 minutos en una L40S), permite iterar la recompensa y el conjunto de preguntas para un dominio concreto antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo / checkpoint | Respuesta correcta (184 retenidas) | Sin respuesta |
|---|---|---|
| Base Qwen3.5-2B | 48,4% | 0,0% |
| Paso 10 | 69,0% | 0,0% |
| Paso 20 | 78,8% | 1,1% |
| **Paso 30 (A-02, publicado)** | **81,5%** | 0,5% |
| Paso 40 | 77,7% | 4,9% |

Evaluacion externa (servido fuera del entrenamiento, mismas 184 preguntas): base 52,7% → adaptador 89,1%; 67 respuestas corregidas y 0 rotas; 4,7 llamadas a herramientas por pregunta frente a 5,8; 14 preguntas agotaron turnos frente a 68. Decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2B parametros en bfloat16 el modelo base ocupa del orden de 4 GB de pesos, mas el adaptador LoRA y el contexto.
- GPU recomendadas: el autor entreno en una NVIDIA L40S; para inferencia cabe en GPU de consumo.
- Cabe en GPU de consumo: si, por el tamano de 2B parametros (cualitativa y cuantitativamente, aunque el autor no publica cifras de VRAM).
- Opciones de despliegue: transformers + peft (carga del adaptador sobre Qwen3.5-2B), o el motor surogate con `surogate serve Qwen/Qwen3.5-2B --enable-auto-tool-choice` y el adaptador cargado en tiempo de ejecucion. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A-02 Database Agent | 2B (LoRA sobre Qwen3.5-2B) | no disponible | 81,5% en 184 preguntas retenidas (chinook via MCP) | Apache-2.0 | Hugging Face (superbird-labs/a-02-database-agent) |
| Qwen3.5-2B (base) | 2B | no disponible | 48,4% en la misma prueba (52,7% en evaluacion externa) | Apache-2.0 (segun el base) | Hugging Face (Qwen/Qwen3.5-2B) |
| cetusian/octorig-2b | 2B | no disponible | Publicacion alternativa del mismo modelo, sin datos de rendimiento propios en la informacion disponible | no disponible | Hugging Face (cetusian/octorig-2b) |

No se dispone de datos de benchmarks de otros modelos agentes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy acotado: entrenado sobre una sola base de datos (chinook) y 15 tipos de pregunta; una base nueva requiere nuevas preguntas y reentrenamiento.
- Coincidencia exacta de nombres: un nombre debe coincidir tal como esta almacenado; una ortografia distinta se considera incorrecta.
- Varianza estadistica: una sola ejecucion y una sola semilla; el autor advierte de una variabilidad de pocos puntos porcentuales.
- Riesgo de alucinacion mitigado pero no eliminado: la recompensa penaliza las conjeturas, y en la evaluacion externa el adaptador no rompio ninguna respuesta, pero el modelo puede agotar turnos (0,5% en el checkpoint publicado, 14 preguntas en la evaluacion externa).
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B al redistribuir.
- Caveat de produccion: el modo de pensamiento debe desactivarse (enable_thinking=False) y el bucle de herramientas lo gestiona el integrador, no el modelo.
- No se han publicado cifras de cuantizacion, latencia, throughput ni contexto maximo, lo que limita la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/a-02-database-agent
- Publicacion alternativa: https://huggingface.co/cetusian/octorig-2b
- Demos (ejecuciones reales): https://huggingface.co/spaces/cetusian/model-hangar
- Documentacion y receta completa: https://docs.superbirdlabs.com/models/a-02/
- Ejecucion offline: https://docs.superbirdlabs.com/models/a-02/#run-it
- Todos los modelos de superbird: https://superbirdlabs.com/units
- Modelos personalizados: https://superbirdlabs.com/business
- Dataset chinook: https://github.com/lerocha/chinook-database
- Servidor MCP SQLite: https://pypi.org/project/mcp-server-sqlite/
- Protocolo MCP: https://modelcontextprotocol.io
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit de ejemplo MCP: https://docs.surogate.ai/engine/examples/kits/mcp/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
