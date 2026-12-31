# TaHT07/blurnt-50m-chat-v3

## Resumen

Blurnt 50M Chat v3 es un modelo de lenguaje conversacional de 50,6 millones de parámetros entrenado desde cero por el autor TaHT07, sin partir de pesos preentrenados. Está orientado a conversación en turco e inglés y se distribuye en formato GGUF junto con su configuración de licencia Apache 2.0. El proyecto se presenta explícitamente como experimental.

El modelo resuelve un caso de uso muy acotado: generación de texto conversacional de bajo coste computacional, con un tamaño que permite ejecutarlo en hardware muy modesto, incluso en CPU, mediante Ollama o llama.cpp. Su relevancia radica en ser un ejemplo de entrenamiento completo desde cero (preentrenamiento de aproximadamente 1,5 mil millones de tokens más ajuste conversacional) en un idioma con menos recursos como el turco, combinado con inglés.

No obstante, el propio autor advierte en la model card de que el modelo falla con frecuencia en preguntas de conocimiento, especialmente en turco, y que no debe usarse como fuente fiable de información factual. Es, por tanto, un modelo de interés para experimentación y aprendizaje de pipelines de entrenamiento e inferencia, no para producción orientada a conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible el detalle de capas, dimensiones o cabezas) |
| Parametros totales | 50.608.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (existe al menos versión f16; no se detallan otras cuantizaciones) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero, sin emplear pesos preentrenados de terceros. La model card no detalla número de capas, dimensión del modelo, número de cabezas de atención ni función de activación, por lo que esos datos figuran como no disponibles.

El preentrenamiento utilizó aproximadamente 1,5 mil millones de tokens procedentes de HuggingFaceFW/fineweb-edu, HuggingFaceFW/fineweb-2 (subconjunto en turco), HuggingFaceTB/finemath, wikimedia/wikipedia (turco) y bigcode/the-stack-dedup (código con licencias permisivas). El ajuste conversacional se realizó sobre CohereLabs/aya_dataset, OpenAssistant/oasst2, databricks/databricks-dolly-15k, 3nesdeniz/turkish-daily-dialogues-5k (generado con plantilla) y ejemplos escritos a mano. No se indica en la información disponible si se aplicó RLHF, DPO u otra técnica de alineación posterior.

El formato de conversación usa etiquetas de chat tipo `<|im_start|>` y `<|im_end|>`, y el autor recomienda en Ollama una temperatura de 0,5 y una penalización por repetición de 1,15 con paradas en `<|im_end|>` y `<|endoftext|>`.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Saludos y presentación básica (el propio nombre del modelo), área donde el autor indica que se desenvuelve bien.
- Respuestas a preguntas sencillas en inglés.
- Generación de texto general a partir de una instrucción con plantilla de chat.
- Uso en entornos de inferencia ligeros (Ollama, llama.cpp) gracias al formato GGUF.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta capacidad multilingüe más allá de turco e inglés.

## Casos de uso

- Experimentación con entrenamiento desde cero: sirve como base para estudiar el efecto de un preentrenamiento de 1,5 mil millones de tokens y un ajuste conversacional sobre un modelo de 50 millones de parámetros en un idioma de recursos medios como el turco.
- Demostraciones educativas de pipelines de chat: la plantilla de chat documentada (`<|im_start|>` / `<|im_end|>`), los parámetros de muestreo recomendados y el archivo Modelfile de Ollama permiten montar una demo de extremo a extremo en minutos.
- Prototipado de interfaces conversacionales en turco: útil para probar el flujo de integración de un chatbot (entrada, contexto, generación, paradas) antes de sustituir el modelo por uno mayor, con la advertencia de no confiar en el contenido factual.
- Inferencia en hardware restringido: con unos 50,6 millones de parámetros, el modelo en GGUF f16 ocupa alrededor de 100 MB de pesos, lo que permite ejecutarlo en CPU, Raspberry Pi o portátiles sin GPU.
- Evaluación de cuantizaciones: el formato GGUF permite comparar latencia y calidad con distintos niveles de cuantización en un modelo pequeño, como banco de pruebas para metodologías de medición.
- Generación de texto de relleno o plantillas: para tareas donde no se requiere exactitud factual (texto sintético de prueba, demos de UI, generación de saludos y respuestas cortas en turco).
- Estudio de alucinación en modelos pequeños: el fallo sistemático en preguntas de conocimiento documentado por el autor lo convierte en un caso práctico para analizar límites de conocimiento y estrategias de detección de alucinaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en GGUF f16, los pesos de 50,6 millones de parámetros ocupan aproximadamente 100 MB, más el coste de la caché KV (depende del contexto, no especificado). En cuantizaciones de 4 u 8 bits, el uso sería de decenas de megabytes.
- GPU recomendadas: no se requiere GPU; el propio autor documenta el despliegue con Ollama, que puede ejecutarse en CPU. Cualquier GPU con unos pocos cientos de megabytes de VRAM libre es suficiente (por ejemplo, GPUs integradas o tarjetas de gama de entrada).
- ¿Cabe en consumer GPU? Sí, con margen amplio, en cualquier GPU de consumo moderna y en la mayoría de CPU actuales.
- Opciones de despliegue: Ollama (documentado con Modelfile en la model card), llama.cpp y, en general, cualquier runtime compatible con GGUF. No se documenta vLLM, TGI ni despliegue en servidores de alta concurrencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blurnt 50M Chat v3 | 50,6 M | no disponible | tr, en | Apache 2.0 | Hugging Face (GGUF) |
| SmolLM2-135M | 135 M | no disponible en la información | en (principalmente) | no disponible en la información | no disponible en la información |
| Qwen2.5-0.5B | 0,5 B | no disponible en la información | multilingüe (incluye inglés y otros) | no disponible en la información | no disponible en la información |

No se dispone en la información proporcionada de datos de rendimiento de los modelos citados ni de benchmarks que permitan compararlos con Blurnt 50M Chat v3; la comparativa se limita a tamaño, idiomas y licencia. No se dispone de un modelo comparable de 50 millones de parámetros en turco e inglés con datos verificables en esta búsqueda.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo responde de forma incorrecta o sin sentido con frecuencia en preguntas de conocimiento, especialmente en turco, y que no debe confiarse en ninguna información que genere.
- Riesgo alto de alucinación: se trata de un modelo de 50,6 millones de parámetros entrenado con aproximadamente 1,5 mil millones de tokens, con una capacidad de memorización factual muy limitada.
- Cobertura idiomática restringida a turco e inglés; no hay datos de calidad en otros idiomas.
- Longitud de contexto no documentada; no hay información sobre el máximo de tokens que maneja, lo que impide planificar conversaciones largas.
- Sesgos: no se documentan análisis de sesgos ni de seguridad, aunque el ajuste conversacional emplea datasets públicos como aya_dataset, oasst2 y dolly-15k, con la composición y posibles sesgos que esos datasets arrastran.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos, sin embargo, los datasets de entrenamiento tienen licencias diversas (ODC-By, CC BY-SA 3.0, CC BY 4.0, Apache 2.0) cuyas implicaciones de redistribución conviene revisar si se planea un uso comercial derivado.
- Uso en producción no recomendado: el propio autor califica el proyecto como experimental; no se documentan evaluaciones formales, benchmarks ni pruebas de robustez.
- Formato GGUF únicamente: no se documenta disponibilidad de pesos en safetensors para fine-tuning o integración en frameworks que no acepten GGUF.
- No hay soporte documentado de tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/TaHT07/blurnt-50m-chat-v3
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset bigcode/the-stack-dedup: https://huggingface.co/datasets/bigcode/the-stack-dedup
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset 3nesdeniz/turkish-daily-dialogues-5k: https://huggingface.co/datasets/3nesdeniz/turkish-daily-dialogues-5k
