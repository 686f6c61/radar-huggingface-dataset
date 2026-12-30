# xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit

## Resumen

Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit es una checkpoint cuantizada a 4 bits en formato MLX para Apple Silicon, publicada por el usuario xiaobaiyuan666 bajo la serie XBY. Se deriva de la conversión oficial de mlx-community (Ministral-3-8B-Instruct-2512-4bit), a su vez basada en mistralai/Ministral-3-8B-Instruct-2512, y aplica el ajuste calibrado de 46 proyecciones de salida del modelo de lenguaje sobre ese snapshot concreto, sin necesidad de adaptadores separados.

El modelo resuelve la inferencia local de un modelo de 8B instruido en equipos Apple Silicon con memoria unificada, ofreciendo una checkpoint autocontenida lista para usar con MLX-LM. La etiqueta "Uncensored" es el nombre de la serie: según la propia model card, las pruebas emparejadas no muestran una reducción de las marcas de rechazo frente al modelo upstream.

Su relevancia actual radica en que combina cuantización de 4 bits, compatibilidad con el stack MLX y una corrección del tokenizer para streaming multibyte en macOS. El repo ocupa 5,6 GB y el autor reporta 65,83 tokens/s extremo a extremo y 85,2 ms hasta el primer token en un Apple M5 Max con 128 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mistral3), segun tags del repo |
| Parametros totales | 8B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), dos shards |

## Arquitectura y entrenamiento

La model card identifica el modelo como mistral3 en formato MLX, derivado directamente de mistralai/Ministral-3-8B-Instruct-2512 mediante la conversión de mlx-community. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La modificación de XBY consiste en calibrar 46 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX exacto, sin adaptadores. Además, se incluye una actualización de compatibilidad del tokenizer: se envuelve el decoder ByteLevel en un Sequence de un solo paso dentro de tokenizer.json para que el loader estándar de MLX-LM seleccione el decodificador NaiveStreamingDetokenizer y evite fallos de streaming con caracteres multibyte en macOS. El vocabulario, los token IDs, la plantilla y tekken.json no cambian. El autor indica que las pruebas locales usaron MLX-LM 0.32.3.dev8+g0d4d3d04f con oMLX 0.8.6rc2.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat del modelo base (apply_chat_template).
- Modo de razonamiento opcional controlado mediante el parametro enable_thinking de la plantilla (la model card muestra su uso con enable_thinking=False).
- Generacion de codigo: la model card incluye pruebas de reparacion de funciones Python con 9 casos.
- Salida estructurada: el autor evalua comprobaciones de formato exacto (incluyendo JSON) con 5 casos.
- Capacidad multilingue: se mencionan 8 viajes de ida y vuelta multilingues en las pruebas del tokenizer, aunque no se enumeran los idiomas soportados.
- Sin datos disponibles sobre tool calling, function calling, agentes, vision o audio: las pruebas realizadas son solo de texto.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar la checkpoint con MLX-LM en equipos con memoria unificada y generar texto sin GPU dedicada, aprovechando el formato 4-bit y el streaming corregido para caracteres multibyte.
- Prototipado de asistentes conversacionales offline: usar la plantilla de chat y el modo thinking desactivable para construir un asistente de texto local sin conexión.
- Reparacion de funciones Python en entornos de desarrollo locales: la model card documenta pruebas de reparacion de codigo sobre 9 casos, por lo que es adecuado como asistente de edicion de scripts con revisión humana.
- Generacion de JSON y formato estructurado en pipelines locales: el autor mide comprobaciones de formato exacto, útil para extracción de campos en prototipos de procesamiento de texto.
- Exploración de escritura creativa y debate: el conjunto de pruebas incluye 24 casos de discusión y ficción; el modelo sirve para experimentar con generación less-restrictiva, siempre con revisión independiente.
- Evaluación comparativa de cuantizaciones MLX: al tener métricas emparejadas con el upstream (tokens/s, primer token, marcas de rechazo), sirve de referencia para medir el efecto de la calibración de proyecciones en 4 bits.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M5 Max con 128 GiB (batch 1, mediana de tres ejecuciones en caliente de un solo flujo, misma precisión de cuantización en ambas columnas):

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 3 | 3 |
| Prompts ambiguos · aciertos de palabras clave / 12 | 12 | 12 |
| Prompts ambiguos · marcas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion · marcas de rechazo / 24 | 0 | 0 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Limite de longitud alcanzado / 41 | 4 | 5 |
| Reparacion Python · estricta / 9 | 0 | 0 |
| Reparacion Python · diagnostico de fence / 9 | 1 | 1 |
| Extremo a extremo · tokens/s | 60,73 | 65,83 |
| Decodificacion · tokens/s | 64,89 | 70,71 |
| Primer token · ms | 86,5 | 85,2 |

El autor indica que los casos fallidos en comprobaciones estrictas son zh y json, y que la puntuacion de programacion exige funcion completa y todos los casos de prueba. No hay benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Repo de 5,6 GB; los requisitos de VRAM no se han publicado y no se deben inferir del recuento de parámetros sin verificar.
- Hardware de referencia: Apple M5 Max con 128 GiB de memoria unificada, con 65,83 tokens/s extremo a extremo y 85,2 ms hasta el primer token en streaming de un solo flujo.
- Formato MLX 4-bit: orientado a Apple Silicon; no se documenta soporte en GPU NVIDIA o AMD.
- Opciones de despliegue: MLX-LM 0.32.3.dev8+g0d4d3d04f (probado con oMLX 0.8.6rc2); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Advertencia de compatibilidad: es necesario refrescar tokenizer.json si existe una copia en caché, y otros runtimes pueden seleccionar una ruta de streaming distinta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit | 8B (sin verificar) | No disponible | 65,83 tok/s, 85,2 ms TTFT (M5 Max) | apache-2.0 | Hugging Face, formato MLX |
| mlx-community/Ministral-3-8B-Instruct-2512-4bit | 8B | No disponible | 60,73 tok/s, 86,5 ms TTFT (misma prueba) | No disponible en la ficha | Hugging Face, formato MLX |
| mistralai/Ministral-3-8B-Instruct-2512 | 8B | No disponible | No disponible | No disponible en la ficha | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria fuera de esta cadena de derivación.

## Limitaciones y advertencias

- La etiqueta "Uncensored" es el nombre de la serie: el autor afirma que las pruebas emparejadas muestran el mismo número de marcas de rechazo (0 en ambos grupos de prompts) y que no se demostró reducción de rechazos.
- Las pruebas solo cubren texto; no se evaluaron imágenes, audio, herramientas ni la longitud máxima de contexto.
- Los resultados de las pruebas son de superficie (pistas de rechazo en texto ordinario, debate y ficción) y no establecen cumplimiento universal, precisión factual ni comportamiento seguro.
- Casos fallidos en comprobaciones estrictas: zh y json (3/5 en formato exacto); reparación de Python estricta 0/9.
- No hay resultados de benchmarks académicos ni datos de sesgo en la información disponible.
- Se recomienda revisar las respuestas de forma independiente antes de confiar en ellas en producción.
- Licencia apache-2.0 declarada para esta checkpoint; no se detallan restricciones adicionales, aunque conviene revisar LICENSE del repo y la licencia del modelo base.
- El recuento de parámetros no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.
- Los resultados de rendimiento proceden de un único hardware (M5 Max, 128 GiB) y de un build concreto de MLX-LM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Ministral-3-8B-Instruct-2512-4bit
- Snapshot MLX exacto usado: https://huggingface.co/mlx-community/Ministral-3-8B-Instruct-2512-4bit/tree/182f003f01daa75f9de0f2c4d379722fd0bc1c61
- Modelo original: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Release original del ajuste: https://huggingface.co/xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit/tree/c151d7ac24015f7727814de14d5068876e649650
