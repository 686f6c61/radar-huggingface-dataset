# NurekeKZ/kz-support-lora-qwen3-4b

## Resumen

kz-support-lora-qwen3-4b es un adaptador LoRA desarrollado por NurekeKZ sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su funcion es decidir el siguiente paso de un agente conversacional de atencion al cliente para una agencia de traduccion: invocar una de seis herramientas disponibles (calculo de presupuesto, consulta de tarifas, creacion y actualizacion de pedidos, estado de pedido y escalado a un gestor) o responder con texto. El modelo esta disenado para clientes que escriben en kazajo, ruso, una mezcla de ambos, transliteracion latina o kazajo escrito con letras rusas.

El adaptador es un proyecto de aprendizaje personal con evaluacion exclusivamente offline; nunca se ha desplegado en produccion. Emplea QLoRA con la libreria Unsloth sobre un unico GPU T4, con rango 16, alpha 32, learning rate 2e-4 y 3 epocas sobre 3749 ejemplos de entrenamiento. El resultado reportado es un 93,7% de exact match (herramienta correcta y todos los argumentos correctos) sobre 300 ejemplos de test sinteticos, frente al 25,0% del modelo base sin ejemplos y el 43,3% con 7 ejemplos en el prompt.

La relevancia del adaptador radica en que demuestra como un modelo pequeno de 4 mil millones de parametros, afinado con LoRA sobre datos sinteticos, puede igualar casi a un modelo profesor mucho mayor (Claude Sonnet 5.5, 97,3%) en una tarea acotada de tool calling multilinguee. No obstante, la comparacion es asimetrica: los baselines reciben las reglas, la lista de precios y los esquemas de herramientas, mientras que el modelo afinado solo ve el contexto del cliente y el dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-4B-Instruct-2507 tiene 4 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Entrenado sobre pesos 4-bit de Unsloth; evaluado sobre cuantizacion NF4 de los pesos originales |
| Idiomas soportados | kk (kazajo), ru (ruso); tambien mezcla de ambos, transliteracion latina y kazajo con letras rusas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parametros. La adaptacion se realiza mediante LoRA con rango r=16 y alpha=32, entrenada con QLoRA y la libreria Unsloth sobre un unico GPU T4. La tasa de aprendizaje es 2e-4, con 3 epocas, batch efectivo de 16 y calculo de perdida unicamente sobre los tokens de respuesta. El mejor checkpoint se selecciona por perdida de validacion y los hiperparametros no fueron ajustados.

El conjunto de entrenamiento consta de 3749 ejemplos. Los mensajes de cliente se generaron con Claude a partir de tarjetas de escenario sinteticas; los mensajes de test se generaron con un modelo distinto (Gemini). No se utilizaron conversaciones reales de clientes ni revision humana de los datos. El adaptador aprende internamente las seis herramientas y sus esquemas de argumentos, de modo que no es necesario pasarlos en el prompt en tiempo de inferencia; el system message debe contener una primera linea exacta seguida del contexto del cliente.

## Capacidades

- Decision de siguiente paso en un agente de atencion al cliente: invocar una herramienta o responder con texto.
- Tool calling y function calling sobre seis herramientas predefinidas: `calculate_quote`, `get_price_list`, `create_order`, `update_order`, `get_order_status` y `escalate_to_manager`.
- Comprension multilinguee de kazajo, ruso, mezcla de ambos, transliteracion latina y kazajo escrito con letras rusas.
- Generacion de llamadas a herramienta en formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`.
- Razonamiento de un solo paso centrado en el contexto del cliente y el historial de dialogo.
- No soporta vision, audio ni modo de razonamiento extendido (thinking mode) segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en agencia de traduccion: el adaptador decide si debe calcular un presupuesto, consultar tarifas o responder texto, gestionando conversaciones en kazajo y ruso con un modelo de 4B desplegable en hardware modesto.
- Calculo de presupuestos de traduccion: ante una consulta como la del ejemplo de la model card (traduccion de un diploma al ingles con notario), el modelo invoca `calculate_quote` con los argumentos correctos en lugar de improvisar una respuesta.
- Creacion y seguimiento de pedidos: el agente puede llamar a `create_order` o `get_order_status` cuando el cliente solicita formalizar un pedido o consultar su estado, integrandose en el backend de la agencia.
- Escalado a gestor humano: cuando la situacion lo requiere, el modelo invoca `escalate_to_manager`, lo que permite derivar casos complejos sin que el cliente tenga que repetir contexto.
- Prototipado rapido de agentes de tool calling en lenguas de bajos recursos: sirve como referencia para equipos que quieran replicar el enfoque QLoRA + Unsloth con datos sinteticos en kazajo o ruso.
- Investigacion sobre evaluacion de tool calling multilinguee: el repositorio del autor incluye codigo, datos y salidas crudas del modelo, util para estudiar el comportamiento de adaptadores LoRA en tareas de function calling.
- Despliegue en entornos con GPU consumer: al ser un adaptador sobre un modelo de 4B cuantizable, puede ejecutarse en GPUs de gama media para pruebas y demos internas.

## Benchmarks y rendimiento

Evaluacion sobre 300 ejemplos de test sinteticos, exact match (herramienta correcta y todos los argumentos correctos), intervalo bootstrap del 95%.

| Modelo | Entrada | Exact match |
|---|---|---|
| Qwen3-4B, sin ejemplos | prompt completo con esquemas de herramientas | 25,0% [20-30] |
| Qwen3-4B, 7 ejemplos | prompt completo con esquemas de herramientas | 43,3% [38-49] |
| Qwen3-4B + este adaptador | prompt corto, sin esquemas | 93,7% [91-96] |
| Claude Sonnet 5.5 (profesor) | prompt completo con esquemas de herramientas | 97,3% [95-99] |

La comparacion es asimetrica: los baselines ven las reglas, la lista de precios y los esquemas de herramientas, mientras que el modelo afinado solo ve el contexto del cliente y el dialogo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre Qwen3-4B-Instruct-2507, la VRAM depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: el adaptador se entreno en un unico GPU T4; para inferencia se puede usar el mismo tipo de GPU o superiores (A100, H100, RTX 4090) segun el throughput requerido.
- Cabe en GPU consumer: si, el modelo base de 4B es apto para GPUs consumer; el adaptador anade una sobrecarga minima (repo de 0,1 GB).
- Opciones de despliegue: PEFT + transformers (segun el ejemplo de la model card); compatible con otras herramientas que carguen adaptadores PEFT, aunque no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (exact match) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kz-support-lora-qwen3-4b | 4B (base) + adaptador LoRA | no disponible | 93,7% [91-96] | apache-2.0 | Hugging Face (PEFT) |
| Qwen3-4B-Instruct-2507 sin ajuste | 4B | no disponible | 25,0% sin ejemplos; 43,3% con 7 ejemplos | no disponible en la informacion | Hugging Face |
| Claude Sonnet 5.5 (profesor) | no disponible | no disponible | 97,3% [95-99] | propietaria | API comercial |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de test es sintetico; no se ha medido la calidad sobre mensajes escritos por personas reales y ningun humano reviso los datos.
- La lista de precios y la lista de documentos son ficticias.
- Entrenado sobre pesos 4-bit de Unsloth y evaluado sobre cuantizacion NF4 de los pesos originales, lo que puede introducir diferencias respecto a otros entornos de inferencia.
- El adaptador esta ligado a las seis herramientas y reglas concretas; cambiarlas requiere reentrenamiento.
- El error mas comun es invocar una herramienta cuando lo correcto seria pedir el archivo o el idioma que falta.
- Proyecto de aprendizaje personal con evaluacion solo offline; nunca se ha ejecutado en produccion.
- Riesgo de alucinacion en la generacion de argumentos de herramientas no medido fuera del conjunto de test sintetico.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/NurekeKZ/kz-support-lora-qwen3-4b
- Repositorio del autor (codigo, datos y salidas crudas): https://github.com/NurmukhamedKZ/kz-support-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
