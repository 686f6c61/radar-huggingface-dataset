# Toeda57/SaudiTravel-4B

## Resumen

SaudiTravel-4B es un modelo de lenguaje de 4.205 millones de parámetros (metadatos del Hub) desarrollado por Toeda57, especializado en geografía y turismo de Arabia Saudí. Se trata de un fine-tuning de Qwen/Qwen3.5-4B obtenido mediante la mezcla 50/50 de dos versiones ajustadas, y está orientado a responder preguntas en árabe y en inglés sobre dónde se ubica un punto de interés, a qué región pertenece una localidad y qué merece la pena visitar en ella.

El objetivo práctico es ejecutarlo de forma local, sin conexión a internet, en un ordenador personal, por lo que el autor distribuye pesos cuantizados en formato GGUF (Q4_K_M, 2,74 GB) compatibles con llama.cpp y Ollama. Su relevancia actual radica en que consigue tasas de acierto muy superiores al modelo base y a alternativas del mismo tamaño en su dominio concreto (194/210 frente a 88/210 de SAWWAH-4B y 53/210 del Qwen3.5-4B original en la tarea de localización de lugares), a cambio de una especialización estrecha y con artefactos de evaluación propios.

El modelo es solo de texto: la parte de visión de Qwen3.5-4B no está incluida. Se entrenó y probó con el modo de razonamiento desactivado (etiquetas think), y la licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, merge de dos fine-tunings 50/50) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens o superior recomendados (el system prompt ocupa unos 3.261 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 2,74 GB); no se indican otras |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); el repo completo ocupa 8,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.200 millones de parámetros, sobre el que se ha aplicado un merge 50/50 de dos versiones ajustadas. La model card no detalla si hubo RLHF o DPO, ni el número de tokens de entrenamiento, ni la composición exacta del dataset de fine-tuning. Los datasets listados en los metadatos son openai/gsm8k, CohereLabs/aya_dataset y HuggingFaceH4/ultrachat_200k, lo que sugiere que el ajuste partió de una mezcla de datos multilingües y de razonamiento matemático, aunque no se especifica cómo se combinaron.

La innovación destacable no es arquitectónica sino de especialización y de distribución: el autor incluye un system prompt (`system`) con las reglas de respuesta y una lista de hechos, un `template`, un fichero `params`, un `Modelfile` para Ollama y un presete `lmstudio_preset.json`. Además, se desactiva el modo de razonamiento (etiquetas think) del modelo base porque el entrenamiento y las pruebas se realizaron sin él. Las pruebas se hicieron con llama.cpp 1.2.0; el autor advierte de que versiones antiguas pueden no cargar modelos Qwen3.5.

## Capacidades

- Generación de texto en árabe (incluido dialecto saudí) y en inglés.
- Respuesta a preguntas de地理: ubicación de puntos de interés, región o ciudad a la que pertenece una localidad, y recomendaciones sobre qué ver en un municipio o zona.
- Soporta cuatro formulaciones de pregunta: dos en dialecto saudí, una en árabe formal y una en inglés.
- Conversación multi-turno y pregunta-respuesta (tags: conversational, question-answering).
- No incluye visión ni capacidades de imagen (la parte multimodal de Qwen3.5-4B no está presente).
- El modo de razonamiento del modelo base debe mantenerse desactivado; no se recomienda su uso.
- No hay información sobre soporte de tool calling o function calling.

## Casos de uso

- Asistente turístico offline para viajeros en Arabia Saudí: el modelo se ejecuta en local sin internet y responde en árabe dialectal o inglés sobre qué visitar en una localidad concreta, con 8.192 tokens de contexto que permiten incluir el system prompt de reglas y hechos más el histórico de la conversación.
- Punto de información en apps de guía regional: deducto a su precisión en la tarea de localización (194/210 en la prueba del autor) frente al modelo base (53/210), puede servir de fallback o componente de respuesta en una app de consulta geográfica.
- Integración en centros de recepción o museos con hardware discreto: al caber en 2,74 GB de pesos cuantizados, se despliega con Ollama o llama.cpp en un PC sin GPU dedicada o con una GPU de gama media.
- Completar bases de datos geográficas: el modelo puede generar borradores de fichas de puntos de interés (ciudad, región, qué ver) que después se revisan manualmente.
- Evaluación comparativa de modelos especializados en árabe: los ficheros de evaluación del autor (reglas de marcado y 840 respuestas) sirven como referencia para comparar modelos de tamaño similar en tareas de geografía saudí.
- Chatbot de atención al visitante en inglés y árabe: con la ventana de 8.192 tokens puede mantener conversaciones multi-turno sobre destinos, aunque el autor advierte de que el dominio fuera de geografía y viajes es mucho más débil (comida, cultura, historia, religión).

## Benchmarks y rendimiento

Resultados publicados por el autor (todos con el modo de razonamiento desactivado y, salvo indicación, con un system prompt de una línea; el modelo se evaluó antes de dos cambios menores sin variación de pesos):

**Ubicación de puntos de interés** (210 preguntas):

| Preguntas | SaudiTravel-4B | SAWWAH-4B, prompt propio | SAWWAH-4B, prompt de una línea | Qwen3.5-4B original |
|---|---|---|---|---|
| Todas (210) | 194/210 (92%) | 88/210 (42%) | 55/210 (26%) | 53/210 (25%) |
| Las 128 que no nombran el lugar | 114/128 (89%) | 40/128 (31%) | 17/128 (13%) | 18/128 (14%) |
| Recuento automático inicial (210) | 196/210 (93%) | 114/210 (54%) | 98/210 (47%) | 96/210 (46%) |

**Qué ver en una localidad** (456 respuestas por modelo, 19 localidades, cuatro formulaciones, tres repeticiones):

| Respuesta | SaudiTravel-4B | SAWWAH-4B |
|---|---|---|
| Totalmente correcta | 280/456 (61%) | 6/456 (1%) |
| Error pequeño | 163/456 (36%) | 25/456 (5%) |
| Incorrecta | 13/456 (3%) | 394/456 (86%) |
| Sin respuesta | 0/456 (0%) | 31/456 (7%) |

El autor reconoce que las preguntas las escribió él, versan sobre puntos de interés incluidos en el entrenamiento (aunque las preguntas no estaban en los datos) y que el recuento inicial con script era demasiado generoso: al revisar manualmente las respuestas, el resultado leería 194 a 88, con un escenario pesimista de 191 a 95 si todas las respuestas dudosas se asignaran en contra. No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M ocupan 2,74 GB; con 8.192 tokens de contexto y caché KV habría que prever aproximadamente 4 a 6 GB de memoria total (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no se indican modelos concretos; con `-ngl 99` (volcado completo de capas en GPU) cabe en GPUs consumer con 6–8 GB de VRAM o más (por ejemplo RTX 3060, RTX 4060, RTX 4090) y en A100/H100 con holgura.
- También funciona en CPU: el formato GGUF y llama.cpp están pensados para ejecución local sin GPU dedicada.
- Despliegue: llama.cpp (`llama-server -hf Toeda57/SaudiTravel-4B:Q4_K_M -c 8192 -ngl 99 --reasoning off`), Ollama (`ollama run hf.co/Toeda57/SaudiTravel-4B:Q4_K_M`) y LM Studio (preset incluido). Versiones antiguas de llama.cpp, Ollama y LM Studio pueden no cargar modelos Qwen3.5; el autor solo ha probado llama.cpp 1.2.0.
- Parámetros de generación recomendados: temperatura 0,2, top-p 0,8, top-k 20, repeat-penalty 1,12, presence-penalty 0,15, hasta 512 tokens de salida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en geografía saudí (localización, 210 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaudiTravel-4B | 4.205 M | 8.192+ | 194/210 (92%) | Apache-2.0 | Hugging Face (GGUF) |
| SAWWAH-4B | no disponible en la información | no disponible | 88/210 (42%) con prompt propio | no disponible | no disponible |
| Qwen3.5-4B (base) | 4B | no disponible en la información (recomendado 8.192 para este fine-tune) | 53/210 (25%) | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un experto general sobre Arabia Saudí: responde también a preguntas de comida, cultura, historia y religión, pero el autor advierte de que es mucho más débil en esas áreas.
- Riesgo de alucinación: las evaluaciones se centraron en puntos de interés del entrenamiento; en localidades o lugares no vistos el rendimiento podría degradarse, y de hecho en la prueba "qué ver" hubo un 36% de respuestas con pequeños errores.
- Hay que usar obligatoriamente el fichero `system` como system prompt, porque contiene las reglas de respuesta y la lista de hechos con la que se midió el rendimiento; los resultados bajo "Outside geography and travel" se obtuvieron con él.
- El system prompt consume unos 3.261 tokens, por lo que se recomienda una ventana de 8.192 tokens o superior.
- El modo de razonamiento debe desactivarse explícitamente (`--reasoning off` en llama.cpp), ya que puede activarse por sí solo.
- Solo texto: no se incluye la parte de imagen de Qwen3.5-4B.
- Las preguntas de evaluación las escribió el autor y tratan sobre lugares presentes en el entrenamiento; los resultados podrían no transferirse a otras regiones o dominios.
- No se ha probado en Ollama ni en LM Studio por parte del autor.
- Licencia Apache-2.0: permite uso comercial y modificaciones, con las obligaciones habituales de atribución y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Toeda57/SaudiTravel-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- System prompt: https://huggingface.co/Toeda57/SaudiTravel-4B/blob/main/system
- Plantilla de conversación: https://huggingface.co/Toeda57/SaudiTravel-4B/blob/main/template
- Fichero de parámetros: https://huggingface.co/Toeda57/SaudiTravel-4B/blob/main/params
- Modelfile para Ollama: https://huggingface.co/Toeda57/SaudiTravel-4B/blob/main/Modelfile
- Script de ejemplo: https://huggingface.co/Toeda57/SaudiTravel-4B/tree/main/examples
- Reglas de marcado de la evaluación: https://huggingface.co/Toeda57/SaudiTravel-4B/blob/main/eval/landmarks/RULES.md
- Respuestas y marcas de la evaluación: https://huggingface.co/Toeda57/SaudiTravel-4B/blob/main/eval/landmarks/all_840_answers.csv
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
