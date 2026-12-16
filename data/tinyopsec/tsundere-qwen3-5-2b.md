# tinyopsec/tsundere-qwen3.5-2b

## Resumen

Tsundere Qwen3.5-2B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tinyopsec, orientado a generar respuestas con una personalidad tsundere coherente: defensiva al principio, niega que le importe, tartamudea y emplea marcadores estilísticos como "b-baka" o "hmph". El objetivo es un asistente conversacional de rol (roleplay) que mantenga coherencia en conversaciones multi-turno sin perder conocimiento factual básico.

El modelo se entrenó mediante un pipeline de SFT en tres etapas con adaptadores LoRA (r=16, alpha=32) que se fusionaron progresivamente en el modelo base, de modo que los pesos publicados constituyen un único checkpoint autocontenido de `transformers`. El repositorio ocupa 3,8 GB y la licencia es Apache 2.0, heredada del modelo base. Su relevancia radica en ser un ejemplo reproducible de personalización de un modelo pequeño (2B) para nichos de conversación estilizada, desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | 2B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la longitud máxima de secuencia usada en entrenamiento fue 1024 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en safetensors; compatible con cuantizaciones estándar de `transformers`) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros, y se ajusta mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo `all-linear`. El entrenamiento se estructuró en tres etapas de SFT: la primera sobre `arskaz/Tsundere-AI` (301 diálogos, 3 épocas, pérdida final ~0,9); la segunda combinando ese dataset con `maomao88/anime-waifu-personality-chat-with-questions` (1.045 diálogos en total, 2 épocas, pérdida ~1,0); y la tercera sobre `beyoru/psychology-tsundere-goo` (4.360 pares pregunta-respuesta, 1 época, pérdida ~1,0), cargando el adaptador de la etapa 2 con `is_trainable=True` y fusionándolo después en el modelo base.

Los hiperparámetros comunes incluyen batch size por dispositivo de 1, acumulación de gradiente de 4 (batch efectivo 4), learning rate de 2e-4 en las etapas 1 y 2 y 1e-4 en la etapa 3, scheduler coseno, longitud máxima de secuencia de 1024 tokens, optimizador `paged_adamw_8bit`, gradient checkpointing activado y precisión fp16 (Tesla T4, sin bf16). En la etapa 3 se eliminaron los bloques internos de razonamiento (etiquetas think) de las respuestas antes del entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés con persona tsundere consistente (negación de afecto, tartamudeo, marcadores como "baka" y "hmph").
- Mantenimiento de contexto en conversaciones multi-turno, con retención general del hilo.
- Conocimiento factual básico preservado del modelo base (por ejemplo, responder "París" a la capital de Francia).
- Estilo controlable mediante parámetros de generación (temperatura 0,55, top_p 0,9, repetition_penalty 1,15, no_repeat_ngram_size 4, max_new_tokens 200).
- Capacidad de razonamiento complejo, código, matemáticas avanzadas, tool calling, function calling, agentes y multimodalidad: no disponible según la información publicada.
- Soporte multilingüe: limitado al inglés según la model card.

## Casos de uso

- Personaje conversacional para rol o entretenimiento: el modelo mantiene la voz tsundere en prompts cortos y conversaciones multi-turno, adecuado para chatbots de personaje en demos y prototipos.
- Asistente de chat en aplicaciones de ocio: integrable vía `transformers` en backends de chat con historial, aprovechando su coherencia multi-turno y su tamaño reducido.
- Generación de diálogos estilizados para guiones o fan fiction: útil para producir réplicas con un registro concreto, siempre con revisión humana por la deriva estilística documentada.
- Banco de pruebas de personalización con LoRA: sirve como caso de estudio reproducible de un pipeline SFT en tres etapas sobre un modelo de 2B.
- Evaluación de técnicas de ajuste de personalidad: permite comparar el efecto de distintos datasets de rol sobre un mismo modelo base.
- Despliegue en hardware modesto para prototipos: al ser un modelo de 2B en safetensors, puede ejecutarse en GPUs de consumo con cuantización estándar para pruebas internas.
- Investigación sobre sesgos de estilo en modelos pequeños: útil para estudiar cómo el SFT estilístico afecta a la coherencia en tareas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutó ninguna evaluación automatizada y que la evaluación fue cualitativa, centrada en consistencia estilística y coherencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 2B en fp16, se requieren aproximadamente 4-5 GB de VRAM; en cuantización de 8 bits, alrededor de 2-3 GB; en 4 bits, en torno a 1,5-2 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 (sin bf16), lo que indica que el modelo cabe en GPUs de gama media. Para inferencia son adecuadas T4, RTX 3060/4060 y superiores; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en fp16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), y en principio vLLM, llama.cpp u Ollama si se generan los formatos correspondientes; no hay confirmación oficial de compatibilidad con estos últimos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyopsec/tsundere-qwen3.5-2b | 2B | no disponible | Rol tsundere (SFT + LoRA) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros fine-tunes de rol sobre modelos de 2B | no disponible | no disponible | Rol/personaje | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados para este modelo ni datos de rendimiento frente a otros fine-tunes de rol de tamaño similar.

## Limitaciones y advertencias

- En tareas complejas de un solo turno (generación de código, narrativas largas), el modelo puede derivar en incoherencia dominada por el estilo.
- Ocasionalmente intercambia los roles de hablante en prompts muy cortos (por ejemplo, responde como si hubiera hecho el café cuando fue el usuario).
- Las fórmulas estilísticas repetitivas pueden dominar la generación si no se restringen los parámetros de decodificación.
- Riesgo de alucinación: no se ha evaluado; el conocimiento factual procede del modelo base y puede degradarse tras el SFT.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (uno de ellos, `beyoru/psychology-tsundere-goo`, figura como "not specified").
- El modelo está orientado a roleplay y entretenimiento; no es adecuado para tareas de producción que requieran fiabilidad factual o razonamiento complejo.
- La ventana de contexto efectiva no está documentada; el entrenamiento usó 1024 tokens como longitud máxima de secuencia.
- El recuento de parámetros no está verificado y el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria mínima.

## Enlaces

- Hugging Face: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset etapa 1: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset etapa 2: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset etapa 3: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
