# uzainahmed/qwen3-1.7b-megabit

## Resumen

qwen3-1.7b-megabit es un ajuste fino completo (full fine-tune, todos los pesos entrenados) del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario uzainahmed. El objetivo es acotado y concreto: ensenar a un modelo pequeno el bucle *actuar → observar → corregir* de un agente de programacion, en un formato estandar de tool calling. El modelo parte de la arquitectura transformer densa de Qwen3 con 1.720 millones de parametros y embeddings atados, y se entrena sobre 68 episodios reales de sesiones de agente que leen un repositorio Python, invocan herramientas (`read`, `grep`, `edit`, `bash`, `todo_write`), ejecutan tests, encuentran errores y los corrigen.

La relevancia de este modelo no esta en su capacidad general, sino en el comportamiento especifico que aprende: pasa de una tasa de tool calls correctos del 3 % en el modelo base a un 90 % de etiquetas `<tool_call>` bien formadas y un 92 % de cualquier llamada a herramienta en el conjunto de evaluacion retenido. Es un proyecto de aprendizaje, no un programador de proposito general, y el autor lo presenta explicitamente como tal. El contexto de entrenamiento se organiza en ventanas de 8.192 tokens, aunque la longitud de contexto nativa del modelo base no se documenta en la informacion disponible.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. Su interes practico reside en ser un ejemplo reproducible de como un modelo de 1.700 millones de parametros, entrenado en 2× T4 de 16 GB con DeepSpeed ZeRO-2, puede adquirir un comportamiento de agente fiable en un dominio estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), embeddings atados |
| Parametros totales | 2.031.739.904 (2,03 mil millones; el autor cita 1,72 mil millones para el base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventanas de entrenamiento de 8.192 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; compatible con cuantizacion via transformers/bitsandbytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Metodo de ajuste | Full fine-tune (todos los pesos entrenables) |
| Tamano del repo | 4,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con embeddings atados y soporte nativo de plantilla de chat con herramientas. El ajuste es completo: todos los pesos son entrenables, no hay LoRA ni adaptadores. El entrenamiento se realizo sobre el dataset megabit-trajectories, compuesto por 71 sesiones reales de agente de programacion, de las cuales se usaron 68 (se excluyeron las marcadas `research_only` y `quarantine_test_only`) y se retuvieron 6 para evaluacion. Los episodios, de entre 30.000 y 90.000 tokens, se cortaron en ventanas de 8.192 tokens que contienen el system prompt, los esquemas de herramientas, el ticket, un paso previo de contexto y los pasos entrenados: 356 ventanas de entrenamiento y 2,59 millones de tokens en total.

La perdida se calcula unicamente sobre los turnos del asistente (unos 262.000 tokens entrenados); las salidas de herramientas, el system prompt y el ticket son contexto. Se aplico una correccion de datos relevante: los registros originales dividian la narracion ("Now let me check X:") y la llamada a herramienta en dos turnos del asistente (436 casos), y se fusionaron en uno solo para evitar que el modelo aprendiera a terminar su turno tras narrar. El entrenamiento uso 2 epocas, learning rate 1e-5 con decaimiento coseno, 3 pasos de warmup, grad clip 1.0, sin weight decay, precision fp16 con pesos maestros en fp32, optimizador bitsandbytes PagedAdamW8bit en 8 grupos de parametros y DeepSpeed ZeRO-2 sobre 2× T4 de 16 GB en Kaggle. Se aplicaron trucos de memoria: gradient checkpointing, calculo de perdida por trozos solo en posiciones entrenadas (sin logits completos de 8k×152k) y forzado del kernel SDPA eficiente en memoria. El autor justifica el uso de Qwen3 frente a Qwen2.5-Coder-1.5B-Instruct porque en este ultimo los embeddings de `<tool_call>` y `</tool_call>` son identicos (coseno 1.000), lo que impedia distinguirlos; en Qwen3-1.7B estan correctamente entrenados (coseno 0.69).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Qwen3.
- Tool calling en formato estandar Qwen/Hermes (`<tool_call>{json}</tool_call>`), compatible con parsers tipo Hermes (por ejemplo, el parser `hermes` de vLLM).
- Comportamiento de agente de programacion: bucle actuar-observar-corregir sobre repositorios Python, con herramientas como `read`, `grep`, `edit`, `bash` y `todo_write`.
- Narracion de una linea antes de la llamada a herramienta ("Now let me check X:"), imitando al agente de los datos.
- Recepcion de resultados de herramientas como mensajes con `role: "tool"`.
- Razonamiento multi-paso dentro de una sesion de agente (lectura de ticket, inspeccion de ficheros, edicion, ejecucion de tests y recuperacion de errores).
- Capacidades multilingues: solo ingles.
- No entrena modo de razonamiento extendido (thinking); se debe usar `enable_thinking=False` y eliminar el bloque think vacio de la plantilla.

## Casos de uso

- Agente de correccion de tickets en repositorios Python: el modelo lee un ticket, inspecciona los ficheros relevantes con `read` y `grep`, aplica ediciones con `edit`, ejecuta tests con `bash` e itera hasta corregir el fallo. Es adecuado porque fue entrenado exactamente en ese bucle sobre cinco librerias reales (attrs, click, packaging, tenacity, cli).
- Automatizacion de tareas de mantenimiento en CI: integrado como paso de un pipeline, puede recibir un fallo de test y proponer una edicion concreta, ya que aprende a reaccionar ante salidas de error y a reintentar.
- Prototipado de agentes de codigo en entornos con recursos limitados: con 2,03 mil millones de parametros y pesos en safetensors, se puede desplegar en una sola GPU consumer para experimentar con bucles de agente sin infraestructura grande.
- Generacion de llamadas a herramienta estructuradas: su 90 % de etiquetas `<tool_call>` bien formadas en evaluacion lo hace util para estudiar parsers y validacion de tool calling en pipelines de agentes.
- Investigacion sobre ajuste fino de comportamiento agente: sirve como referencia reproducible de como un full fine-tune en 2× T4 ensena el formato de tool calling a un modelo pequeno.
- Evaluacion de tecnicas de recuperacion de errores: el modelo imita el patron de encontrar un error y corregirlo, util para probar estrategias de reintento y reflexion en frameworks de agentes.
- Base para experimentos de destilacion de trayectorias: al estar entrenado sobre trayectorias reales, puede usarse como punto de partida para estudiar como se transfiere el comportamiento de un agente mayor a uno pequeno.

## Benchmarks y rendimiento

Evaluacion retenida sobre 6 episodios no vistos (39 puntos donde el agente real llamo a una herramienta). El modelo recibe el contexto completo hasta ese punto y genera el siguiente turno (greedy, 384 tokens nuevos).

| Metrica | Qwen3-1.7B (base) | qwen3-1.7b-megabit |
|---|---|---|
| Eval loss (menor es mejor) | 2,20 | 0,86 |
| Etiqueta `<tool_call>` correcta | 3 % | 90 % |
| Cualquier llamada a herramienta | 3 % | 92 % |
| Misma herramienta que la referencia | 3 % | 59 % |

Notas del autor: la eval loss es la entropia cruzada solo sobre los turnos del agente; "misma herramienta que la referencia" es una cota inferior, ya que otras elecciones pueden ser razonables. El modelo base arranca razonamiento al no incluir bloque think vacio en los prompts y no termina en 384 tokens, por lo que sus tasas de llamada subestiman su capacidad real; la comparacion justa es la brecha de eval loss. El conjunto de evaluacion es pequeno (39 prompts) y no se ha probado en un bucle de agente en vivo de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,03 mil millones de parametros, en fp16 ronda los 4-5 GB de pesos, y en cuantizacion de 8 bits o 4 bits baja aproximadamente a 2-3 GB y 1,5-2 GB respectivamente (estimacion, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en 2× Tesla T4 de 16 GB; para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference`), vLLM con parser `hermes` para tool calls, y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-megabit | 2,03 mil millones | No disponible (ventanas de 8.192) | Agente de codigo especializado | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72 mil millones | No disponible en la informacion | Modelo generalista base | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 mil millones | No disponible en la informacion | Codigo generalista con tool calling | Apache-2.0 | Hugging Face |

Frente al modelo base Qwen3-1.7B, la diferencia medida es clara en el dominio del agente: 0,86 frente a 2,20 de eval loss y 90 % frente a 3 % de etiquetas `<tool_call>` correctas. Frente a Qwen2.5-Coder-1.5B-Instruct, el autor documenta que una ejecucion previa sobre ese modelo aprendio el comportamiento de agente (59 % de tool calls frente al 28 % del base) pero solo produjo etiquetas `<tool_call>` correctas el 8 % del tiempo, por embeddings de tokens de herramienta no entrenados. No se dispone de comparaciones con otros modelos especializados en agentes de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre 68 episodios solo de Python y de 5 librerias (attrs, click, packaging, tenacity, cli): imita los habitos de ese agente concreto, no es un programador general mas fuerte que el modelo base.
- Los tickets del dataset son casi especificaciones y nombran los ficheros que hay que inspeccionar, por lo que el modelo puede rendir peor con tickets ambiguos o incompletos.
- No se entreno el modo de razonamiento (thinking): hay que usar `enable_thinking=False` y eliminar el bloque think vacio de la plantilla para replicar el formato de entrenamiento.
- Los commits objetivo son publicos, por lo que las correcciones son derivables del upstream; el dataset no debe usarse como benchmark limpio.
- Riesgo de alucinacion: no evaluado de forma especifica; el modelo puede narrar acciones o invocar herramientas inexistentes fuera de su conjunto entrenado.
- Sesgos conocidos: no documentados por el autor.
- Conjunto de evaluacion pequeno (39 prompts) y sin prueba en bucle de agente en vivo de extremo a extremo.
- Restricciones de licencia: pesos bajo Apache-2.0; los datos de entrenamiento (megabit-trajectories) tienen empaquetado MIT, pero el codigo upstream de las trayectorias conserva sus propias licencias, que deben revisarse para uso comercial.
- Idiomas: solo ingles; no se garantiza comportamiento correcto en castellano ni en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uzainahmed/qwen3-1.7b-megabit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de trayectorias: https://github.com/Sumama-Jameel/megabit-trajectories
- Repositorio de referencia para tool calling Hermes/vLLM: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
