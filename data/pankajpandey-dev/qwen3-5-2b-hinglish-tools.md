# pankajpandey-dev/qwen3.5-2b-hinglish-tools

## Resumen

Qwen3.5-2B Hinglish Tools es un ajuste fino (fine-tuning) del modelo Qwen3.5-2B de Qwen, publicado por el usuario pankajpandey-dev y orientado a convertir instrucciones cotidianas en hinglish (mezcla de hindi y ingles escrita en alfabeto latino) en acciones estructuradas en formato JSON. El modelo resuelve un problema muy concreto: los modelos base, ante frases ambiguas como "papa ko dedh hazaar transfer karna", interpretan mal las cifras (el autor reporta que el modelo base devolvio un importe de 1.000.000 en lugar de 1.500) y no producen de forma fiable llamadas a funciones con los campos correctos.

El ajuste se ha realizado con Unsloth y LoRA (r=16) sobre 5.200 ejemplos generados por plantilla, en dos rondas y en menos de una hora de entrenamiento sobre una GPU Kaggle T4 gratuita. El resultado es un modelo de 2.274.069.824 parametros (unos 2,27 mil millones), con pesos en safetensors y una version GGUF publicada aparte, pensado para integrarse en asistentes de voz o texto en escenarios de movil y bajo consumo de recursos.

Su relevancia radica en que aplica tool calling en hinglish con un modelo pequeno (2B) que puede ejecutarse en hardware modesto, y en que documenta tanto el prompt de sistema exacto necesario como las limitaciones del ajuste, lo que lo hace util como caso de estudio de destilacion de comportamiento via plantillas y como base para prototipos de asistentes en India o en comunidades de habla hindi-inglesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B; el modelo soporta image-text-to-text segun los tags del Hub, aunque el pipeline declarado es text-generation) |
| Parametros totales | 2.274.069.824 (aprox. 2,27 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion del modelo principal; existe una publicacion separada de archivos GGUF |
| Idiomas soportados | Hindi (hi) e ingles (en); el uso real es hinglish en alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); version GGUF publicada en repositorio aparte |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.5-2B de Qwen, sobre el que se ha aplicado un ajuste fino con LoRA de rango 16 usando Unsloth. El entrenamiento se hizo en dos rondas, con un total de menos de una hora en una GPU Kaggle T4 gratuita. El conjunto de datos de entrenamiento consta de 5.200 ejemplos de hinglish generados por codigo a partir de plantillas, orientados a cinco acciones concretas: recordatorios, pagos UPI, busqueda de trenes, pedidos de comida y consulta del tiempo.

El modelo requiere el prompt de sistema exacto con el que fue entrenado, incluyendo un calendario de 8 dias, y las funciones `system_prompt()` y `understand()` del codigo de demostracion (una Space de Hugging Face). No se reportan detalles sobre el dataset base de Qwen3.5-2B, tecnicas de RLHF o DPO adicionales, ni innovaciones especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional con estilo de respuesta estructurado en JSON.
- Tool calling y function calling: el modelo emite acciones como `{"action":"upi_payment","to":"papa","amount":1500}` o `{"action":"ask","missing":"amount"}`.
- Extraccion de entidades y desambiguacion de cifras escritas en hinglish ("dedh hazaar" = 1.500).
- Gestion de cinco acciones predefinidas: recordatorio, pago UPI, busqueda de tren, pedido de comida y consulta del tiempo.
- Manejo de peticiones incompletas mediante peticiones de aclaracion (accion "ask" con campo "missing").
- Soporte multilingue limitado a hindi e ingles, con presencia de hinglish en alfabeto latino.
- Integracion en asistentes de voz, segun la demo publicada.
- No se documentan capacidades de vision, audio, matemáticas complejas ni razonamiento de multiples pasos fuera de los flujos de las cinco acciones.

## Casos de uso

- Asistente de voz en movil para usuarios de India: el modelo convierte una frase hablada en hinglish en una accion JSON que el cliente movil ejecuta (por ejemplo, un pago UPI o un recordatorio) y funciona con un modelo de 2B apto para inferencia en el dispositivo.
- Procesamiento de comandos en lenguaje natural para apps de fintech: una app puede enviar el texto del usuario al modelo y obtener el importe y el destinatario ya normalizados, evitando errores de magnitud como el "1.000.000 en lugar de 1.500" reportado en el modelo base.
- Busqueda de tren en asistentes de viajes: el modelo extrae origen, destino y fecha de una frase como "kal ka train kolkata se delhi", y pide aclaracion si falta la fecha.
- Pedidos de comida por chat: el modelo traduce "ek plate biryani bhej do" en una llamada de funcion con el plato y la direccion, integrable en un bot de WhatsApp o Telegram.
- Consultas del tiempo: el modelo identifica la ciudad y la fecha implicita en una frase conversacional para rellenar la query de una API meteorologica.
- Gestion de recordatorios personales: "mujhe yaad dilana 8 baje doctor appointment" se transforma en una accion de recordatorio con hora y evento, para apps de notas o calendarios.
- Evaluacion de fine-tuning para investigadores: servir como referencia de ajuste con Unsloth y LoRA sobre datos generados por plantilla para extraer acciones estructuradas en lenguas de codigo mixto.

## Benchmarks y rendimiento

El autor publica un resultado inicial sobre 22 comandos escritos a mano y no incluidos en entrenamiento, con el mismo prompt de sistema y decodificacion greedy (se exige coincidencia de accion, campos y valores, con coincidencia flexible para nombres de tareas y comidas):

| Modelo | Comandos completamente correctos |
|---|---|
| Qwen3.5-2B (base) | 5/22 (22,7 %) |
| Qwen3.5-2B Hinglish Tools (este modelo) | 18/22 (81,8 %) |

El propio autor advierte que el conjunto es pequeno y fue escrito por el mismo equipo que genero las plantillas de entrenamiento, por lo que se trata de un resultado preliminar. Los archivos GGUF no se han evaluado por separado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4,5-5,5 GB (2,27 mil millones de parametros mas margen de activaciones y cache KV).
- En cuantizacion de 8 bits: alrededor de 2,5-3 GB; en 4 bits (GGUF Q4): aproximadamente 1,5-2 GB, aunque la informacion del modelo no detalla las cuantizaciones concretas publicadas.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4090); el entrenamiento se hizo en una Kaggle T4, que tambien sirve para inferencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB en fp16 y de 4-6 GB usando cuantizaciones GGUF.
- Opciones de despliegue: transformers para el formato safetensors; llama.cpp, Ollama o LM Studio con los archivos GGUF publicados en el repositorio aparte; no se documentan vLLM ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (22 comandos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2,27 M | No disponible | 5/22 (22,7 %) | Apache 2.0 | Hugging Face (unsloth/Qwen3.5-2B) |
| Qwen3.5-2B Hinglish Tools | 2,27 M | No disponible | 18/22 (81,8 %) | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Alternativas de tool calling en hindi o hinglish | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Solo cubre cinco acciones: recordatorio, pago UPI, busqueda de tren, pedido de comida y consulta del tiempo; fuera de ese conjunto el comportamiento es impredecible.
- A veces asume la fecha de hoy cuando falta la fecha de un billete de tren, en lugar de pedir aclaracion.
- Puede leer mal nombres propios y grafias poco habituales.
- Soporta unicamente alfabeto latino y mensajes individuales (sin conversaciones multi-turno largas).
- Requiere el prompt de sistema exacto con el que fue entrenado, incluido un calendario de 8 dias; no se ha probado con prompts alternativos.
- El resultado de 81,8 % se basa en 22 ejemplos escritos por el mismo equipo que genero las plantillas de entrenamiento, por lo que puede ser optimista frente a datos externos; los GGUF no se han evaluado.
- En operaciones reales de pago o reserva, el modelo debe usar la accion de confirmacion: el autor recomienda pedir siempre confirmacion al usuario antes de ejecutar cualquier pago o reserva.
- Riesgo de alucinacion en campos no presentes en la frase del usuario (por ejemplo, importes o fechas inventados), como ilustra el error del modelo base.
- No se dispone de informacion sobre sesgos demograficos o linguisticos; al estar entrenado con datos sinteticos en hinglish, el rendimiento en hindi formal o en otras variantes de transliteracion puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantias ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankajpandey-dev/qwen3.5-2b-hinglish-tools
- Archivos GGUF: https://huggingface.co/pankajpandey-dev/qwen3.5-2b-hinglish-tools-GGUF
- Demo de voz (Hugging Face Spaces): https://huggingface.co/spaces/pankajpandey-dev/hinglish-voice-assistant
- Codigo de la demo (app.py): https://huggingface.co/spaces/pankajpandey-dev/hinglish-voice-assistant/blob/main/app.py
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth: https://huggingface.co/unsloth
