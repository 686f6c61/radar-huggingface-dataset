# vivekparikh-ideas/mcp-dispatch-qwen3-1.7b

## Resumen

mcp-dispatch es un ajuste fino de Qwen/Qwen3-1.7B especializado en una tarea muy concreta: dado un mensaje de usuario y una lista corta de herramientas MCP (Model Context Protocol), seleccionar la herramienta adecuada y emitir una llamada JSON-RPC `tools/call` valida. Lo desarrolla Vivek Parikh (usuario `vivekparikh-ideas`) y se publica bajo licencia Apache-2.0, con 1.720.574.976 parametros en pesos de 16 bits ya fusionados (LoRA integrado). No es un modelo de proposito general: es un despachador de herramientas de 1,7B parametros que evita el coste y la latencia de enviar cada decision de tool calling a un modelo grande alojado.

Su relevancia practica esta en el binomio tamano/precision: en el conjunto de prueba publico (198 filas) alcanza un 95,0% de exactitud estricta, frente al 49,5% del Qwen3-1.7B base, y supera a Claude Haiku 5.5 en herramientas nuevas (91,7% frente a 77,1%). Ademas, cuando la peticion no encaja con ninguna herramienta, responde `{"tool": null}` con un 99,3% de acierto, lo que reduce llamadas erroneas en produccion.

El modelo esta pensado para colocarse detras de un buscador de herramientas (por ejemplo, el de LiteLLM o los transforms de FastMCP) que entregue las 5 mejores candidatas. La ventana efectiva de trabajo es de unos 1.000 tokens de prompt, suficiente para 3-5 herramientas tipicas mas la peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA fusionado sobre Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como limite formal; el autor indica que herramientas y peticion deben caber en unos 1.000 tokens de prompt |
| Tipos de cuantizacion | no disponible (el repo contiene pesos 16 bits; no se listan GGUF ni otras variantes) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0.05 aplicado a todas las proyecciones de atencion y MLP del modelo base congelado en 16 bits. La perdida se calcula unicamente sobre los tokens de respuesta. Posteriormente el adaptador se fusiona en los pesos base, dando lugar al checkpoint publicado. El adaptador aislado esta disponible en `vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-lora`.

El entrenamiento usa 31.390 filas sinteticas sobre 1.175 herramientas, con cada etiqueta validada contra el JSON Schema de la herramienta correspondiente antes de aceptarse. El dataset incluye peticiones con argumentos obligatorios ausentes, chit-chat, peticiones que ninguna herramienta ofrecida puede resolver y descripciones de herramientas con instrucciones inyectadas (prompt injection). El modelo se entrena en el modo no-thinking de Qwen3, con decodificacion greedy y un unico system prompt fijo; el autor advierte que usar otro prompt degrada los resultados. Los datos de entrenamiento no se publican.

## Capacidades

- Seleccion de herramienta: elige una herramienta de una lista corta en formato `tools/list` (nombre, descripcion, `inputSchema`) y emite la llamada JSON-RPC correspondiente.
- Emision de JSON-RPC valido: devuelve exactamente un objeto JSON con `method: "tools/call"` y argumentos ajustados al esquema.
- Deteccion de peticiones no soportadas: responde `{"tool": null}` cuando ninguna herramienta puede satisfacer la peticion.
- Solicitud de aclaracion: responde `{"needs_clarification": {"tool": ..., "missing": [...]}}` cuando falta un argumento obligatorio, en lugar de inventarlo (94,3% de acierto en herramientas nuevas).
- Resistencia a inyeccion en descripciones de herramientas: segun el autor, no siguio ninguna instruccion plantada en descripciones de herramientas en ningun conjunto de prueba.
- No ejecuta herramientas: solo produce la llamada; el host decide si la ejecuta.
- Capacidades multilingues: limitadas al ingles.
- Sin modo thinking, sin vision, sin audio y sin razonamiento multi-paso.

## Casos de uso

- Enrutado de herramientas en asistentes locales: colocado detras de un buscador MCP (LiteLLM, FastMCP), recibe las 5 mejores candidatas y devuelve la llamada correcta, todo en local y sin coste por token de API.
- Agentes de escritorio o IDE con privacidad estricta: al ejecutarse en una GPU de consumo o incluso en servidor modesto, permite tool calling sin enviar peticiones ni esquemas de herramientas a un proveedor externo.
- Reduccion de costes en pipelines existentes: sustituye llamadas a modelos grandes para la fase de despacho, reservando el modelo grande para la generacion final o el razonamiento complejo.
- Automatizacion de operaciones internas: con un catalogo pequeno de herramientas (consulta de estado, creacion de tickets, lectura de metricas), el modelo decide que accion invocar y con que parametros, y pide aclaracion si falta un dato critico.
- Integracion en CI/CD y flujos de desarrollo: como paso de enrutado en herramientas de CLI o bots de repositorio que exponen acciones acotadas (crear issue, consultar build, lanzar test) mediante MCP.
- Filtro previo de peticiones fuera de alcance: gracias al 99,3% de acierto en peticiones no soportadas, sirve como guardia que descarta peticiones que ningun tool del catalogo puede atender antes de llegar a un modelo mayor.
- Despliegue en el borde o en entornos con latencia ajustada: con 0,65-0,77 s de mediana por peticion en una NVIDIA L4 con vLLM, encaja en asistentes interactivos donde el despacho no debe dominar la latencia total.

## Benchmarks y rendimiento

Exactitud estricta (salida valida contra esquema y coincidencia exacta con la etiqueta). Modelos locales en NVIDIA L4, float16, decodificacion greedy; modelos alojados via sus APIs nativas de tool calling.

Con las herramientas candidatas proporcionadas (la herramienta correcta esta en la lista cuando existe):

| Modelo | Herramientas nuevas (2.000 filas) | Conjunto publico (198 filas) | Peticiones no soportadas (400 filas) |
|---|---|---|---|
| Qwen3-1.7B (base) | 39,9% | 49,5% | 93,0% |
| mcp-dispatch | 91,7% | 95,0% | 99,3% |
| Qwen3-4B | 66,7% | 73,7% | 51,0% |
| Qwen3-8B | 70,8% | 74,2% | 20,8% |
| Claude Haiku 5.5 | 77,1% | 91,9% | 98,0% |
| Claude Sonnet 5.5 | no ejecutado | 98,0% | no ejecutado |

Con busqueda BM25 delante (top 5 herramientas, misma lista para todos los modelos; fallo si la busqueda no incluye la herramienta correcta):

| Modelo | Herramientas nuevas | Conjunto publico | Peticiones no soportadas |
|---|---|---|---|
| mcp-dispatch | 82,9% | 80,6% | 95,5% |
| Claude Haiku 5.5 | 71,9% | 79,4% | 94,9% |
| Claude Sonnet 5.5 | no ejecutado | 85,0% | no ejecutado |

Velocidad (una peticion a la vez en NVIDIA L4): mediana de 0,65-0,77 s con vLLM y de 1,45-1,74 s con `transformers`. Claude Haiku 5.5 via API tardo 0,76-0,79 s en las mismas peticiones.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,5 GB solo para pesos, mas overhead de KV cache y runtime; en la practica conviene contar con 5-6 GB.
- GPU recomendadas: NVIDIA L4 (referencia usada por el autor), A100 y H100 para mayor throughput; cualquier GPU con al menos 6-8 GB de VRAM sirve para inferencia en 16 bits.
- GPU de consumo: cabe en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070). No se han publicado pesos cuantizados en el repositorio, por lo que no hay cifras verificadas para 4 bits u 8 bits; habria que generarlos a partir de los safetensors.
- Despliegue: `transformers` (soporte nativo, con el wrapper `Dispatcher` del repositorio) y vLLM (`backend="vllm"`, aproximadamente el doble de rapido segun el autor). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: 0,65-0,77 s de mediana por peticion con vLLM y 1,45-1,74 s con `transformers` en L4. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud estricta (conjunto publico / herramientas nuevas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcp-dispatch (Qwen3-1.7B) | 1,72B | ~1.000 tokens de prompt | 95,0% / 91,7% | Apache-2.0 | Hugging Face, local |
| Qwen3-1.7B (base) | 1,72B | no disponible en esta ficha | 49,5% / 39,9% | Apache-2.0 | Hugging Face, local |
| Qwen3-4B | 4B | no disponible en esta ficha | 73,7% / 66,7% | Apache-2.0 | Hugging Face, local |
| Claude Haiku 5.5 | no disponible | no disponible en esta ficha | 91,9% / 77,1% | propietaria | API alojada |

La comparacion es directa en la tarea de despacho: el modelo especializado de 1,7B supera en herramientas nuevas a modelos generalistas de 4B y 8B y a Claude Haiku 5.5, y queda por debajo de Claude Sonnet 5.5 en el conjunto publico (95,0% frente a 98,0%). No se dispone de datos de otros despachadores especializados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Una peticion, una llamada a herramienta: no planifica trabajo multi-paso ni encadena varias llamadas.
- Solo elige de la lista corta proporcionada: si la herramienta correcta no esta, normalmente responde "no tool", pero en pruebas llamo a una herramienta equivocada en el 16% de esas peticiones.
- A veces anade un argumento opcional que nadie pidio; la validacion de esquema no lo detecta porque la llamada sigue siendo valida.
- Ventana efectiva de unos 1.000 tokens para herramientas mas peticion (aproximadamente 3-5 herramientas tipicas); superarla degrada el resultado.
- Solo ingles.
- Entrenado con un unico system prompt y en modo no-thinking con decodificacion greedy; usar otro prompt empeora los resultados de forma significativa.
- La velocidad solo se midio en una GPU de servidor (NVIDIA L4); no hay datos de latencia en GPU de consumo ni de throughput agregado.
- Riesgo de alucinacion acotado por diseno (validacion contra JSON Schema y respuesta de aclaracion), pero no eliminado: el caso de argumentos opcionales anadidos es un ejemplo de salida no solicitada.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-1.7B hereda los del modelo base.
- Licencia Apache-2.0, igual que el modelo base, permite uso comercial; el autor indica que se trata de una version modificada de Qwen3-1.7B.
- El conjunto de datos de entrenamiento no se publica, lo que limita la reproducibilidad; solo se libera el conjunto de prueba publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b
- Adaptador LoRA: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b-lora
- Repositorio de codigo: https://github.com/vivekparikh-ideas/mcp-dispatch
- Conjunto de prueba publico: https://huggingface.co/datasets/vivekparikh-ideas/mcp-dispatch-public-test
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Especificacion MCP: https://modelcontextprotocol.io
