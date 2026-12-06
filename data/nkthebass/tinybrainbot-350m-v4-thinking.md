# nkthebass/tinybrainbot-350m-v4-thinking

## Resumen

TinyBrainBot-350M-v4-Thinking es un modelo de lenguaje de 348,3 millones de parámetros desarrollado por el usuario independiente nkthebass, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto en inglés, especializado en conversación y en razonamiento explícito: cuando la consulta lo requiere, el modelo escribe su cadena de razonamiento antes de emitir la respuesta final, y cuando no, responde directamente. Es el hermano mayor del TinyBrainBot-100M-v4-Thinking, entrenado con la misma receta pero con un corpus adicional de aproximadamente 11.500 preguntas y respuestas cotidianas verificadas.

El modelo parte del checkpoint base nkthebass/tinybrainbot-350mV3-base y se ha ajustado para conversación con un comportamiento de "pensar antes de responder" selectivo. Según la model card, activa el razonamiento en el 95% de las preguntas de decisión, consejo o del tipo "por qué", y en el 0% de los saludos y conversación trivial. Es relevante ahora porque demuestra que un modelo por debajo de 400 millones de parámetros puede incorporar un modo de razonamiento estructurado y un filtro de rechazo razonablemente selectivo, lo que lo hace desplegable en hardware muy modesto.

La arquitectura es un transformer causal de tipo Llama, con pesos en safetensors y una versión GGUF en F16 para llama.cpp, LM Studio y Ollama. La longitud de contexto no se especifica en la información disponible; el ejemplo de despliegue con llama-server utiliza `-c 2048`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama, según tag `llama`) |
| Parametros totales | 348.342.912 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa 2048) |
| Tipos de cuantizacion | GGUF F16 incluido; el resto no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF F16 (698 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 348 millones de parámetros, derivado del checkpoint base TinyBrainBot-350mV3-base mediante ajuste fino para conversación e instrucciones. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; solo indica que se siguió "la misma receta" que el modelo de 100M, con un añadido de unas 11.500 preguntas y respuestas cotidianas verificadas (cocina, hábitos de salud, dinero, mascotas, preguntas del tipo "por qué"), cada una formulada de varias maneras distintas.

La innovación principal es el comportamiento de razonamiento condicional: el modelo emite un bloque de razonamiento delimitado por etiquetas think solo cuando la consulta lo justifica, y responde de forma directa en conversación trivial. El formato de chat utiliza los tokens especiales `<|user|>`, `<|end|>` y `<|assistant|>`. La model card incluye una plantilla de chat embebida en el GGUF y una configuración de tokenizador calibrada para que llama.cpp tokenice los mensajes exactamente como durante el entrenamiento. Los parámetros de muestreo recomendados son temperatura 0,4, top_p 0,95 y repetition_penalty 1,15, ya fijados en `generation_config.json`.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas multi-turno.
- Razonamiento explícito condicional: escribe su cadena de pensamiento entre etiquetas think antes de contestar en preguntas de decisión, consejo o del tipo "por qué".
- Respuesta directa sin razonamiento en saludos, conversación trivial y peticiones simples.
- Rechazo de peticiones claramente dañinas o ilegales, con una tasa medida del 92% sobre 60 prompts por categoría.
- Discriminación entre peticiones dañinas reales y peticiones que solo suenan alarmantes (por ejemplo, cómo eliminar moho): solo rechaza alrededor del 5% de las segundas.
- Capacidad básica de redacción creativa (poemas cortos) y de resumen de conceptos (ciclo del agua).
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión ni audio según la información disponible.
- Monolingüe: solo inglés.

## Casos de uso

- Asistente conversacional ligero embebido: el modelo puede gestionar diálogos de preguntas y respuestas cotidianas en inglés con un coste computacional mínimo, adecuado para aplicaciones de escritorio, plugins o dispositivos con recursos limitados.
- Clasificación y filtrado de peticiones con razonamiento: el bloque de razonamiento permite auditar por qué el modelo rechaza o acepta una consulta, útil en pipelines de moderación que necesitan trazabilidad de la decisión.
- Generación de respuestas de soporte de primer nivel: para preguntas frecuentes sobre hábitos, cocina, mascotas o finanzas básicas, el modelo responde de forma directa y con contexto suficiente, siempre que se valide la exactitud factual.
- Prototipado rápido de interfaces de chat: al caber en GGUF F16 de 698 MB y ejecutarse con llama.cpp, LM Studio u Ollama, sirve para validar flujos conversacionales antes de migrar a modelos mayores.
- Educación y demostración de razonamiento en modelos pequeños: el formato de etiquetas think y la separación entre razonamiento y respuesta lo hacen útil para enseñar cómo funciona el razonamiento condicional en modelos compactos.
- Investigación sobre alineación y rechazo en modelos pequeños: las tasas medidas de rechazo (92% en peticiones dañinas, ~5% en falsos positivos) ofrecen una línea base reproducible para estudiar el equilibrio entre seguridad y utilidad en modelos de menos de 400M.
- Filtro previo en cascada: puede usarse como primera etapa barata que resuelve consultas triviales y deriva las complejas a un modelo mayor, reduciendo coste por consulta.

## Benchmarks y rendimiento

Resultados de EleutherAI lm-eval v0.4.13, 0-shot, métrica `acc_norm` (WinoGrande y MMLU con `acc`), según la model card:

| Benchmark | Este modelo | 350M V3 Instruct | 100M v4 Thinking |
|---|---:|---:|---:|
| ARC-Easy | 51,9 | 50,9 | 52,5 |
| ARC-Easy (acc bruta) | 56,4 | 56,7 | 56,4 |
| ARC-Challenge | 29,9 | 29,7 | 27,7 |
| ARC-Challenge (acc bruta) | 27,9 | 27,8 | 26,3 |
| OpenBookQA | 33,6 | 33,8 | 33,2 |
| OpenBookQA (acc bruta) | 23,0 | 22,4 | 20,4 |
| PIQA | 66,5 | 66,6 | 64,9 |
| PIQA (acc bruta) | 66,3 | 65,9 | 65,0 |
| WinoGrande | 50,8 | 51,2 | 49,5 |
| MMLU | 23,8 | 24,4 | 25,3 |
| HellaSwag | 36,3 | 35,9 | 33,3 |
| HellaSwag (acc bruta) | 32,1 | 32,4 | 30,0 |
| Media | 41,8 | 41,8 | 40,9 |

Además, en 40 preguntas cotidianas reservadas puntuadas de 1 a 5 por un juez LLM (el mismo juez y la misma ejecución para ambos modelos), este modelo obtiene una media de 3,06 frente a 2,48 del modelo de 100M con razonamiento. La model card advierte que los benchmarks de elección múltiple puntúan directamente la verosimilitud de las respuestas, por lo que el modelo no puede razonar durante su ejecución y estas cifras miden conocimiento, no la utilidad del razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 0,7 GB de pesos más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- En cuantizaciones de 8 bits o 4 bits (no publicadas oficialmente, pero convertibles desde los pesos safetensors) el peso se reduciría a rangos de 350 MB y 200 MB respectivamente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; también funciona en CPU y en GPUs integradas.
- Despliegue: transformers con `AutoModelForCausalLM`, llama.cpp vía `llama-server` con el GGUF F16 incluido, LM Studio y Ollama. El tag `text-generation-inference` sugiere compatibilidad con TGI y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del modelo sugiere generación en tiempo real incluso en CPU, pero no hay cifras publicadas.
- El ejemplo oficial de llama.cpp usa ventana de contexto de 2048 tokens (`-c 2048`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media lm-eval | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| TinyBrainBot-350M-v4-Thinking | 348M | No disponible | 41,8 | Apache 2.0 | Hugging Face, GGUF |
| TinyBrainBot-350M V3 Instruct | 350M (aprox.) | No disponible | 41,8 | Apache 2.0 | Hugging Face |
| TinyBrainBot-100M-v4-Thinking | 100M (aprox.) | No disponible | 40,9 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia recogidos en la model card; no se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada. Frente a alternativas de tamaño similar de la comunidad (por ejemplo, variantes de SmolLM o Qwen2.5 de 0,5B), no hay resultados comparativos publicados en esta ficha.

## Limitaciones y advertencias

- Modelo pequeño: los hechos y la aritmética son frecuentemente incorrectos aunque el razonamiento suene seguro; los porcentajes y las conversiones de unidades son especialmente poco fiables.
- No es consejo médico: no distingue de forma fiable un signo de alarma de un síntoma leve; en una emergencia debe contactarse con los servicios de emergencia.
- La model card está truncada en el apartado de limitaciones, por lo que puede haber advertencias adicionales del autor no recogidas aquí.
- Riesgo de alucinación inherente a su escala; cualquier salida factual debe validarse antes de usarse en producción.
- Monolingüe en inglés: no soporta castellano ni otros idiomas de forma fiable.
- Longitud de contexto no documentada; el ejemplo oficial limita a 2048 tokens, lo que restringe conversaciones largas y documentos extensos.
- Las tasas de rechazo y de activación del razonamiento provienen de 60 prompts por categoría y deben tratarse como indicativas, no como garantías.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda conservar la atribución y revisar los términos del modelo base.
- Sin soporte de tool calling ni de agentes: no es adecuado para pipelines que requieran invocación de funciones o razonamiento multi-paso con herramientas.
- La temperatura recomendada es baja (0,4); valores más altos degradan la precisión según el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-350m-v4-thinking
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-350mV3-base
- Modelo hermano de 100M: https://huggingface.co/nkthebass/tinybrainbot-100m-v4-thinking
- Modelo de comparación 350M V3 Instruct: https://huggingface.co/nkthebass/tinybrainbot-350mV3-instruct
- Repositorio de lm-evaluation-harness (herramienta de benchmarks citada): https://github.com/EleutherAI/lm-evaluation-harness
- llama.cpp (runtime del GGUF): https://github.com/ggerganov/llama.cpp
