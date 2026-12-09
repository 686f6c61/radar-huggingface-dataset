# nikhildb/byteflow-mcp-1b

## Resumen

Byteflow MCP 1B es un modelo de 1.040 millones de parametros especializado en tool calling y function calling sobre el Model Context Protocol (MCP), desarrollado por DifferentByte (India) y publicado por el usuario nikhildb. No es un modelo nuevo entrenado desde cero ni una cuantizacion: parte de Qwen/Qwen3-1.7B y se obtiene mediante poda estructurada de neuronas feed-forward y del vocabulario, seguida de reentrenamiento sobre sesiones MCP grabadas.

El objetivo es demostrar una tesis concreta del autor ("mejores neuronas, no mas parametros"): que un modelo pequeno y especializado puede superar al modelo base en su tarea objetivo, ejecutarse en un portatil y ocupar menos de 1 GB en formato GGUF de 6 bits sin perdida de precision. La relevancia practica esta en el despliegue local de agentes que invocan herramientas, donde el coste por inferencia y la huella de memoria importan mas que el conocimiento general.

Arquitectura transformer decoder-only con la estructura de Qwen3ForCausalLM (28 capas, hidden size 2048, intermediate size 3584, vocabulario 32.768). La ventana de contexto no se especifica en la informacion disponible. El modelo es deliberadamente estrecho: seleccion de herramientas y relleno de argumentos en ingles, sin conservar conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), 28 capas |
| Parametros totales | 1,04 B (1.040 millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors) y GGUF Q6_K; no se publica 4 bits |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 2 GB) y GGUF Q6_K (0,85 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B con hidden size 2048 e intermediate size 3584, y se reduce en dos pasadas. La primera poda el 65 % de las neuronas feed-forward por capa, conservando las que mas contribuyen sobre los datos de la tarea, en precision completa; esto baja de 1,72 B a 1,35 B de parametros. La segunda recorta el vocabulario de 151.936 a 32.768 tokens, eliminando 245 millones de parametros de embedding que la tarea nunca producia, y reduce la anchura interna de 3.993 a 3.584, quedando en 1,04 B. Antes de la poda hubo un entrenamiento de tarea sobre sesiones MCP grabadas.

El proceso completo se ejecuto en un unico MacBook con chip M1 Max usando Apple MLX, sin GPU en la nube. La evaluacion se hace sobre un conjunto de prueba propio de 48 sesiones con coincidencia exacta: 0,273 para Qwen3-1.7B original, 0,415 tras el entrenamiento de tarea, 0,514 tras la poda de feed-forward y 0,519 tras el recorte de vocabulario. En servidores de herramientas no vistos en entrenamiento la precision pasa de 0,21 a 0,47, y en un test publico de tool calling de 0,29 a 0,42. No se documenta uso de RLHF ni DPO.

## Capacidades

- Seleccion de herramientas y relleno de argumentos en formato OpenAI-style tool definitions, sobre el chat template estandar de Qwen3.
- Invocacion de herramientas en un bucle de agente estilo MCP, imitando el comportamiento de un asistente de programacion.
- Generacion de llamadas de funcion con argumentos estructurados en JSON.
- Capacidad multilingue limitada al ingles.
- No incluye modo de razonamiento extendido, vision ni audio.
- Conocimiento general deliberadamente no preservado: no es un modelo de chat generalista.

## Casos de uso

- Agentes locales de escritorio: el modelo cabe en 0,85 GB en Q6_K y puede ejecutarse con llama.cpp u Ollama en un portatil, gestionando la seleccion de herramientas de un asistente personal sin conexion.
- Automatizacion de navegador: dado un objetivo como abrir una URL y extraer el titulo, genera la llamada a `browser_navigate` con el argumento correcto, tal como muestra el ejemplo de la model card.
- Orquestacion de servidores MCP: actua como capa de enrutamiento que decide que herramienta de un conjunto de servidores MCP invocar y con que parametros, funcionando como el "cerebro" de llamadas de un pipeline de agentes.
- Integracion en CI/CD y herramientas de desarrollo: puede incrustarse en asistentes de codigo que necesitan invocar funciones de build, test o despliegue, con bajo coste de inferencia por llamada.
- Despliegue en dispositivos con recursos limitados: routers o sistemas embebidos con poca VRAM/RAM que necesitan function calling y no pueden alojar un modelo de 7 B o superior.
- Evaluacion e investigacion sobre poda: sirve como referencia reproducible de que la poda estructurada con reentrenamiento preserva o mejora la precision en tareas estrechas, util para estudiar tecnicas de compresion.
- Prototipado rapido de agentes: al ser compatible con el template de Qwen3 y con endpoints, permite validar flujos de tool calling antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Datos de la model card, medidos como coincidencia exacta sobre un conjunto propio de 48 sesiones MCP y sobre servidores no vistos:

| Etapa / modelo | Parametros | Coincidencia exacta (48 sesiones) | Servidores no vistos |
|---|---|---|---|
| Qwen3-1.7B original | 1,72 B | 0,273 | 0,21 |
| Tras entrenamiento de tarea | 1,72 B | 0,415 | no disponible |
| Tras poda feed-forward al 65 % | 1,35 B | 0,514 | no disponible |
| Byteflow MCP 1B (final) | 1,04 B | 0,519 | 0,47 |
| Byteflow MCP 1B en Q6_K | 1,04 B | 0,519 | no disponible |

En un test publico de tool calling la precision sube de 0,29 a 0,42. La cuantizacion Q6_K mantiene la precision completa; la cuantizacion agresiva a 4 bits pierde seis puntos, por lo que no se publica fichero de 4 bits. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 2 GB en bf16 (safetensors) y 0,85 GB en GGUF Q6_K.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer (RTX 3060, RTX 4060, RTX 4090) y en Apple Silicon; el autor lo entreno y ejecuto en un M1 Max.
- Opciones de despliegue: transformers (bf16), llama.cpp (`llama-server -m model-q6_k.gguf --jinja`), Ollama y cualquier runtime compatible con GGUF. La model card indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Byteflow MCP 1B | 1,04 B | no disponible | Tool calling MCP, podado de Qwen3-1.7B | Apache-2.0 | HF (safetensors + GGUF Q6_K) |
| Qwen3-1.7B | 1,72 B | no disponible | Modelo generalista base | Apache-2.0 | HF |
| Qwen3-0.6B | 0,6 B | no disponible | Modelo generalista pequeno | Apache-2.0 | HF |
| Modelos especializados en function calling de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con su modelo base Qwen3-1.7B: Byteflow MCP 1B usa un 40 % menos de parametros y mejora la coincidencia exacta en la tarea de 0,273 a 0,519, a costa de perder conocimiento general. Frente a Qwen3-0.6B, el modelo de Byteflow es mayor pero esta especializado; no hay datos publicados que permitan comparar ambos en tool calling.

## Limitaciones y advertencias

- Entrenado exclusivamente para tool calling MCP en ingles; el conocimiento general se elimino de forma deliberada, por lo que no debe usarse como chatbot generalista.
- La metrica de coincidencia exacta se mide contra sesiones grabadas por el propio autor; estilos de llamada de otros agentes (varias llamadas por turno, sin texto de introduccion) obtienen puntuaciones mas bajas.
- Riesgo de alucinacion en nombres de herramientas o argumentos fuera del conjunto de herramientas visto en entrenamiento; la precision en servidores no vistos es de 0,47, no cercana a 1.
- Sin soporte de 4 bits publicado: el autor reporta perdida de seis puntos, lo que limita el despliegue en entornos con menos de 1 GB disponibles.
- Solo ingles; no se documenta soporte multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un derivado de Qwen3-1.7B y hereda sus condiciones.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.
- No se especifica la longitud de contexto soportada, lo que impide garantizar conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikhildb/byteflow-mcp-1b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Journal de investigacion Byteflow (Study A): https://nikhildb-byteflow-arena.static.hf.space/journal.html
- DifferentByte: https://differentbyte.in
