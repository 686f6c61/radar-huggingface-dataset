# taner11oner/Bilge-9B-Reasoning-v3-Tools-Turkish

## Resumen
Bilge-9B-Reasoning-v3-Tools-Turkish es un modelo de lenguaje en turco de 9.000 millones de parametros pensado para razonamiento y llamada a funciones. Lo desarrolla el usuario taner11oner como un ajuste fino LoRA/QLoRA over el modelo base AlperKTS/KTS-Bilge-9B-Reasoning, de familia Qwen3. Resuelve el problema de disponer de un modelo nativamente orientado a turco capaz de alternar entre razonamiento interno y invocacion de herramientas, una combinacion poco cubierta en modelos abiertos de ese idioma.

La version v3.6 se entrena en tres fases (reasoning, matemáticas y tool calling) con la libreria Unsloth y produce secuencias con etiquetas think seguidas, cuando corresponde, de una llamada en formato JSON con la etiqueta tool_call. Se publica con licencia Apache 2.0 en safetensors (adaptador LoRA) y tambien con una version cuantizada GGUF Q4_K_M para su uso local.

Ahora resulta relevante porque muestra un flujo completo de especializacion en un idioma minoritario: partir de un modelo Qwen3 ajustado al turco, anadir razonamiento y luego refinar tool calling con datos sinteticos, todo con herramientas de bajo coste (Unsloth), y distribuir el resultado en formatos compatibles con Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de la familia Qwen3 (base AlperKTS/KTS-Bilge-9B-Reasoning), ajuste LoRA/QLoRA |
| Parametros totales | 9B segun el nombre del modelo; no disponible el desglose exacto |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible de forma explicita; el ejemplo oficial usa max_seq_length=2048 |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; entrenamiento 4-bit QLoRA; inferencia en 4-bit documentada |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3 del checkpoint AlperKTS/KTS-Bilge-9B-Reasoning y sobre el se aplica LoRA con QLoRA 4-bit mediante Unsloth. El entrenamiento se organiza en tres etapas documentadas en la model card: las fases 1 y 2 realizan un ajuste fino de razonamiento en turco y pensamiento matematico usando como referencia el modelo taner11oner/Bilge-9B-Reasoning-v2-Turkish (etiquetas think); la fase 3, correspondiente a esta version v3.6, incorpora un conjunto de datos equilibrado de llamada y no llamada a herramientas, con plantilla de etiquetas think mas tool_call en formato JSON y refuerzo de AST para la funcion `python_calistir`.

El formato de salida documentado es una secuencia de razonamiento entre etiquetas think seguida, cuando el modelo decide que hace falta una herramienta, de un bloque tool_call con la estructura `{"name": "...", "arguments": {...}}`. Si no es necesario, tras el bloque de razonamiento genera directamente la respuesta en turco. El autor recomienda en el cliente un control ligero de equilibrado de parentesis para producciones como `sum(range(...))`, limpiando el parentesis de cierre sobrante cuando el conteo de aperturas y cierres no coincida.

## Capacidades
- Generacion de texto en turco con bloque interno de razonamiento (etiquetas think).
- Razonamiento matematico paso a paso en turco, reforzado en las fases 1 y 2.
- Llamada a funciones y herramientas (tool calling) en formato JSON con etiqueta tool_call.
- Decision entre responder directamente o invocar herramienta, segun el contexto.
- Combinacion de razonamiento previo con invocacion de herramienta dentro de una misma respuesta.
- Soporte para ejecucion de codigo Python a traves de la herramienta `python_calistir`, con moderacion de parentesis en el cliente.
- Uso conjunto de GPTQ/AWQ no documentado; el autor usa carga en 4-bit.
- Sin capacidades de vision, audio ni agente autonomo de multiples pasos documentadas.

## Casos de uso
- Asistentes de atencion al cliente en turco: el modelo gestiona turnos de conversacion y decide cuando consultar una herramienta (por ejemplo, estado de pedido) frente a cuando responder directamente, gracias al entrenamiento equilibrado de tool calling y no tool calling.
- Automatizacion de calculos con Python en agentes en turco: utilidad para integraciones donde una instruccion del usuario requiera ejecutar expresiones o funciones concretas (por ejemplo `sum(range(...))`), con la llamada generada en JSON y el control de parentesis aplicado en el cliente.
- Tutoria matematica en turco: el bloque de razonamiento entre etiquetas think permite mostrar el razonamiento paso a paso antes de la respuesta final, adecuado para entornos educativos que necesiten explicar el proceso.
- Automatizacion de tareas de back-office en turco mediante function calling: por ejemplo, envio de datos a APIs internas (crear incidencia, consultar stock) a traves de funciones descritas en el prompt y del formato tool_call.
- Prototipado de pipelines agenticos en turco: el modelo puede actuar como capa de decision (razonar y elegir herramienta), con las herramientas ejecutadas por el orquestador y realimentando la respuesta al modelo.
- Despliegue local en Ollama o LM Studio: la version GGUF Q4_K_M permite ejecutar razonamiento y tool calling basico en un portatil o estacion sin GPU dedicada, para validar prompts antes de llevar el modelo a un backend con GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el ejemplo oficial usa carga en 4-bit con max_seq_length de 2048; un modelo de 9B en 4-bit suele requerir en torno a 6-8 GB de VRAM para pesos y KV cache con esa ventana, aunque el autor no publica cifras exactas.
- GPU recomendadas: no disponible en la informacion proporcionada; en la practica, el ejemplo de Unsloth con load_in_4bit sugiere GPUs de 16-24 GB de VRAM para contexto amplio, o menos si se reduce el contexto.
- Cabe en GPU consumer: la version GGUF Q4_K_M esta pensada para Ollama y LM Studio con recursos moderados; cifras exactas de VRAM no disponibles.
- Opciones de despliegue: Unsloth/Transformers con el adaptador LoRA (repositorio `lora_adapter`), GGUF Q4_K_M mediante Ollama o LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Bilge-9B-Reasoning-v3-Tools-Turkish | 9B | No disponible (ejemplo con 2048) | Apache 2.0 | Ajuste en turco con razonamiento y tool calling |
| AlperKTS/KTS-Bilge-9B-Reasoning (base) | 9B | No disponible | No disponible | Modelo base del anterior; sin ficha de tool calling detallada |
| taner11oner/Bilge-9B-Reasoning-v2-Turkish | 9B (en el nombre) | No disponible | No disponible | Version anterior enfocada en razonamiento; no disponible la informacion de tool calling |
| Modelos generales Qwen3 9B | 9B | No disponible | No disponible | Base arquitectonica; no ajustados especificamente a turco ni a tool calling turco |

## Limitaciones y advertencias
- Especializacion linguistica: solo turco; el rendimiento en otros idiomas no esta documentado y probablemente caiga respecto al modelo base.
- El repositorio tiene tamano de 0.2 GB, compatible con un adaptador LoRA y la cuantizacion GGUF, no con pesos completos en safetensors.
- Riesgo de alucinacion en llamadas a herramientas: la model card recomienda validar las llamadas tool_call en el cliente, incluido el equilibrado de parentesis.
- La longitud de contexto no esta declarada formalmente; el ejemplo oficial usa max_seq_length=2048, contexto reducido para tareas largas.
- Requiere el tokenizador y configuracion compatibles con el modelo base AlperKTS/KTS-Bilge-9B-Reasoning para cargar el adaptador.
- Licencia Apache 2.0: permite uso comercial manteniendo los avisos; conviene revisar las condiciones del modelo base y de los datasets de entrenamiento no detallados por el autor.
- Sin datos de benchmarks, descargas ni evaluaciones externas; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente.
- Modelo con fecha de creacion reciente (2026-12-24) y publicado por un autor individual; no equivale a un lanzamiento de laboratorio con garantias de soporte.

## Enlaces
- Hugging Face: https://huggingface.co/taner11oner/Bilge-9B-Reasoning-v3-Tools-Turkish
- Modelo base: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Autor: https://huggingface.co/taner11oner
- Version anterior (razonamiento en turco): https://huggingface.co/taner11oner/Bilge-9B-Reasoning-v2-Turkish
