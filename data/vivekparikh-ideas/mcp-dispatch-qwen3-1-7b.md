# vivekparikh-ideas/mcp-dispatch-qwen3-1.7b

## Resumen

mcp-dispatch es un ajuste fino de Qwen3-1.7B especializado en enrutamiento de herramientas bajo el protocolo MCP (Model Context Protocol). Desarrollado por vivekparikh-ideas, el modelo recibe una peticion de usuario junto con una lista corta de herramientas candidatas y devuelve exactamente un objeto JSON: una llamada JSON-RPC `tools/call` valida, una indicacion de que ninguna herramienta encaja (`{"tool": null}`) o una peticion de aclaracion cuando falta un argumento obligatorio. No ejecuta herramientas: la decision de invocarlas queda en manos del host.

El modelo parte de los pesos de Qwen/Qwen3-1.7B (1.720.574.976 parametros) y se ha entrenado mediante un adaptador LoRA que se ha fusionado en los pesos finales de 16 bits. El repositorio ocupa 3,5 GB e incluye tambien builds GGUF para Ollama y llama.cpp, ademas del adaptador LoRA por separado. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia practica esta en el nicho: no compite como modelo generalista, sino como despachador ligero y local que resuelve el problema de seleccionar la herramienta correcta y construir la llamada con argumentos validos, una tarea donde los modelos base de su tamano fallan con frecuencia. Segun la model card, supera a Qwen3-4B y Qwen3-8B en su conjunto de pruebas publico y se acerca a Claude Haiku 5.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B), ajuste fino con LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; la model card indica que herramientas y peticion deben caber en unos 1.000 tokens de prompt y usa `num_ctx` de 2048 en el ejemplo de Ollama |
| Tipos de cuantizacion | 16 bits (pesos fusionados), Q8_0, Q4_K_M (GGUF); quants comunitarios de mradermacher |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (Ollama/llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de Qwen3-1.7B, ajustado mediante un adaptador LoRA sobre el que se ha fusionado posteriormente en los pesos de 16 bits. El entrenamiento se realizo en el modo no-thinking de Qwen3, con un unico system prompt fijo y decodificacion greedy. La model card advierte explicitamente que llamar al modelo con un prompt distinto del de entrenamiento degrada los resultados, por lo que se recomienda usar la clase `Dispatcher` del repositorio, que construye el prompt exacto, recorta los esquemas de herramientas para ajustarse al presupuesto y valida cada salida contra el esquema de la herramienta.

El conjunto de datos de ajuste no se detalla en la informacion disponible (numero de tokens ni composicion). Si se publica un conjunto de prueba publico (`vivekparikh-ideas/mcp-dispatch-public-test`, 198 filas) y se mencionan conjuntos de evaluacion de 2.000 filas con herramientas nuevas y 400 filas de peticiones no soportadas. No se documenta si hubo RLHF o DPO; el formato de salida estrictamente estructurado sugiere un entrenamiento supervisado orientado a la tarea.

## Capacidades

- Seleccion de herramienta entre una lista corta (5 o menos) y generacion de una llamada JSON-RPC `tools/call` valida.
- Deteccion de peticiones no soportadas: devuelve `{"tool": null}` cuando ninguna herramienta encaja (chit-chat o peticiones fuera de alcance).
- Deteccion de argumentos obligatorios ausentes: devuelve `{"needs_clarification": {...}}` en lugar de inventar valores.
- Cumplimiento estricto del esquema de la herramienta (validacion posterior en el host).
- No ejecuta herramientas: solo emite la decision y la llamada para que el host la ejecute.
- Capacidades generales heredadas de Qwen3-1.7B (generacion de texto), aunque el modelo esta especializado y su uso previsto es el despacho de herramientas.
- Multilingue: solo ingles declarado.

## Casos de uso

- Enrutamiento de herramientas en asistentes MCP: colocado detras de la busqueda de herramientas del host (por ejemplo, la busqueda MCP de LiteLLM o los transforms de busqueda de FastMCP), recibe las 5 mejores herramientas y la peticion del usuario y devuelve la llamada correcta lista para ejecutar.
- Agentes locales con privacidad: al ejecutarse en local (Ollama o llama.cpp), permite despachar herramientas sin enviar peticiones ni esquemas a servicios externos, util en entornos con datos sensibles.
- Automatizacion de flujos con argumentos criticos: cuando faltan datos obligatorios (por ejemplo, `start_time` en `create_event`), el modelo pide aclaracion en lugar de inventar el valor, lo que evita errores en produccion.
- Filtrado de peticiones fuera de alcance: en un asistente con un catalogo limitado de herramientas, devuelve `{"tool": null}` para peticiones no cubiertas y evita llamadas erroneas.
- Despliegue en hardware modesto: con Q4_K_M (1,1 GB) funciona en portatiles y equipos consumer, con una mediana de 0,62 s por peticion en un Apple M4 de 16 GB.
- Integracion en pipelines de CI/CD o backends de agentes: mediante `Dispatcher.from_pretrained(..., backend="vllm")` se obtiene aproximadamente el doble de velocidad en servidores con GPU.
- Prototipado de servidores MCP: sirve como capa de despacho para validar rapidamente el diseno de un servidor MCP antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

La model card publica exactitud estricta (la salida debe pasar la validacion de esquema y coincidir exactamente con la etiqueta). Los modelos locales se ejecutaron en una NVIDIA L4 en float16 con decodificacion greedy; los alojados, mediante sus APIs nativas de tool calling.

| Modelo | Herramientas nuevas (2.000 filas) | Conjunto publico (198 filas) | Peticiones no soportadas (400 filas) |
|---|---|---|---|
| Qwen3-1.7B (base) | 39,9% | 49,5% | 93,0% |
| mcp-dispatch | 91,7% | 95,0% | 99,3% |
| Qwen3-4B | 66,7% | 73,7% | 51,0% |
| Qwen3-8B | 70,8% | 74,2% | 20,8% |
| Claude Haiku 5.5 | 77,1% | 91,9% | 98,0% |
| Claude Sonnet 5.5 | no ejecutado | 98,0% | no ejecutado |

Rendimiento en Ollama 0.40 sobre Apple M4 (16 GB), decodificacion greedy, una peticion a la vez:

| Fichero | Tamano | Conjunto publico | Misma salida que 16 bits | Mediana por peticion |
|---|---|---|---|---|
| Q8_0 | 1,8 GB | 95,0% | 198 / 198 | 0,86 s |
| Q4_K_M | 1,1 GB | 94,4% | 189 / 198 | 0,62 s |

## Requisitos de hardware

- VRAM estimada: los pesos de 16 bits ocupan aproximadamente 3,4 GB; con Q8_0 unos 1,8 GB y con Q4_K_M unos 1,1 GB. A ello hay que sumar la cache KV para un contexto de aproximadamente 2.048 tokens.
- GPU recomendadas: NVIDIA L4 (configuracion usada en la evaluacion), A100, H100 o RTX 4090 para despliegue con vLLM; cualquier GPU con 4 GB o mas de VRAM para los pesos de 16 bits.
- GPU consumer: cabe comodamente en RTX 3060 (12 GB), RTX 4060, RTX 4090 y en Apple Silicon; con Q4_K_M funciona incluso en equipos con poca memoria.
- Opciones de despliegue: transformers, vLLM (backend `vllm` del Dispatcher, aproximadamente el doble de rapido), Ollama y llama.cpp mediante los builds GGUF, y text-generation-inference (tag `text-generation-inference`).
- Latencia y throughput: mediana de 0,86 s por peticion con Q8_0 y 0,62 s con Q4_K_M en Apple M4; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en despacho (conjunto publico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcp-dispatch (Qwen3-1.7B) | 1,72B | presupuesto de prompt de ~1.000 tokens | 95,0% | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen3-1.7B (base) | 1,72B | contexto nativo de Qwen3 | 49,5% | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4B | contexto nativo de Qwen3 | 73,7% | Apache 2.0 | Hugging Face |
| Claude Haiku 5.5 | no disponible | no disponible | 91,9% | propietaria | API de Anthropic |

La comparacion se limita a la tarea de despacho de herramientas; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta entrenado y declarado para ingles; el rendimiento en otros idiomas no esta documentado.
- No busca en catalogos grandes: necesita que el host le pase una lista corta (5 herramientas o menos) y que herramientas y peticion quepan en unos 1.000 tokens de prompt.
- Depende de un system prompt fijo y del modo no-thinking de Qwen3; llamarlo con otro prompt degrada los resultados.
- No ejecuta herramientas: la validacion y ejecucion recaen en el host, que debe comprobar la salida contra el esquema.
- Los quants comunitarios de mradermacher usan la plantilla de chat por defecto de Qwen3 y deben llamarse a traves del Dispatcher, no con chat plano.
- Riesgo de alucinacion en argumentos: aunque el modelo esta entrenado para pedir aclaracion cuando falta un dato, no se garantiza al 100% (99,3% en peticiones no soportadas, 95,0% en el conjunto publico), por lo que la validacion de esquema en el host es imprescindible.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-1.7B y de los datasets empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b
- Adaptador LoRA: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-lora
- Builds GGUF: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-GGUF
- Conjunto de prueba publico: https://huggingface.co/datasets/vivekparikh-ideas/mcp-dispatch-public-test
- Repositorio de codigo: https://github.com/vivekparikh-ideas/mcp-dispatch
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Quants comunitarios: https://huggingface.co/mradermacher/mcp-dispatch-qwen3-1.7b-GGUF
- Especificacion MCP: https://modelcontextprotocol.io
