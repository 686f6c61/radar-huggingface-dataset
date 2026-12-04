# Sawfwair/SOV-Omni-1-Mini-MLX-Mixed

## Resumen

SOV-Omni-1-Mini-MLX-Mixed es una conversión a formato MLX con cuantización mixta del modelo SOV-Omni-1-Mini de Salesforce, publicada por el usuario Sawfwair. El modelo original es un modelo omni multimodal (audio y texto) de tipo ultravox, orientado a tareas de audio-a-texto con capacidad de tool calling. Esta versión empaqueta los pesos para el runtime nativo `mere.run`, reduciendo el almacenamiento de pesos de 62,77 GB en BF16 a 21,82 GB mediante cuantización selectiva.

El modelo acepta voz en inglés y texto como entrada, y devuelve texto o llamadas estructuradas a herramientas. Con 6.280.241.468 parámetros totales, se posiciona en la gama media de modelos multimodales, adecuado para despliegue local en hardware Apple Silicon de gama alta. La relevancia actual radica en la posibilidad de ejecutar un modelo de audio con tool calling de forma local, sin depender de APIs en la nube.

La conversión conserva el tokenizador, la plantilla de chat y la configuración del snapshot original de Salesforce. La licencia Apache 2.0 del modelo base se mantiene en esta redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultravox (decoder Gemma con encoder Whisper y proyector de audio) |
| Parametros totales | 6.280.241.468 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización afín por grupos de 64 (group-64 affine): Q6 en proyecciones de atención y en las proyecciones feed-forward de las dos primeras y dos últimas capas; Q4 en el resto de proyecciones feed-forward; Q8 en el embedding de tokens y la cabeza de salida (tied); BF16 en los 491 tensores de Whisper y del proyector de audio, y en los pesos de normalización |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Ultravox: un encoder de audio basado en Whisper que transforma la señal de voz en representaciones, un proyector que las alinea con el espacio del decoder, y un decoder de tipo Gemma que genera la salida de texto. Esta conversión concreta no entrena el modelo, sino que transforma los pesos del checkpoint original de Salesforce a un formato MLX con cuantización mixta por capas, optimizada para el runtime `mere.run`.

La cuantización aplicada es selectiva: las capas más sensibles (atención, primeras y últimas capas feed-forward, embedding y cabeza de salida) reciben mayor precisión (Q6 y Q8), mientras que las capas intermedias feed-forward usan Q4. Los componentes de audio (Whisper y proyector) se mantienen en BF16 para preservar la calidad de la percepción de voz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento y comprensión de voz en inglés, con salida de texto.
- Generación de texto a partir de entrada de audio o de texto.
- Tool calling / function calling con argumentos estructurados exactos.
- Razonamiento aritmético sobre contenido hablado.
- Recuerdo multi-turno en conversaciones con audio.
- Manejo de audio que cruza la ventana de 30 segundos de Whisper (según la validación local del autor).
- Robustez ante ruido añadido en el audio (según los casos de prueba del autor).
- API compatible con OpenAI para chat con contenido de audio.
- Interfaz CLI para procesar archivos de audio.

## Casos de uso

- Asistentes de voz locales: el modelo puede transcribir y responder preguntas habladas en inglés directamente en un Mac con Apple Silicon, sin enviar audio a servicios externos, gracias a su runtime MLX nativo.
- Automatización de atención al cliente por voz: integrado en un pipeline de telefonía, puede comprender la consulta del usuario y emitir una llamada a herramienta para consultar un pedido o abrir un ticket.
- Dictado con comandos estructurados: el tool calling permite convertir instrucciones habladas en llamadas JSON exactas para sistemas de gestión, reduciendo errores de formato.
- Análisis de reuniones y notas de voz: con el manejo de audio superior a 30 segundos, puede procesar grabaciones y extraer información o acciones a partir de la voz.
- Control por voz de aplicaciones de escritorio: la API compatible con OpenAI facilita la integración en herramientas existentes que ya consumen ese formato.
- Prototipado e investigación en multimodalidad: al ser una conversión abierta con licencia Apache 2.0, sirve para experimentar con modelos de audio en entornos locales y comparar precisiones de cuantización.
- Procesamiento por lotes de audio en local: mediante el CLI se pueden procesar archivos WAV de forma automatizada en un equipo de sobremesa.

## Benchmarks y rendimiento

El autor publica una validación local con seis casos de voz en inglés (aritmética, identificador corregido, recuerdo multi-turno, argumentos exactos de herramienta, ruido añadido y audio que cruza la ventana de 30 segundos de Whisper). Los tiempos son la mediana de seis peticiones en bucle caliente sobre un Mac Apple Silicon de 128 GiB.

| Metrica | Salesforce BF16 | Sawfwair mixed |
|---|---:|---:|
| Almacenamiento de pesos empaquetados | 62,77 GB | 21,82 GB |
| Decodificacion en caliente | 7,50 tokens/s | 16,10 tokens/s |
| Tiempo hasta el primer token en caliente | 0,57 s | 0,70 s |
| Casos de voz superados | 6/6 | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta conversión. Las puntuaciones publicadas por Salesforce corresponden al modelo original.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos empaquetados ocupan 21,82 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible para cargar el modelo.
- Hardware validado: Mac Apple Silicon con 128 GiB de memoria unificada (entorno de las pruebas del autor).
- GPU: el formato MLX está orientado a Apple Silicon; no se ha validado en GPU NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Cabe en consumer hardware de Apple Silicon de gama alta (por ejemplo, configuraciones con 32 GB o más de memoria unificada, aunque no se especifica el mínimo exacto).
- Despliegue: runtime `mere.run` con soporte del loader SOV-Omni; API compatible con OpenAI y CLI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 16,10 tokens/s de decodificación en caliente y 0,70 s hasta el primer token en el hardware de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SOV-Omni-1-Mini-MLX-Mixed (esta ficha) | 6,28 B | no disponible | safetensors MLX | Apache 2.0 | Cuantización mixta, runtime mere.run, solo inglés |
| SOV-Omni-1-Mini (Salesforce, BF16) | 6,28 B | no disponible | safetensors | Apache 2.0 | Modelo base original, 62,77 GB, 7,50 tokens/s en la prueba del autor |
| Alternativas de audio-a-texto con tool calling | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para otros idiomas.
- Es una conversión de pesos, no un modelo reentrenado: hereda los sesgos y limitaciones del SOV-Omni-1-Mini original de Salesforce.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tool calling con argumentos que deben ser exactos.
- La ventana de audio de Whisper es de 30 segundos; el manejo de audio más largo depende de la lógica del runtime y solo se ha validado en un caso concreto.
- Requiere el runtime `mere.run` con el loader SOV-Omni; no es compatible con otros motores de inferencia estándar.
- La validación es limitada: seis casos de prueba, insuficientes para garantizar robustez en producción.
- La cuantización Q4/Q6 puede degradar ligeramente la precisión respecto al BF16 original en tareas no cubiertas por las pruebas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validación externa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base de Salesforce.

## Enlaces

- Hugging Face: https://huggingface.co/Sawfwair/SOV-Omni-1-Mini-MLX-Mixed
- Modelo base: https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini
- Checkpoint de referencia de Salesforce (revisión fijada): https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini/tree/7afe5258479f60e3a1f00d44070fd8ced82f3bb4
- Guía del runtime mere.run: https://github.com/sawfwair/mere-run/blob/0723a1835f1289d518b403af59aef17e891a389d/docs/runtime/sov-omni.md
- Script de conversión: https://github.com/sawfwair/mere-run/blob/0723a1835f1289d518b403af59aef17e891a389d/scripts/convert-sov-omni-mlx.py
- Manifiesto de conversión: MERERUN_CONVERSION.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
