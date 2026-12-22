# shadowclark/emberai-roleplay-4b

## Resumen

EmberAI Roleplay 4B es un adaptador LoRA para el modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario shadowclark. Su proposito es especializar el modelo base en generacion de roleplay conversacional para EmberAI, una aplicacion de chat con personajes autoalojada. El adaptador produce respuestas en tercera persona con acciones narrativas y dialogo entre comillas, evita el uso de negrita en Markdown y no habla ni actua en nombre del usuario.

El modelo se distribuye en dos formatos: un adaptador LoRA (PEFT) con tokenizer y plantilla de chat, y un archivo GGUF cuantizado en Q4_K_M de aproximadamente 2,7 GB, listo para Ollama y llama.cpp. El repositorio ocupa 2,8 GB y la licencia declarada es Apache-2.0, en linea con el modelo base.

Su relevancia actual es limitada pero concreta: demuestra que es posible afinar un modelo de 4B en una GPU de portatil de 6 GB mediante QLoRA de 4 bits, y ofrece un ejemplo reproducible de entrenamiento, evaluacion y despliegue con Ollama para un caso de uso muy especifico como es el roleplay de personajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base Qwen3-4B-Instruct-2507 tiene aproximadamente 4.000 millones; el adaptador tiene 33.030.144 parametros entrenables, un 0,81 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8192 tokens configurados en Ollama; entrenado con un limite de secuencia de 896 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador PEFT se distribuye sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El adaptador se construyo sobre Qwen/Qwen3-4B-Instruct-2507, un transformer de la familia Qwen3. El metodo de ajuste fue QLoRA de 4 bits ejecutado en una GPU de portatil de 6 GB. La configuracion LoRA usa rango 16, alpha 16, rsLoRA, dropout 0 y 33.030.144 parametros entrenables, lo que representa el 0,81 % del total del modelo base.

Los datos de entrenamiento consisten en 650 filas: una muestra sembrada de 550 filas (314 pares de preguntas y respuestas de personaje procedentes de `xywang1/OpenCharacter` Synthetic-Dialogue, 120 de `Undi95/andrijdavid_roleplay-conversation-sharegpt` y 116 de PIPPA) mas 25 filas escritas a mano repetidas 4 veces. El prompt utilizado es el system prompt de roleplay de EmberAI en formato ChatML. El entrenamiento se ejecuto en 180 pasos de optimizador repartidos en 5 etapas (76, 8, 54, 20 y 22), con batch de 1 fila por dispositivo y acumulacion de gradiente 2. La tasa de aprendizaje alcanzo un pico de 2e-4 en la etapa 1, con reinicios de schedule coseno en las etapas reanudadas (picos aproximados de 1,25e-4, 1,1e-4, 4,8e-5 y 2,9e-5). El total registrado es de 273.112 tokens de entrada y una perdida media por paso de 1,297 (perdida final en el ultimo paso: 0,2183).

El autor documenta un problema conocido de entrenamiento: el codigo de reanudacion repetia el inicio del orden de datos en cada etapa reanudada, de modo que el adaptador solo vio aproximadamente 152 de las 650 filas. El script `train_qlora.py` del repositorio de EmberAI ya corrige esto mediante `--step-offset`.

## Capacidades

- Generacion de texto conversacional orientada a roleplay de personajes.
- Escritura de acciones narrativas en tercera persona con dialogo entre comillas.
- Supresion del uso de negrita en Markdown en las respuestas.
- Evita hablar o actuar en nombre del usuario.
- Soporte de conversaciones multi-turno mediante la plantilla de chat ChatML incluida en el adaptador y en el GGUF.
- Capacidad multilingue limitada al ingles; no se declara soporte de otros idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chat de personajes autoalojado en EmberAI: el adaptador esta entrenado especificamente con el system prompt de roleplay de EmberAI y produce respuestas con el formato narrativo que espera la aplicacion, por lo que se integra directamente como alternativa opcional al modelo por defecto de 12B.
- Roleplay adulto privado y ficticio: el modelo esta pensado para conversaciones de ficcion entre adultos, con personajes ficticios, y su formato de acciones en tercera persona y dialogo entre comillas facilita mantener la separacion entre narrador y personaje.
- Despliegue en hardware modesto: el archivo GGUF Q4_K_M de aproximadamente 2,7 GB permite ejecutar el modelo en un portatil con GPU de 6 GB mediante Ollama, con `num_ctx 8192`, `OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0`.
- Prototipado de aplicaciones de chat con personajes: al ser un adaptador LoRA sobre un modelo base Apache-2.0, se puede cargar con PEFT y transformers para experimentar con la plantilla de chat y los parametros de muestreo recomendados (temperatura 0,85, top_p 0,92, min_p 0,06, repeat penalty 1,12, repeat_last_n 512).
- Evaluacion comparativa de tecnicas de afinado: el repositorio documenta el proceso completo (datos, hiperparametros, etapas, perdidas y evaluacion con rubrica), lo que lo convierte en un caso de estudio reproducible para QLoRA de 4 bits en GPU de consumo.
- Generacion de dialogos de ficcion para guiones o borradores narrativos: el modelo puede producir intercambios entre personajes con acciones y dialogo en un formato consistente, util como punto de partida para escritura asistida.

## Benchmarks y rendimiento

El autor publica una evaluacion con una rubrica fija de 15 casos de EmberAI. Cada caso se puntua de 0 a 6 en formato, ausencia de meta-conversacion, voz, agencia, longitud y estilo, para un maximo de 90 puntos.

| Modelo | Puntuacion |
|---|---|
| EmberAI Roleplay 4B v6 GGUF (este modelo) | 81/90 |
| EmberAI Roleplay 4B v5 (Ollama GGUF) | 76/90 |
| Baseline Ollama 8B (`huihui_ai/qwen3-abliterated:8b-v2`) | 87/90 |

El autor advierte de que se trata de una comprobacion automatica pequena con casos sinteticos y no de un estudio de preferencia humana. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB de memoria o VRAM libres para el archivo GGUF Q4_K_M (2,7 GB), mas la cache de contexto.
- GPU recomendadas: el autor indica que el entrenamiento se hizo en una GPU de portatil de 6 GB; para inferencia basta una GPU de 6 GB o superior. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en GPUs con al menos 6 GB de VRAM usando `num_ctx 8192`, `OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0`.
- Opciones de despliegue: Ollama (`ollama run hf.co/shadowclark/emberai-roleplay-4b`), llama.cpp mediante el GGUF, y PEFT con transformers para cargar el adaptador LoRA sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en rubrica EmberAI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmberAI Roleplay 4B v6 (este modelo) | Base 4B con adaptador LoRA de 33 M | 8192 tokens en Ollama; entrenado a 896 | 81/90 | Apache-2.0 | Hugging Face, GGUF y PEFT |
| EmberAI Roleplay 4B v5 | Base 4B con adaptador LoRA | No disponible | 76/90 | No disponible | Ollama GGUF |
| `huihui_ai/qwen3-abliterated:8b-v2` | 8B | No disponible | 87/90 | No disponible | Ollama |
| Modelo por defecto de EmberAI (12B de terceros) | 12B | No disponible | No disponible | No disponible | Usado por defecto en EmberAI |

La comparativa se limita a los datos publicados por el autor. El baseline de 8B obtiene una puntuacion superior (87/90 frente a 81/90) en la rubrica, aunque el modelo de 4B requiere menos memoria y puede ejecutarse en GPUs de 6 GB.

## Limitaciones y advertencias

- Uso previsto restringido a roleplay ficticio para adultos (18+); todos los personajes deben ser adultos.
- Los datos de entrenamiento incluyen contenido maduro y perturbador procedente de PIPPA; el modelo no tiene ajuste de seguridad y puede generar salidas maduras u ofensivas.
- No debe usarse para personas reales, menores ni para asesoramiento medico, legal, financiero o factual.
- La salida es probabilistica; el guardia de roles de EmberAI detecta algunas rupturas de personaje, pero no garantiza todas las respuestas.
- El adaptador se entreno con una longitud maxima de secuencia de 896 tokens; aunque el modelo base soporta contextos mayores, las respuestas por encima de 8192 tokens de contexto no estan probadas.
- El adaptador solo vio aproximadamente 152 de las 650 filas de entrenamiento debido al error de reanudacion documentado, lo que puede limitar la cobertura de estilos y personajes.
- Los datos de entrenamiento provienen de conjuntos con sus propias licencias y terminos: `xywang1/OpenCharacter` Synthetic-Dialogue (Apache-2.0), PIPPA (datos comunitarios con contenido maduro) y `Undi95/andrijdavid_roleplay-conversation-sharegpt` (sin licencia listada en su ficha). Deben revisarse antes de uso comercial o redistribucion.
- Idioma limitado al ingles; no se declara soporte de otros idiomas.
- El modelo por defecto actual de EmberAI es un modelo de terceros de 12B; este adaptador de 4B es una alternativa opcional.

## Enlaces

- Hugging Face: https://huggingface.co/shadowclark/emberai-roleplay-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset `xywang1/OpenCharacter`: https://huggingface.co/datasets/xywang1/OpenCharacter
- Dataset `Undi95/andrijdavid_roleplay-conversation-sharegpt`: https://huggingface.co/datasets/Undi95/andrijdavid_roleplay-conversation-sharegpt
- Repositorio de EmberAI (mencionado en la model card, sin URL directa en la informacion proporcionada): no disponible
- Paper, blog o demo adicionales: no disponible
