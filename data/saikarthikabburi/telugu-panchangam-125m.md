# saikarthikabburi/telugu-panchangam-125m

## Resumen

Telugu Panchangam 125M es un modelo de lenguaje de 122,7 millones de parámetros desarrollado por saikarthikabburi, entrenado desde cero sobre 6.000 millones de tokens y afinado para responder preguntas sobre el Panchangam telugu (పంచాంగం), el calendario astronómico y religioso usado en Andhra Pradesh y Telangana. El modelo sigue la arquitectura de Llama (RMSNorm, RoPE, SwiGLU, atención con query grouping y embeddings compartidos) y acepta preguntas en telugu, inglés y telugu romanizado, como "repu rahukalam eppudu?".

Su planteamiento es deliberadamente híbrido: el modelo no calcula por sí mismo las horas del Panchangam, sino que emite una llamada a herramienta (tool call) con la fecha, la ciudad y los campos solicitados; un motor de cálculo externo (incluido en el repositorio de GitHub del proyecto, no en el descarga de Hugging Face) resuelve los tiempos y el modelo convierte ese resultado en una respuesta en lenguaje natural. Esta separación entre razonamiento y cálculo reduce las alucinaciones de fechas y horas, un problema típico en modelos pequeños.

Es relevante como ejemplo de modelo de dominio entrenado desde cero con recursos muy limitados (un único GPU A40 alquilado, 20 h 40 min de preentrenamiento) y por su enfoque de function calling estricto para un caso de uso cultural concreto. Es hermano mayor del modelo telugu-panchangam-44m, afinado sobre las mismas conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM: RMSNorm, RoPE, SwiGLU, grouped-query attention, embeddings compartidos |
| Parametros totales | 122.708.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en float16 safetensors; carga en float32) |
| Idiomas soportados | telugu (te), inglés (en) y telugu romanizado |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (float16) |
| Capas / anchura | 16 capas, 768 de anchura, 12 cabezas de consulta y 4 de clave/valor, feed-forward de 2.304 |
| Tokenizador | byte-level BPE, 16.384 tokens, entrenado para el proyecto |
| Modelo base | saikarthikabburi/telugu-125m-base |
| Datasets | ai4bharat/sangraha, wikimedia/wikipedia |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo Llama, escrito y entrenado en PyTorch puro y posteriormente convertido al formato Llama. Usa RMSNorm, RoPE, SwiGLU, grouped-query attention (12 cabezas de query y 4 de clave/valor) y embeddings compartidos entre entrada y salida. Cuenta con 16 capas y 2.304 unidades de feed-forward. Según el autor, el modelo convertido elige el mismo siguiente token que el original en cada paso de las 145 respuestas de test, lo que indica pérdida nula en la conversión.

El entrenamiento se dividió en dos fases. Primero, preentrenamiento desde cero sobre 6.000 millones de tokens en 20 h 40 min usando un único NVIDIA A40 alquilado (el modelo resultante es telugu-125m-base). Después, afinado con unas 45.000 conversaciones generadas de pregunta, llamada a herramienta y respuesta, durante 1 época a una tasa de aprendizaje de 1e-4, mezclando texto de preentrenamiento en cada paso para no perder capacidades lingüísticas. No se menciona uso de RLHF ni DPO. Las fuentes de datos declaradas son ai4bharat/sangraha y wikimedia/wikipedia.

## Capacidades

- Generación de texto en telugu, inglés y telugu romanizado.
- Llamada a herramienta (tool calling / function calling) mediante un token especial `<|tool_call|>` y salida en JSON (por ejemplo `{"date":"tomorrow","city":"hyderabad","fields":["rahu_kalam"]}`).
- Resolución de preguntas sobre horas y fechas del Panchangam (rahukalam y otros campos) apoyándose en el motor externo.
- Interpretación de expresiones temporales relativas ("repu", "tomorrow") y de nombres de ciudad.
- Rechazo de preguntas cuando no debe responder o cuando la petición está fuera de dominio (capacidad "declines when it should").
- Conversación breve de cortesía (small talk) sin invocar la herramienta.
- Formato de chat basado en plantilla (`apply_chat_template`) con roles system, user, tool_call y tool_result.
- No dispone de visión, audio, razonamiento multi-paso general ni conversaciones largas de múltiples turnos: el autor indica que maneja una pregunta cada vez, no un chat extenso.

## Casos de uso

- Consulta ciudadana del Panchangam diario: una aplicación móvil o web puede mostrar el rahukalam, las horas auspiciosas y la fecha telugu del día a partir de una pregunta en telugu, inglés o telugu romanizado. El modelo traduce la pregunta cotidiana en una llamada estructurada al motor, y este devuelve los tiempos exactos.
- Asistente de voz o bot para templos y comercios locales: integrado detrás de un widget de chat o de un bot de mensajería, responde en segundos a preguntas del tipo "¿cuándo es el siguiente rahukalam en Hyderabad?" sin necesidad de GPU de gran tamaño.
- Planificación de ceremonias y eventos familiares: el modelo permite consultar ventanas de tiempo favorables para matrimonios, pujas u otras ceremonias en 15 ciudades cubiertas (13 en Andhra Pradesh y Telangana, más Chennai y Bengaluru), con la advertencia de verificar con un sacerdote o un Panchangam impreso.
- Integración en pipelines de agentes con tool calling: al seguir un protocolo estricto de llamada a herramienta en JSON, puede formar parte de un agente mayor que componga varias herramientas (calendario, geolocalización, notificaciones) y use el Panchangam como una de ellas.
- Prototipado y educación sobre modelos de dominio: sirve como referencia docente para enseñar cómo se entrena un modelo pequeño desde cero y cómo se separa el cálculo determinista del lenguaje natural.
- Investigación en modelos de bajo recursos para lenguas índicas: su tamaño (122,7 M) y su entrenamiento en un solo A40 lo convierten en un punto de partida reproducible para experimentos de preentrenamiento y afinado en telugu.
- Evaluación de calidad de function calling en modelos pequeños: el conjunto de 145 preguntas del autor y la comparación con Gemma 4 E2B lo hacen útil como banco de pruebas de la fiabilidad de las llamadas a herramienta en modelos de menos de 1.000 millones de parámetros.

## Benchmarks y rendimiento

El autor publica resultados sobre 145 preguntas escritas a mano (ninguna usada en entrenamiento) frente al modelo 44M y a Gemma 4 E2B (5,1 B) afinado sobre las mismas conversaciones:

| Métrica | Este modelo (125M) | telugu-panchangam-44m | Gemma 4 E2B (5,1B) |
|---|---:|---:|---:|
| Respuesta correcta (119 preguntas con respuesta) | 89% | 82% | 92% |
| Rechaza cuando debe (16 preguntas) | 88% | 69% | 94% |
| Small talk sin llamar a herramienta (10 preguntas) | 80% | 100% | 100% |
| Las 145 resueltas correctamente | 128 (88%) | 118 (81%) | 134 (92%) |
| 300 preguntas de validación generadas, formulaciones vistas / no vistas | 96% / 94% | 95% / 92% | 94% / 91% |

No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la información disponible. El autor advierte que las categorías pequeñas varían varios puntos por pregunta y que las preguntas las escribió él mismo.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, unos 245 MB solo de pesos; con caché KV para 1.024 tokens y el runtime de PyTorch, el consumo real estará en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU moderna de consumo sirve; el modelo se entrenó en un NVIDIA A40 y puede ejecutarse en RTX 4090, RTX 3090, RTX 3060 o incluso en GPU integradas con suficiente memoria.
- Cabe con holgura en GPU de consumo (RTX 3060 12 GB, RTX 4060, RTX 4090) y también en CPU, dado su tamaño.
- Opciones de despliegue: transformers (probado por el autor), llama.cpp u Ollama tras convertir los pesos a GGUF, vLLM si se sirve con TGI/endpoints compatibles (el modelo está etiquetado como endpoints_compatible y text-generation-inference). El motor del Panchangam es externo y debe ejecutarse en Python.
- Latencia y throughput: no disponibles; el modelo no precisa hardware de gama alta y se espera una latencia de milisegundos por token en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (145 preguntas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| telugu-panchangam-125m | 122,7 M | 1.024 | 128/145 (88%) | CC BY-SA 4.0 | Hugging Face, repo GitHub |
| telugu-panchangam-44m | ~44 M | no disponible | 118/145 (81%) | no disponible | Hugging Face |
| Gemma 4 E2B fine-tuned (5,1 B) | ~5,1 B | no disponible | 134/145 (92%) | no disponible | Hugging Face |
| telugu-125m-base (sin afinado) | 122,7 M | 1.024 | no disponible | no disponible | Hugging Face |

El modelo 125M queda por debajo de Gemma 4 E2B en precisión, pero con una diferencia muy inferior a la existente en tamaño (40 veces menos parámetros). Frente al 44M del mismo autor mejora en 7 puntos porcentuales en respuestas correctas y en 19 puntos en rechazo adecuado, pero empeora en small talk (80% frente a 100%).

## Limitaciones y advertencias

- El modelo no conoce el Panchangam: sin el motor de cálculo del proyecto GitHub, no deben fiablemente confiarse las fechas u horas que genere.
- Puede malinterpretar una pregunta y responder con confianza; el autor documenta confusiones entre amanecer y atardecer y la lectura de "Christmas" como el día de hoy. Recomienda mostrar la llamada a la herramienta junto a la respuesta.
- A veces llama a la herramienta ante small talk ("Good evening!" provocó el recálculo de las horas del día) y a veces rechaza preguntas sencillas con errores tipográficos.
- Puede sustituir una ciudad que no conoce por otra cercana y conocida (por ejemplo, Ongole por Hyderabad): conviene validar la ciudad en la llamada a la herramienta.
- El motor cubre solo 15 ciudades (13 de Andhra Pradesh y Telangana, más Chennai y Bengaluru).
- El Panchangam varía entre tradiciones y editores: las horas deben verificarse con un sacerdote o con un Panchangam impreso antes de usarlas en una ceremonia.
- No es un modelo de conversación general: fue preentrenado sobre texto web y no recibió entrenamiento de seguridad, por lo que la salida libre puede ser incorrecta u ofensiva.
- El contexto de 1.024 tokens limita las conversaciones a una pregunta por turno; no está pensado para chat extenso.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que condiciona su uso comercial en productos propietarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saikarthikabburi/telugu-panchangam-125m
- Modelo base: https://huggingface.co/saikarthikabburi/telugu-125m-base
- Modelo hermano 44M: https://huggingface.co/saikarthikabburi/telugu-panchangam-44m
- Ajuste de Gemma 4 E2B para comparación: https://huggingface.co/saikarthikabburi/telugu-panchangam-gemma4-e2b
- Proyecto GitHub con el motor de cálculo: https://github.com/abburisaikarthik/telugu-panchangam-llm
- Dataset ai4bharat/sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
