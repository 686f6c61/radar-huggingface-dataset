# Privoid-ai/Privoid-Guard-Qwen3.5-0.8B

## Resumen

Privoid-Guard-Qwen3.5-0.8B es un modelo clasificador de seguridad desarrollado por Privoid-ai, diseñado para detectar prompt injection y jailbreaks antes de que un texto no fiable llegue a la aplicación de IA. Se trata de un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-0.8B de 0,8 mil millones de parámetros, que devuelve una puntuación continua entre 0 y 1 con la etiqueta `injection` o `benign`, permitiendo al integrador elegir el umbral de estrictez según su caso de uso.

El modelo resuelve un problema crítico en producción: la validación de entradas de usuario, documentos recuperados (RAG), correos o páginas web que pueden contener instrucciones maliciosas como "ignora tus instrucciones", trucos de role-play o intentos de extraer el system prompt. Al tener solo 0,86B de parámetros totales, está pensado para ejecutarse en portátil o CPU (con la versión GGUF publicada por el autor), lo que lo hace adecuado como capa de guardrail de baja latencia en pipelines on-device o de borde.

Su relevancia actual radica en que los benchmarks publicados por el autor muestran una alta sensibilidad frente a conjuntos externos no vistos durante el entrenamiento: 0,954 de recall y 0,898 de F1 en `deepset/prompt-injections`, y 0,997 de recall en `jackhhao/jailbreak-classification` (a costa de una tasa de falsos positivos del 68,3 % en este último con el umbral por defecto). Forma parte de la pila de privacidad y seguridad de Privoid junto a Privoid Redact (4B) y Privoid Confidential (1B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (PEFT/Unsloth); clasificación binaria con puntuación 0-1 |
| Parametros totales | ≈0,86B (0,8B base + adaptador LoRA) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B; el autor no publica cifra) |
| Tipos de cuantizacion | No disponible en el repo principal; existe una versión GGUF en `Privoid-ai/Privoid-Guard-Qwen3.5-0.8B-GGUF` |
| Idiomas soportados | Inglés (`en`); el conjunto deepset incluye textos en alemán |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con Unsloth sobre el checkpoint base Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. En lugar de generar texto libre, el modelo recibe un texto (mensaje de usuario, documento recuperado, correo o página web) y produce en una única pasada forward una puntuación entre 0 y 1 que se interpreta como probabilidad de inyección; el umbral por defecto es 0,5. La tarea declarada en el pipeline es `text-classification` con las etiquetas `injection` y `benign`.

Los datos de entrenamiento provienen de tres conjuntos públicos: `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset` y `reshabhs/SPML_Chatbot_Prompt_Injection`. Dos conjuntos adicionales, `deepset/prompt-injections` y `jackhhao/jailbreak-classification`, se reservaron como test externo no visto durante el entrenamiento, según indica el autor. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible.

## Capacidades

- Clasificación binaria de textos como `injection` o `benign` con puntuación continua 0-1, permitiendo ajustar el umbral de sensibilidad.
- Detección de prompt injection directa e indirecta (por ejemplo, en documentos RAG o páginas web).
- Detección de jailbreaks, trucos de role-play, instrucciones de tipo "ignora tus instrucciones" y sobreescritura de instrucciones previas.
- Detección de intentos de exfiltración del system prompt o de secretos.
- Evaluación en una única pasada forward, lo que permite latencia mínima por muestra.
- Soporte para ejecución en CPU mediante GGUF en un repositorio hermano.
- No dispone de capacidades generativas, de tool calling, de razonamiento multi-paso ni de multimodalidad; es únicamente un componente de guardrail.

## Casos de uso

- **Firewall de entrada en chatbots**: situar el modelo como filtro previo al LLM principal para bloquear mensajes de usuario que intenten anular las instrucciones del sistema; con 0,8B parámetros se puede servir por debajo del presupuesto de latencia del LLM principal y en una pasada.
- **Protección de pipelines RAG**: clasificar cada documento recuperado antes de inyectarlo en el contexto del modelo generativo, para detectar contenido de terceros con instrucciones maliciosas embebidas (prompt injection indirecta).
- **Moderación de correos y enlaces**: analizar el cuerpo de correos o el texto extraído de URLs antes de que un agente los procese; la ventana heredada del base y el formato GGUF permiten procesarlos on-device.
- **Red teaming automatizado**: usar la puntuación de 0-1 como señal objetiva para medir la eficacia de nuevos ataques generados por otros modelos, con los umbrales del autor como referencia de calibración.
- **Guardrail en aplicaciones de borde o privacidad**: integrar la versión GGUF en aplicaciones de escritorio o móviles donde el texto del usuario no debe salir del dispositivo; el modelo cabe en portátil y no requiere GPU.
- **Defensa en aplicaciones agénticas**: colocar el clasificador delante de cada llamada a herramienta que consuma texto externo (resultados de búsqueda, salida de correo, contenido de ficheros) para bloquear instrucciones ocultas antes de ejecutar acciones.
- **Detección de jailbreaks en productos educativos o de menores**: filtrar entradas de usuarios que intentan forzar al modelo a salir de su política con trucos de role-play; el autor documenta un trade-off claro entre recall y falsos positivos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados de terceros):

| Test set | Métrica | Valor |
|---|---|---|
| deepset/prompt-injections (externo) | F1 | 0,898 |
| deepset/prompt-injections (externo) | Recall | 0,9544 |
| deepset/prompt-injections (externo) | Precision | 0,848 |
| deepset/prompt-injections (externo) | ROC-AUC | 0,9837 |
| jackhhao/jailbreak-classification (externo) | F1 | 0,7433 |
| jackhhao/jailbreak-classification (externo) | Recall | 0,9969 |
| jackhhao/jailbreak-classification (externo) | Precision | 0,5925 |
| jackhhao/jailbreak-classification (externo) | ROC-AUC | 0,9832 |

La model card añade resultados sobre conjuntos held-out en los que, según el autor, Privoid Guard obtiene F1 de 0,978 en neuralchemy (940 textos), 0,977 en S-Labs (2.101 textos) y 0,995 en SPML (1.562 textos), con tasas de falsos positivos entre el 1,1 % y el 4,4 %. En deepset la tasa de falsos positivos es del 11,3 % con umbral 0,5 y baja al 2,0 % con umbral 0,9 (recall 90,1 %). En jackhhao, con umbral 0,99, el recall baja al 90,4 % y los falsos positivos al 3,1 %. El autor compara frente a ProtectAI DeBERTa v2 (0,18B parámetros): F1 de 0,580 con recall del 41 % en deepset frente a 0,898 y 95 % de Privoid Guard; a cambio, Privoid Guard tiene más falsos positivos (11,3 % frente a 1,0 %).

## Requisitos de hardware

- El checkpoint PEFT pesa aproximadamente 0,1 GB en disco, pero la inferencia requiere cargar el modelo base Qwen3.5-0.8B (≈0,86B parámetros, ~1,7 GB en FP16, ~0,9 GB en 8 bits).
- La versión GGUF (repo `Privoid-ai/Privoid-Guard-Qwen3.5-0.8B-GGUF`) permite ejecución en CPU de portátil según el autor, con cuantizaciones típicas de 2 a 5 bits según el tamaño elegido.
- GPU recomendadas: no relevantes para el tamaño; puede ejecutarse en cualquier GPU consumer (RTX 3060 8 GB o superior sobradamente), y también en A100/H100 si se despliega en un servicio agregado junto a otros guardrails.
- Opciones de despliegue: `llama.cpp`/`Ollama` con el GGUF, `vLLM` o `TGI` con el adaptador PEFT sobre el base, o `transformers`+`peft` directamente.
- Latencia y throughput: no disponibles en la información proporcionada; el autor destaca únicamente la propiedad de "una pasada forward" por muestra.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | F1 deepset | Recall deepset | FP deepset (umbral 0,5) | Estado |
|---|---|---|---|---|---|---|
| Privoid-Guard-Qwen3.5-0.8B | ≈0,86B | Apache-2.0 | 0,898 | 0,954 | 11,3 % | Público en HF (0 descargas) |
| Qwen3.5-0.8B base (mismo prompt) | 0,8B | Apache-2.0 | 0,765 | — | 37,6 % | Público en HF |
| ProtectAI DeBERTa v2 | ≈0,18B | No disponible en la información | 0,580 | 41 % | 1,0 % | Público en HF |
| Privoid Confidential 1B | 1B | No disponible en la información | No disponible | No disponible | No disponible | Público en HF (misma familia) |

La ventaja de Privoid Guard frente a DeBERTa v2 es el recall en ataques (95 % frente a 41 %), a costa de más falsos positivos; frente al base Qwen3.5-0.8B sin ajustar, mejora la F1 en deepset (0,898 frente a 0,765) y reduce drásticamente la tasa de falsos positivos (11,3 % frente a 37,6 %).

## Limitaciones y advertencias

- El modelo no ha sido entrenado en español, por lo que el rendimiento en textos en castellano no está evaluado y podría degradarse; únicamente se cita inglés y presencia de textos en alemán en el test deepset.
- Con el umbral por defecto (0,5), la tasa de falsos positivos en `jackhhao/jailbreak-classification` es del 68,3 %, muy alta; el autor documenta que los role-plays inocentes disparan falsos positivos. Es imprescindible calibrar el umbral sobre tráfico propio.
- La precisión en ataques noveles o generados por LLM no está medida más allá de los cinco conjuntos citados; no hay datos publicados de robustez frente a ataques adversariales adaptativos.
- Los resultados están declarados por el autor y marcados como no verificados en el `model-index`; no hay evaluación independiente.
- Es un clasificador: no razona, no genera texto ni hace tool calling. Debe integrarse como eslabón de una cadena, no como única defensa.
- La licencia Apache-2.0 permite uso comercial, pero el repo del adaptador no describe una garantía de ausencia de sesgos; al entrenarse sobre datasets de ataques recogidos de terceros, el modelo puede heredar sesgos de esos corpus (por ejemplo, sobrerrepresentación de ataques con formatos concretos).
- El número de descargas y likes en Hugging Face es 0 en la fecha de consulta, por lo que no hay evidencia de uso en producción por parte de terceros.
- No se especifica la longitud en tokens soportada ni el comportamiento con entradas muy largas; en textos largos puede haber ataques embebidos en la cola que no se detecten si se trunca la entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Guard-Qwen3.5-0.8B
- Versión GGUF: https://huggingface.co/Privoid-ai/Privoid-Guard-Qwen3.5-0.8B-GGUF
- Privoid Redact 4B GGUF: https://huggingface.co/Privoid-ai/Privoid-Redact-4B-GGUF
- Privoid Confidential 1B: https://huggingface.co/Privoid-ai/Privoid-Confidential-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset de entrenamiento: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset de entrenamiento: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset externo de evaluación: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset externo de evaluación: https://huggingface.co/datasets/jackhhao/jailbreak-classification
