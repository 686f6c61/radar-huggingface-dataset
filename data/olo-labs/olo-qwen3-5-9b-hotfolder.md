# olo-labs/olo-qwen3.5-9b-hotfolder

## Resumen

olo-qwen3.5-9b-hotfolder es un adaptador QLoRA publicado por olo-labs sobre el modelo base Qwen/Qwen3.5-9B, orientado especificamente a la llamada de herramientas (tool calling y function calling) en el formato nativo de Qwen3.5. El adaptador ensena al modelo a emitir una unica llamada de herramienta con argumentos que respetan el esquema JSON de cada herramienta, o a responder en texto plano cuando ninguna herramienta encaja. Esta pensado para integrarse con el ecosistema olo-toolgate, un servidor de herramientas MCP (Model Context Protocol), y se distribuye como adaptador PEFT en safetensors.

La propuesta de valor es acotada pero medible: sobre 300 prompts retenidos, el adaptador eleva la tasa de exito del 88,3% al 97,3%, con mejoras notables en JSON estricto (del 92,7% al 100%) y en la correccion de argumentos exactos (del 90,1% al 98,7%). El entrenamiento fue corto (400 pasos, 28,7 minutos, perdida final de 0,1869) y cubre 10 herramientas concretas del dominio de gestion de carpetas (lectura, escritura, copia, movimiento, hash, busqueda de texto, etc.).

El modelo es relevante para desarrolladores que necesitan un agente fiable de llamada a herramientas sobre un modelo de 9B parametros, desplegable en infraestructura modesta, y que quieran un comportamiento disciplinado: una llamada por turno, sin inventar argumentos, y con capacidad de detenerse cuando los resultados ya cubren la peticion. La licencia no esta declarada en la informacion disponible, lo que supone una cautela importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | 9B (modelo base); el adaptador ocupa 1,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | QLoRA en entrenamiento; el adaptador se publica en safetensors y admite combinacion con cuantizaciones del modelo base (no se listan formatos concretos) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base para inferencia |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parametros. No se modifican los pesos del modelo base: se anaden adaptadores de bajo rango que se cargan con `AutoPeftModelForCausalLM` de la libreria PEFT. El entrenamiento empleo 2.546 filas de ejemplo y 400 pasos, con una perdida final media (ultimos 50 pasos) de 0,1869 y un tiempo total de 28,7 minutos en la ejecucion `20261106_215039`. La herramienta de construccion es olo-ai-training-mcp.

La innovacion tecnica principal es el alineamiento con el formato de tool calling nativo del modelo base: el adaptador aprende a responder con una unica llamada de herramienta en ese formato, con nombres de herramienta exactos y argumentos que respetan tipos, valores enum y limites del esquema. Tambien aprende a no llamar a ninguna herramienta cuando la peticion no encaja, cuando falta un dato que solo el usuario puede decidir o cuando la herramienta no cubre el caso (por ejemplo, sobrescribir un fichero existente con una herramienta que solo escribe rutas nuevas). El entrenamiento cubre 10 herramientas del namespace `examples.hotfolder`: `append_text`, `copy`, `file_info`, `hash`, `list`, `mkdir`, `move`, `read_text`, `search_text` y `write_text`. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre ejemplos de llamada.

## Capacidades

- Generacion de llamadas de herramienta en el formato nativo de Qwen3.5, compatible con el campo `tools` de la plantilla de chat y con servidores OpenAI-compatibles (vLLM, Ollama, llama.cpp).
- Emision de JSON estricto en la llamada, con argumentos validos contra el esquema de la herramienta (100% de JSON estricto en la evaluacion del autor).
- Seleccion correcta de herramienta entre las disponibles (99,1% en la evaluacion) y capacidad de generalizar a herramientas no vistas en entrenamiento ofrecidas por la misma via.
- Modo sin herramienta: responde en texto plano cuando ninguna herramienta encaja o cuando falta un dato que depende del usuario (91,0% de acierto en la categoria no-tool).
- Razonamiento multi-paso secuencial: hace una llamada, lee el resultado y decide la siguiente, en lugar de encadenar varias llamadas a ciegas.
- Detencion controlada: deja de llamar a herramientas cuando los resultados cubren la peticion y responde a partir de ellos.
- Integracion con MCP a traves de olo-toolgate.
- Soporte de modo thinking desactivable mediante `enable_thinking=False` y `reasoning_effort='none'` en la plantilla de chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de gestion de ficheros en un hotfolder: el modelo recibe peticiones como listar, mover, copiar o renombrar ficheros y emite la llamada correcta contra las herramientas `examples.hotfolder/*`, leyendo el resultado antes de proponer el siguiente paso. Es adecuado porque fue entrenado exactamente sobre ese conjunto de 10 herramientas.
- Automatizacion de pipelines documentales: clasificar y enrutar ficheros recien depositados en una carpeta vigilada, usando `file_info`, `hash` y `move` de forma secuencial y deteniendose cuando el fichero ya esta en su destino.
- Busqueda y extraccion de contenido: localizar cadenas con `search_text` y recuperar fragmentos con `read_text` para responder preguntas sobre el contenido de un directorio, sin inventar rutas ni resultados.
- Asistente de operaciones con MCP: conectado a un servidor olo-toolgate, el modelo actua como capa de decision que traduce lenguaje natural a llamadas MCP, lo que permite anadir herramientas nuevas en el mismo formato sin reentrenar.
- Integracion en servidores OpenAI-compatibles: desplegado en vLLM, Ollama o llama.cpp con el parser de tool calls del modelo base, el adaptador se usa como backend de un chatbot o IDE que envia herramientas en el campo `tools`.
- Evaluacion y test de esquemas de herramientas: al respetar tipos, enums y campos requeridos, sirve para validar que un esquema de herramienta esta bien definido y para generar llamadas de prueba realistas en suites de integracion.
- Flujos con confirmacion humana: el adaptador esta entrenado para pedir en texto plano cuando el usuario solicita comprobar antes de actuar, lo que encaja en asistentes con aprobacion manual de acciones destructivas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 300 prompts retenidos, mismo system prompt y decodificacion greedy, comparando modelo base frente al adaptador:

| Metrica | Modelo base | Adaptador | Cambio |
|---|---|---|---|
| Tasa de exito (pass rate) | 88,3% | 97,3% | +9,0 pts |
| Herramienta correcta | 95,7% | 99,1% | +3,4 pts |
| JSON estricto | 92,7% | 100,0% | +7,3 pts |
| Argumentos validos contra esquema | 95,7% | 99,1% | +3,4 pts |
| Argumentos exactos | 90,1% | 98,7% | +8,6 pts |
| Acierto sin herramienta (no-tool) | 80,6% | 91,0% | +10,4 pts |

Desglose por categoria (base frente a adaptador):

| Categoria | Modelo base | Adaptador |
|---|---|---|
| defaults | 25/25 (100,0%) | 25/25 (100,0%) |
| missing | 3/10 (30,0%) | 4/10 (40,0%) |
| negative | 9/9 (100,0%) | 9/9 (100,0%) |
| parameter_variation | 46/46 (100,0%) | 46/46 (100,0%) |
| positive | 83/86 (96,5%) | 85/86 (98,8%) |
| unavailable | 7/8 (87,5%) | 8/8 (100,0%) |
| workflow_answer | 31/31 (100,0%) | 31/31 (100,0%) |
| workflow_call | 57/76 (75,0%) | 75/76 (98,7%) |
| workflow_stop | 4/9 (44,4%) | 9/9 (100,0%) |

El entrenamiento corrigio 29 prompts que el modelo base fallaba y rompio 2 que antes acertaba. En el conjunto de validacion (125 prompts escritos por autores de herramientas y por personas, nunca vistos en entrenamiento) el adaptador alcanza un 96,0% (120/125). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 9B parametros; en FP16 requiere aproximadamente 18 GB de VRAM, en 8 bits unos 9-10 GB y en 4 bits unos 5-6 GB. El adaptador anade un coste marginal (1,1 GB en disco, menos en memoria al fusionarse o cargarse como PEFT).
- GPU recomendadas: A100 40/80 GB y H100 para FP16 con contexto largo; L40S, RTX A6000 o RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090, 4080 y GPUs de 12-16 GB para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 en 8 bits o 4 bits; en GPUs de 12 GB con cuantizacion 4 bits y contexto moderado.
- Opciones de despliegue: transformers con PEFT (`AutoPeftModelForCausalLM`), vLLM con el parser de tool calls del modelo base, Ollama, llama.cpp y TGI. Para servidores OpenAI-compatibles se envia el system prompt y las herramientas en el campo `tools`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olo-qwen3.5-9b-hotfolder | 9B (adaptador PEFT) | no disponible | Tool calling sobre Qwen3.5-9B | no disponible | Hugging Face (19 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista con tool calling nativo | no disponible en la informacion | Hugging Face |
| Otros adaptadores QLoRA de tool calling sobre modelos de 7-9B | 7-9B | variable | Tool calling especializado | variable | Hugging Face |

La comparacion cuantitativa solo es posible frente al modelo base, que es el unico con el que el autor publica datos (mejora de +9,0 puntos en tasa de exito). No se dispone de datos de benchmarks estandar para situar el modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado sobre 10 herramientas concretas del dominio `examples.hotfolder`; la generalizacion a herramientas nuevas se apoya en el formato nativo del modelo base, pero no esta garantizada con la misma tasa de acierto.
- La categoria `missing` es la mas debil en la evaluacion del autor: solo 4/10 aciertos (40%), lo que indica dificultad para decidir cuando falta un dato requerido.
- Licencia no declarada: no se puede confirmar el uso comercial del adaptador ni del modelo base sin consultar al autor.
- Idiomas soportados no declarados; no hay evaluacion multilingue publicada.
- Riesgo de alucinacion de argumentos mitigado por entrenamiento pero no eliminado; en produccion conviene validar los argumentos contra el esquema antes de ejecutar la herramienta.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-9B; no es un modelo autonomo.
- El autor reporta que el entrenamiento rompio 2 prompts que el modelo base resolvia correctamente, senal de sobreajuste leve al conjunto de entrenamiento.
- El adaptador esta disenado para una llamada por turno; no se debe esperar paralelizacion de llamadas en una sola respuesta.
- La integracion con olo-toolgate y MCP esta descrita por el autor, pero no hay documentacion independiente de rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olo-labs/olo-qwen3.5-9b-hotfolder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio olo-toolgate: https://github.com/olo-labs/olo-toolgate
- Herramienta de entrenamiento olo-ai-training-mcp: https://github.com/olo-labs/olo-ai-training-mcp
- Lista de herramientas entrenadas (`tools.json`): https://huggingface.co/olo-labs/olo-qwen3.5-9b-hotfolder/blob/main/tools.json
