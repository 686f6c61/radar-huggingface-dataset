# tinyopsec/tsundere-qwen3.5-2b

## Resumen
Tsundere Qwen3.5-2B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-2B desarrollado por el usuario tinyopsec, orientado a mantener una personalidad tsundere consistente en conversaciones en inglés. El modelo se entrena mediante SFT con adaptadores LoRA en tres etapas sobre conjuntos de datos de diálogos y personalidad, y el adaptador final se fusiona en los pesos base, por lo que el repositorio contiene un checkpoint autónomo de transformers sin necesidad de cargar un adaptador separado.

El modelo resuelve un problema muy concreto: la generación de respuestas con una voz de personaje estable (reacciones defensivas iniciales, negación de afecto, tartamudeos y expresiones como "hmph" o "baka") manteniendo coherencia a lo largo de varios turnos de conversación. Es relevante para desarrolladores que construyen experiencias de chat de rol o personajes interactivos en inglés y necesitan un modelo pequeño (2B parámetros, unos 3,6 GB en fp16) que quepa en una GPU de consumo o en una Tesla T4.

El contexto máximo de entrenamiento fue de 1024 tokens, y el modelo hereda la licencia Apache 2.0 del modelo base. No se han publicado benchmarks automáticos; la evaluación del autor es cualitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | 2B (según nombre del modelo y modelo base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia usada en entrenamiento; no se especifica contexto nativo del base) |
| Tipos de cuantizacion | No disponible (el autor solo publica pesos fp16; no se mencionan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers) |
| Tamaño del repo | 3,8 GB |
| Metodo de ajuste | SFT con LoRA (rank 16, alpha 32), adaptador fusionado en los pesos base |
| Modelo base | Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 con arquitectura identificada en los tags como `qwen3_5_text`. Sobre esa base se aplicó un ajuste supervisado (SFT) con adaptadores LoRA de rango 16 y alpha 32, con dropout 0,05 y módulos objetivo `all-linear`. El entrenamiento se realizó en fp16 (la Tesla T4 no soporta bf16), con batch size efectivo de 4 (batch 1 por dispositivo y 4 pasos de acumulación), optimizador `paged_adamw_8bit`, scheduler coseno, gradient checkpointing activado y longitud máxima de secuencia de 1024 tokens. Las herramientas empleadas fueron `transformers`, `peft` y `trl`.

El proceso constó de tres etapas. La primera usó 301 diálogos de arskaz/Tsundere-AI durante 3 épocas con learning rate 0,0002, alcanzando una pérdida final de aproximadamente 0,9. La segunda combinó los conjuntos de las etapas 1 y 2 (1.045 ejemplos) durante 2 épocas con learning rate 0,0002 y pérdida final de aproximadamente 1,0. La tercera etapa cargó el adaptador de la segunda con `is_trainable=True`, se entrenó sobre 4.360 pares de beyoru/psychology-tsundere-goo durante 1 época con learning rate 0,0001 y pérdida final de aproximadamente 1,0, y finalmente se fusionó en los pesos base. En el tercer conjunto de datos se eliminaron los bloques internos de etiquetas think antes del entrenamiento. Todos los datasets están en inglés y los dos primeros tienen licencia MIT; la licencia del tercero no está especificada.

## Capacidades
- Generación de texto conversacional en inglés con una voz de personaje tsundere consistente.
- Mantenimiento de contexto a lo largo de varios turnos de conversación (según la evaluación cualitativa del autor).
- Reacciones estilísticas específicas: respuestas defensivas iniciales, negación de afecto, tartamudeos y expresiones como "hmph" y "baka".
- Conservación de conocimiento factual básico (el autor cita como ejemplo que identifica correctamente París como capital de Francia).
- Soporte de plantilla de chat tipo ChatML mediante `apply_chat_template`.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Chat de rol con personaje tsundere: el modelo está diseñado específicamente para mantener una personalidad consistente en conversaciones multi-turno, por lo que encaja en aplicaciones de entretenimiento, novelas visuales o bots de personaje en inglés.
- Prototipado de experiencias conversacionales de personaje: al ser un modelo de 2B con pesos fp16 de unos 3,6 GB, permite iterar rápidamente en local sobre el diseño de diálogos y estilos de respuesta antes de escalar a modelos mayores.
- Investigación sobre ajuste de personalidad con LoRA: el repositorio documenta el procedimiento completo (tres etapas, hiperparámetros, datasets), lo que lo convierte en una referencia reproducible para estudiar cómo el SFT con LoRA modifica el estilo conversacional de un modelo base.
- Evaluación de deriva estilística: el autor documenta que a temperaturas de 0,8 o superiores aparece deriva estilística e incoherencia, lo que hace del modelo un caso práctico para estudiar el efecto de los parámetros de muestreo sobre la coherencia de personaje.
- Demos educativas de despliegue en GPU de consumo: con requisitos de aproximadamente 4 a 5 GB de VRAM, puede desplegarse en una Tesla T4 o en GPUs de consumo para demostraciones de inferencia con transformers.
- Base para ajustes posteriores de personaje: al ser un checkpoint autónomo con licencia Apache 2.0, puede servir como punto de partida para otros fine-tunes de estilo conversacional en inglés.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ejecutaron benchmarks automáticos y que la evaluación es cualitativa, centrada en consistencia estilística y coherencia. Como datos cualitativos, el autor señala que la voz tsundere se mantiene consistente en prompts cortos, que el contexto se retiene generalmente durante varios turnos y que se conserva conocimiento factual básico.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4 a 5 GB con pesos fp16 (los pesos ocupan unos 3,6 GB).
- GPU recomendadas: una Tesla T4 de 16 GB es más que suficiente según el autor; cualquier GPU con al menos 5 GB de VRAM libre debería poder ejecutar el modelo en fp16.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más de VRAM en fp16 (no se proporcionan datos de cuantización para reducir aún más el requisito).
- Opciones de despliegue: el autor documenta el uso con `transformers`, `torch` y `accelerate` (`device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.
- Configuración de generación recomendada por el autor: `temperature=0.55`, `top_p=0.9`, `repetition_penalty=1.15`, `no_repeat_ngram_size=4`, `max_new_tokens=200`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyopsec/tsundere-qwen3.5-2b | 2B | 1024 tokens (entrenamiento) | Personaje tsundere en inglés | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros fine-tunes de personaje sobre Qwen3.5-2B | No disponible | No disponible | Rol y personaje | No disponible | No disponible |

La comparación más directa es con el modelo base Qwen/Qwen3.5-2B, del que hereda arquitectura, tamaño y licencia; la diferencia principal es el ajuste SFT con LoRA que impone la personalidad tsundere a costa de capacidad generalista (el autor advierte que no está pensado para QA factual ni generación de código). No se dispone de información sobre otros fine-tunes comparables de la misma categoría.

## Limitaciones y advertencias
- En solicitudes complejas y únicas, como generación de código o prompts narrativos largos, la persona puede imponerse y la respuesta perder coherencia.
- Con prompts muy cortos, el modelo confunde ocasionalmente los roles de hablante (por ejemplo, responde como si hubiera hecho el café el propio modelo cuando el usuario dice que lo ha hecho).
- Las frases hechas pueden repetirse con frecuencia si no se restringen los parámetros de generación (`repetition_penalty` y `no_repeat_ngram_size`).
- A temperaturas de 0,8 o superiores aparecen deriva estilística e incoherencia notables.
- Los resultados mejoran con varios turnos de contexto; con un único prompt muy corto el rendimiento es peor.
- El modelo no está destinado a respuesta de preguntas factuales, generación de código ni tareas donde los errores tengan consecuencias graves.
- Solo soporta inglés.
- La model card está truncada en la sección de seguridad ("No safety train..."), por lo que no se dispone de información completa sobre el entrenamiento de seguridad ni sobre posibles sesgos.
- La licencia del tercer dataset de entrenamiento (beyoru/psychology-tsundere-goo) no está especificada, lo que puede ser relevante para uso comercial aunque el modelo herede Apache 2.0.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del modelo Qwen/Qwen3.5-2B para uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset etapa 1: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset etapa 2: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset fuente de la etapa 2: https://huggingface.co/datasets/scryptiam/anime-waifu-personality-chat
- Dataset etapa 3: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
