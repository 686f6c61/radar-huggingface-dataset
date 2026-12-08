# vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-GGUF

## Resumen

mcp-dispatch-qwen3-1.7b-GGUF es la distribucion en formato GGUF del modelo mcp-dispatch, un ajuste fino de Qwen/Qwen3-1.7B desarrollado por Vivek Parikh. Su proposito es muy concreto: recibir una peticion de usuario junto con una lista corta de herramientas MCP (Model Context Protocol) y devolver un unico objeto JSON que puede ser una llamada JSON-RPC `tools/call`, una solicitud de argumento faltante o una decision explicita de "no tool". No es un modelo conversacional generalista, sino un enrutador de herramientas especializado.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B, con 1.720.574.976 parametros reales y una ventana de contexto operativa de 1.024 tokens segun la model card. Esta restriccion de contexto es deliberada: el modelo esta entrenado para operar con esquemas de herramientas recortados y un presupuesto de prompt acotado, lo que lo hace adecuado para despliegues de baja latencia en entornos locales.

La relevancia actual del modelo radica en su enfoque: en lugar de competir en capacidades generales, resuelve una tarea de dispatch de herramientas MCP con un modelo de 1,7B parametros que cabe en un portatil. La version GGUF incluye una plantilla de chat propia que reproduce exactamente el prompt de entrenamiento (system prompt fijo, modo no-thinking de Qwen3 y solo el ultimo mensaje del usuario), lo que permite usarlo directamente con `ollama run` o `llama-server --jinja` sin ingenieria de prompt adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (presupuesto de prompt segun model card); `num_ctx` recomendado de 2.048 en Ollama |
| Tipos de cuantizacion | Q8_0 (1,8 GB) y Q4_K_M (1,1 GB); convertido desde bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y runtimes compatibles) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de la familia Qwen3. El ajuste fino mcp-dispatch se ha realizado para una tarea de clasificacion y generacion estructurada: dado un conjunto de esquemas de herramientas en formato `tools/list` de MCP y una peticion en lenguaje natural, producir un unico objeto JSON-RPC valido. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion se remite a la card del modelo base no cuantizado.

La innovacion tecnica principal de esta distribucion GGUF es la plantilla de chat embebida, que replica el formato exacto de entrenamiento: system prompt fijo, modo no-thinking de Qwen3 y unicamente el ultimo mensaje del usuario. Esto evita que las llamadas de chat estandar introduzcan desviaciones respecto al prompt visto durante el ajuste. Ademas, el repositorio incluye un fichero `params` que fija decodificacion greedy (temperatura 0) para Ollama y un `Modelfile` equivalente para `ollama create`. La herramienta `Dispatcher` del repositorio GitHub recorta los esquemas de herramientas como en entrenamiento, mantiene el prompt dentro del presupuesto de 1.024 tokens y valida cada salida contra los esquemas de las herramientas antes de devolverla.

## Capacidades

- Dispatch de herramientas MCP: dado un conjunto de herramientas y una peticion, devuelve un objeto JSON-RPC `tools/call` con nombre y argumentos.
- Solicitud de argumento faltante: si la peticion no contiene un parametro requerido, pide el dato que falta en lugar de inventarlo.
- Decision de "no tool": identifica cuando ninguna herramienta del listado es adecuada para la peticion.
- Salida JSON estructurada y validable contra esquemas `inputSchema` de MCP.
- Modo no-thinking de Qwen3 (sin etiquetas think en la plantilla embebida).
- Soporte de function calling y tool calling mediante JSON-RPC.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No incluye vision, audio ni generacion de texto libre como caso de uso previsto.

## Casos de uso

- Enrutamiento de herramientas en agentes MCP: el modelo recibe el catalogo de herramientas expuestas por un servidor MCP y la peticion del usuario, y selecciona la herramienta correcta con sus argumentos. Es su caso de uso central y para el que fue entrenado.
- Asistentes locales de escritorio: con Q8_0 (1,8 GB) y 0,85 s de mediana por peticion en un Apple M4 de 16 GB, se puede integrar en un asistente de escritorio que resuelva llamadas a herramientas sin enviar datos a la nube.
- Automatizacion de flujos con validacion estricta: combinado con el `Dispatcher`, cada salida se valida contra el `inputSchema` de la herramienta antes de ejecutarse, lo que reduce errores en pipelines de automatizacion.
- Clasificacion de intenciones con herramientas: cuando el usuario pide algo que no corresponde a ninguna herramienta disponible, el modelo responde "no tool" y permite derivar la peticion a un LLM mayor o a un humano.
- Recogida de parametros en conversaciones multi-turno: el modelo puede pedir el argumento que falta (por ejemplo, la ciudad en una consulta meteorologica) y completar la llamada en el siguiente turno.
- Despliegue en entornos con recursos limitados: con Q4_K_M (1,1 GB) y 0,57 s de mediana por peticion, cabe en portatiles y dispositivos de borde donde un modelo mayor no es viable.
- Servicio de dispatch de baja latencia: con `llama-server --jinja` o la API de Ollama, se puede exponer como microservicio interno que resuelve el enrutamiento de herramientas en menos de un segundo por peticion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test publico (198 peticiones), con Ollama 0.40 en un Apple M4 de 16 GB y decodificacion greedy:

| Modelo | Tamano | Test publico | Salidas identicas al 16-bit | Mediana por peticion |
|---|---|---|---|---|
| Q8_0 | 1,8 GB | 95,0% | 198 / 198 | 0,85 s |
| Q4_K_M | 1,1 GB | 94,4% | 189 / 198 | 0,57 s |
| 16-bit (referencia) | no disponible | 95,0% | no aplica | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para Q8_0 y 1,2 GB para Q4_K_M, incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: Ollama (`ollama pull hf.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-GGUF:Q8_0`), llama.cpp (`llama-server -m ... --jinja -c 2048`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI para esta distribucion.
- Latencia y throughput: 0,85 s de mediana por peticion con Q8_0 y 0,57 s con Q4_K_M en un Apple M4 de 16 GB, una peticion a la vez. El throughput en lote no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| mcp-dispatch-qwen3-1.7b-GGUF | 1,72B | 1.024 tokens | Dispatch de herramientas MCP | Apache-2.0 | GGUF |
| Qwen/Qwen3-1.7B (base) | 1,72B | mayor (no detallado en la informacion) | LLM generalista con tool calling | Apache-2.0 | safetensors, GGUF |
| Quants de mradermacher del mismo modelo | 1,72B | 1.024 tokens | Dispatch de herramientas MCP | Apache-2.0 | GGUF (plantilla Qwen3 por defecto) |

La diferencia frente al Qwen3-1.7B base es el ajuste fino especifico para dispatch de herramientas y la plantilla de chat embebida. Frente a los quants de mradermacher, la diferencia es que estos ultimos usan la plantilla de chat por defecto de Qwen3 y deben llamarse en modo raw con el `Dispatcher`. No se dispone de datos de benchmarks comparativos con otros modelos de dispatch de herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no esta pensado para generacion de texto libre, razonamiento general ni conversacion abierta; su uso fuera del dispatch de herramientas producira resultados pobres.
- Solo ingles: la model card declara unicamente el idioma en; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Contexto limitado: el presupuesto de prompt es de 1.024 tokens, por lo que catalogos de herramientas grandes deben recortarse con el `Dispatcher` para no excederlo.
- Dependencia del formato de prompt: usar una plantilla de chat distinta a la embebida degrada la calidad; los quants de terceros requieren modo raw.
- Riesgo de alucinacion de argumentos: aunque el modelo esta entrenado para pedir argumentos faltantes, la validacion contra `inputSchema` con el `Dispatcher` es recomendable en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-1.7B hereda los sesgos del modelo base, no detallados aqui.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de copyright (Copyright 2026 Vivek Parikh) y el del modelo base Qwen.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y con poca validacion externa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-GGUF
- Modelo base no cuantizado: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b
- Conjunto de test publico: https://huggingface.co/datasets/vivekparikh-ideas/mcp-dispatch-public-test
- Repositorio del Dispatcher: https://github.com/vivekparikh-ideas/mcp-dispatch
- Quants de la comunidad (mradermacher): https://huggingface.co/mradermacher/mcp-dispatch-qwen3-1.7b-GGUF
- Modelo base original Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
