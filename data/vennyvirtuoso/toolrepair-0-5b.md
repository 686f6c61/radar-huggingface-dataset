# vennyvirtuoso/toolrepair-0.5b

## Resumen

toolrepair-0.5b es un ajuste fino mediante PEFT (LoRA) sobre Qwen2.5-0.5B-Instruct, desarrollado por el usuario vennyvirtuoso. Su proposito es actuar como un motor especializado en la reparacion determinista de llamadas a herramientas (tool calls) que han fallado la validacion de esquema JSON. Dado un esquema de herramienta, unos argumentos invalidos y el traceback de validacion, el modelo devuelve una invocacion corregida en JSON estricto RFC-8259, junto con la categoria de error y un resumen de la correccion.

El modelo aborda un problema concreto en pipelines agenticos: cuando un LLM genera argumentos que no cumplen el esquema (tipos incorrectos, enums invalidos, fechas en formato no ISO-8601, campos requeridos ausentes o valores fuera de rango), el bucle del agente suele reintentar llamando a un modelo de frontera. Este adaptador busca resolver esa reparacion localmente, con bajo coste y sin dependencia de un LLM mayor, lo que resulta relevante para gateways MCP, microservicios de baja latencia y despliegue en el edge.

Se distribuye como adaptador PEFT en safetensors sobre una base de 490 millones de parametros (Qwen2.5-0.5B-Instruct fusionado segun la model card), con licencia Apache 2.0. El repositorio ocupa 1,0 GB. La model card declara latencias de reparacion del orden de 1060 ms por llamada, dato que conviene contrastar porque contradice la afirmacion de "sub-25ms" que aparece en el texto promocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste fino PEFT/LoRA |
| Parametros totales | 490M (Qwen2.5-0.5B-Instruct fusionado, segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16/fp16 mixto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante PEFT (adaptadores LoRA) para una tarea de generacion estructurada. La salida esperada es un objeto JSON con cuatro campos fijos: `tool_name`, `repaired_arguments`, `error_category` y `fix_summary`. El entrenamiento se realiza sobre el dataset ToolRepair, descrito como un corpus de 10K pares de errores de llamada a herramientas y sus reparaciones, orientado a cubrir categorias como desajustes de tipo, enums invalidos, formatos de fecha, defaults ausentes y limites fuera de rango.

La model card menciona evaluacion sobre un split de test "group-disjoint" para evitar fuga de datos, aunque no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento. No se indica si hubo RLHF o DPO; el ajuste parece ser supervisado sobre pares de ejemplo. La innovacion principal es la especializacion estrecha: en lugar de un modelo generalista, se entrena un corrector de argumentos que produce JSON deterministico (la model card usa decodificacion greedy, `do_sample=False`).

## Capacidades

- Reparacion de argumentos de tool calls: convierte tipos incorrectos (cadena a entero), normaliza enums y formatos de fecha (DD/MM/YYYY a ISO-8601) y aplica clamping de rangos.
- Clasificacion de categoria de error: devuelve una etiqueta como `type_mismatch` junto con la reparacion.
- Generacion de JSON estricto RFC-8259: la model card declara un 100% de tasa de parseo valido en su evaluacion.
- Resumen de la correccion: campo `fix_summary` en lenguaje natural.
- Integracion con pipelines agenticos y MCP: pensado para gateways que reparan llamadas fallidas antes de reintentar.
- Compatibilidad con `transformers`, `peft` y `sentence-transformers` segun la model card.
- No se documentan capacidades de vision, audio, tool calling general ni razonamiento multi-paso mas alla de la reparacion.

## Casos de uso

- Gateway MCP de ejecucion de herramientas: interceptar llamadas que fallan la validacion de esquema y reparar los argumentos localmente antes de reintentar, evitando una llamada a un LLM de frontera por cada error.
- Coercion automatica de parametros en microservicios: normalizar cadenas numericas a enteros, enums con capitalizacion incorrecta o fechas en formatos locales a ISO-8601 antes de invocar la API real.
- Resiliencia de bucles agenticos: reducir reintentos costosos en agentes que encadenan muchas herramientas, usando el modelo como paso de recuperacion determinista entre el fallo y el siguiente intento.
- Despliegue en edge o entornos con recursos limitados: al partir de una base de 0,5B, puede ejecutarse en CPU o GPU de gama baja, adecuado para dispositivos o contenedores sin acelerador.
- Validacion y saneamiento en pipelines de CI/CD: comprobar y corregir fixtures de llamadas a herramientas en tests de integracion que reproducen tracebacks de validacion.
- Procesamiento por lotes de trazas de API: analizar logs de errores de validacion y generar reparaciones masivas para auditar patrones de fallo en produccion.

## Benchmarks y rendimiento

Datos declarados en la model card sobre el split de test retenido:

| Metrica | Valor |
|---|---|
| Repaired Arguments Exact Match (fine-tuned) | 100,00% |
| Zero-Shot Baseline Repaired Args Match | 50,50% |
| Repaired Arguments Gain | +49,50% |
| Error Category Classification Accuracy | 100,00% |
| Zero-Shot Baseline Error Category Acc | 0,00% |
| Valid JSON Parse Rate (fine-tuned) | 100,00% |
| Single Tool Repair Latency | 1060,48 ms/call |
| Parametros del modelo | 490M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los valores de 100% en exact match y clasificacion deben interpretarse con cautela: proceden de la evaluacion del propio autor sobre su distribucion de test y no de un benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para una base de 0,5B en bfloat16, el peso ronda 1 GB; con cuantizacion a 8 bits o 4 bits se reduce por debajo de 1 GB, pero no se han publicado cifras verificadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por tamano; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, por el tamano de la base (0,5B).
- Opciones de despliegue: `transformers` con `peft` (segun la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: la model card declara 1060,48 ms por llamada en su protocolo de evaluacion, en contradiccion con la afirmacion de "sub-25ms" del texto promocional. No hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toolrepair-0.5b | 490M | no disponible | Reparacion de tool calls (PEFT/LoRA) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32K (segun Qwen) | Instruccion general | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun Qwen) | Instruccion general | Apache 2.0 | Hugging Face |

La comparacion con la base es directa: toolrepair-0.5b hereda el tamano y la licencia de Qwen2.5-0.5B-Instruct, pero se especializa en una tarea estrecha. Frente a modelos de mayor tamano, la ventaja es el coste y la latencia, no la capacidad general. No se dispone de comparativas publicadas con otros correctores de tool calls.

## Limitaciones y advertencias

- El modelo esta especializado en reparacion de argumentos; no es un modelo generalista y su rendimiento fuera de esa tarea no esta documentado.
- Los resultados de 100% en exact match y clasificacion provienen de la evaluacion del autor sobre su propio split; falta validacion independiente y el tamano del test no se especifica.
- Existe una contradiccion en la model card entre "sub-25ms" y la latencia medida de 1060,48 ms por llamada; conviene medir en el entorno real antes de asumir cifras de latencia.
- No se documentan sesgos conocidos, pero al derivar de Qwen2.5-0.5B-Instruct puede heredar sesgos del modelo base.
- Riesgo de alucinacion en la reparacion: si el esquema o el traceback son ambiguos, el modelo podria producir argumentos plausibles pero incorrectos; se recomienda validar la salida contra el esquema antes de ejecutar.
- No se especifican idiomas soportados; la tarea es principalmente de estructuracion JSON, pero la calidad multilingue de los resumenes no esta evaluada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- El recuento de parametros no esta verificado por la plataforma; no se debe inferir VRAM a partir de el sin medir.
- El autor y el modelo tienen cero descargas y cero likes en el momento de la ficha; madurez y mantenimiento no estan contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/toolrepair-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset ToolRepair: https://huggingface.co/datasets/ToolRepair
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
