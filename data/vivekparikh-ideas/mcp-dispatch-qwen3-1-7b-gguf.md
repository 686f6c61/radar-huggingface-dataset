# vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-GGUF

## Resumen

mcp-dispatch-qwen3-1.7b-GGUF es la distribucion en formato GGUF del modelo mcp-dispatch-qwen3-1.7b, un ajuste fino de Qwen3-1.7B desarrollado por Vivek Parikh (vivekparikh-ideas) y especializado en el despacho de llamadas a herramientas bajo el protocolo MCP (Model Context Protocol). El modelo recibe una peticion del usuario junto con una lista corta de herramientas candidatas en formato `tools/list` de MCP y devuelve un unico objeto JSON: o bien una llamada JSON-RPC `tools/call`, o bien una peticion de argumento faltante, o bien la decision de no invocar ninguna herramienta.

La relevancia de este lanzamiento esta en su especializacion extrema y su tamano reducido: con 1.720.574.976 parametros (1,7 mil millones) y un presupuesto de contexto de 1.024 tokens para el prompt de despacho, esta pensado para ejecutarse en local sobre hardware modesto (el autor reporta pruebas en un Apple M4 con 16 GB) y para integrarse como capa de enrutamiento determinista entre un agente y un catalogo de herramientas MCP.

El repositorio incluye cuantizaciones Q8_0 y Q4_K_M, plantilla de chat propia que fija el modo no-thinking de Qwen3 y un prompt de sistema fijo, ademas de archivos `params` y `Modelfile` para forzar decodificacion greedy en Ollama. La licencia es Apache-2.0, heredada del modelo base Qwen/Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de presupuesto de prompt para el despacho; ventana nativa del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (publicadas); Q8_0 de mradermacher equivalente en pesos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido desde safetensors bf16 con llama.cpp v1.1.1) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esa informacion se remite a la ficha del modelo base no cuantizado (vivekparikh-ideas/mcp-dispatch-qwen3-1.7b). Lo que si se documenta es el formato de prompt de entrenamiento: un prompt de sistema fijo, el modo no-thinking de Qwen3 y unicamente el ultimo mensaje del usuario, que contiene las herramientas candidatas en formato MCP `tools/list` (un objeto JSON por linea) seguidas de la peticion del usuario dentro de etiquetas `tools` y `request`.

La innovacion tecnica principal no esta en la arquitectura sino en el contrato de salida y en el pipeline de despliegue. El modelo emite exclusivamente JSON valido segun un esquema restringido (llamada `tools/call`, solicitud de argumento o "no tool"), lo que lo hace adecuado para validacion estricta contra los esquemas de las herramientas. La conversion a GGUF se realizo con llama.cpp v1.1.1 en bf16 y posterior cuantizacion. El repositorio incluye una plantilla de chat propia que evita el modo thinking por defecto de Qwen3, un detalle critico porque las cuantizaciones de la comunidad (mradermacher) conservan la plantilla por defecto y activan thinking, por lo que deben usarse en modo raw a traves del Dispatcher.

## Capacidades

- Despacho de herramientas MCP: dado un conjunto de herramientas candidatas y una peticion, devuelve un objeto JSON-RPC `tools/call` con nombre y argumentos.
- Deteccion de argumentos faltantes: si la peticion no contiene un parametro requerido, el modelo emite una solicitud de aclaracion en lugar de inventar el valor.
- Decision de no invocar: devuelve "no tool" cuando ninguna herramienta del listado es adecuada para la peticion.
- Tool calling / function calling restringido al formato MCP y JSON-RPC 2.0.
- Salida JSON determinista con decodificacion greedy (temperature 0), lo que facilita la validacion contra esquemas.
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan capacidades de vision, audio, razonamiento multi-paso libre ni generacion de texto abierta; el modelo esta especializado en una unica tarea de despacho.

## Casos de uso

- Enrutamiento de agentes MCP en local: el modelo actua como capa de despacho entre un agente y un catalogo de herramientas MCP, devolviendo la llamada JSON-RPC correcta con un coste de inferencia minimo (0,57 s de mediana por peticion en Q4_K_M sobre Apple M4).
- Asistentes de escritorio y edge: al caber en 1,1-1,8 GB de pesos, puede ejecutarse en portatiles sin GPU dedicada mediante Ollama o llama.cpp, habilitando asistentes con acceso a herramientas sin depender de la nube.
- Automatizacion de flujos con validacion estricta: el Dispatcher trims los esquemas de herramientas y valida cada salida contra los esquemas antes de devolverla, lo que permite integrar el modelo en pipelines donde una llamada mal formada romperia el flujo.
- Clarificacion conversacional controlada: cuando falta un argumento, el modelo pide el dato en lugar de alucinarlo, util en formularios o asistentes de reservas donde la precision del parametro es critica.
- Filtrado de herramientas irrelevantes: la salida "no tool" permite descartar peticiones que no deben activar ninguna accion, como capa de seguridad previa a la ejecucion.
- Prototipado e investigacion en MCP: sirve como referencia reproducible para estudiar el despacho de herramientas con modelos pequenos, con un conjunto de test publico de 198 peticiones y tasas de acierto medidas.
- Integracion en CI/CD de agentes: su determinismo (greedy) y su formato de salida fijo facilitan tests de regresion automatizados sobre el comportamiento de despacho.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test publico (198 peticiones), decodificacion greedy, Ollama 0.40 en Apple M4 (16 GB):

| Archivo | Tamano | Acierto en test publico | Misma salida que 16-bit | Mediana por peticion |
|---|---|---|---|---|
| Q8_0 | 1,8 GB | 95,0% | 198 / 198 | 0,85 s |
| Q4_K_M | 1,1 GB | 94,4% | 189 / 198 | 0,57 s |
| 16-bit (referencia) | no disponible | 95,0% | - | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para Q4_K_M y 1,8 GB para Q8_0 solo en pesos; anadir overhead de contexto (hasta 2.048 tokens segun los ejemplos de `num_ctx`) y de runtime.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede alojar Q8_0 con contexto de 2.048; Q4_K_M cabe en 2-3 GB.
- GPU recomendadas: no se especifican en la informacion; el autor valida en CPU/GPU integrada de Apple M4. Para mayor throughput, GPU consumer tipo RTX 3060/4060 en adelante son suficientes por el tamano.
- Opciones de despliegue: Ollama (`ollama pull hf.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-GGUF:Q8_0`), llama.cpp (`llama-server -m ... --jinja -c 2048`), y el Dispatcher del repositorio GitHub como capa de orquestacion. vLLM y TGI no se mencionan para formato GGUF.
- Latencia: mediana de 0,85 s (Q8_0) y 0,57 s (Q4_K_M) por peticion en Apple M4, una peticion a la vez, solo llamada al modelo.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de despacho | Acierto test publico | Licencia | Formato |
|---|---|---|---|---|---|
| mcp-dispatch-qwen3-1.7b-GGUF (Q8_0) | 1,72 B | 1.024 tokens | 95,0% | Apache-2.0 | GGUF |
| mcp-dispatch-qwen3-1.7b (16-bit) | 1,72 B | 1.024 tokens | 95,0% | Apache-2.0 | safetensors |
| mradermacher/mcp-dispatch-qwen3-1.7b-GGUF (Q8_0) | 1,72 B | 1.024 tokens | misma salida que este Q8_0 | Apache-2.0 | GGUF |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible | no disponible | Apache-2.0 | safetensors |

La diferencia practica frente a las cuantizaciones de mradermacher es la plantilla de chat: las de mradermacher conservan la plantilla por defecto de Qwen3 (thinking activado) y deben usarse en modo raw a traves del Dispatcher, mientras que este repositorio incluye la plantilla de entrenamiento (no-thinking). No se dispone de comparativas con otros modelos especializados en tool calling de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: solo despacha herramientas MCP en ingles; no es un modelo de chat general ni de generacion de texto abierta.
- Presupuesto de contexto de 1.024 tokens para el prompt de despacho; listas de herramientas largas deben recortarse con el Dispatcher o se perderan candidatas.
- Solo ingles; peticiones en otros idiomas pueden degradar la precision del despacho.
- Riesgo de alucinacion de argumentos: aunque el modelo esta entrenado para pedir argumentos faltantes, la validacion contra esquemas en el Dispatcher es necesaria en produccion.
- Requiere decodificacion greedy (temperature 0) y el formato de prompt exacto (`tools` + `request`, modo no-thinking); usar la plantilla por defecto de Qwen3 o modo chat estandar puede producir salidas incorrectas.
- Las cuantizaciones Q4_K_M no son identicas al 16-bit en 9 de 198 peticiones del test publico; para maxima fidelidad usar Q8_0.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-1.7B y las condiciones de los datos de entrenamiento, no detalladas en la informacion disponible.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-GGUF
- Modelo base no cuantizado: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b
- Cuantizaciones de la comunidad (mradermacher): https://huggingface.co/mradermacher/mcp-dispatch-qwen3-1.7b-GGUF
- Conjunto de test publico: https://huggingface.co/datasets/vivekparikh-ideas/mcp-dispatch-public-test
- Repositorio del Dispatcher: https://github.com/vivekparikh-ideas/mcp-dispatch
- Modelo base original Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
