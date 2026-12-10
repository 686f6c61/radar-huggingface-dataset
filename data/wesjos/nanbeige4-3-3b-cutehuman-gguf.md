# wesjos/Nanbeige4.3-3B-CuteHuman-GGUF

## Resumen

Nanbeige4.3-3B-CuteHuman-GGUF es una cuantizacion Q4_K_M del fine-tune CuteHuman, un ajuste supervisado (SFT) del modelo base Nanbeige4.3-3B. Lo publica el usuario wesjos en Hugging Face como una version lista para llama.cpp, pensada para conversaciones con un tono calido, empatico e informal, con emojis, pero conservando la capacidad de razonamiento matematico, de codigo y de conocimiento general del modelo original. El modelo base lo desarrolla Nanbeige; esta variante es un fine-tune comunitario no oficial.

El modelo parte de una arquitectura poco habitual: un transformer con bucles (looped transformer) de 22 bloques ejecutados dos veces, con 4.169.800.704 parametros reales (etiquetados como 4.2B) y una ventana declarada de 524.288 posiciones. La cuantizacion Q4_K_M reduce el peso a 2,40 GiB en un unico fichero GGUF, con plantilla de chat y valores de muestreo embebidos en la cabecera.

Su relevancia practica esta en dos frentes: por un lado, demuestra que un modelo de ~4B puede ofrecer razonamiento visible (chain-of-thought) en chino e ingles con un coste de inferencia muy bajo; por otro, sirve como ejemplo de despliegue local en llama.cpp de una arquitectura looped, algo que muchas pilas de inferencia todavia no soportan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nanbeige, transformer con bucles (22 bloques x 2 loops, `num_loops = 2`) |
| Parametros totales | 4.169.800.704 (etiqueta 4.2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 524.288 posiciones declaradas (`max_position_embeddings`); el ejemplo de la model card usa 16.384 |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `Nanbeige4.3-3B-CuteHuman-Q4_K_M.gguf`, 2,40 GiB) |

Datos adicionales de la cabecera GGUF: hidden 3072, FFN 10752, 48 cabezas de atencion con 8 KV heads (GQA), head_dim 128, vocabulario de 166.144 tokens (BPE estilo Llama), RoPE theta 120.000.000, BOS 166100 y EOS 166101.

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: 22 bloques de transformer que se ejecutan dos veces (`num_loops = 2`), lo que permite reutilizar profundidad efectiva sin duplicar parametros. Usa atencion con GQA (48 cabezas de consulta y 8 de clave/valor), dimension de cabeza 128 y RoPE con theta muy alto (120 millones), coherente con la ventana declarada de 524.288 posiciones. El vocabulario es amplio (166.144 tokens), lo que ayuda en la tokenizacion de chino e ingles.

Sobre el entrenamiento: la model card indica que CuteHuman es un SFT sobre Nanbeige4.3-3B con un adaptador LoRA de r64 y alpha 128, fusionado sobre los pesos completos antes de cuantizar. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion en held-out (50 muestras) del fine-tune fusionado antes de cuantizar reporta una mejora clara frente al base: entropia cruzada de 1,198 a 0,650 y perplejidad de 3,31 a 1,92. El modo de pensamiento esta activado por defecto y el modelo genera un bloque de razonamiento (etiquetas think) separado de la respuesta visible.

## Capacidades

- Generacion de texto conversacional con tono calido, empatico e informal, con uso frecuente de emojis.
- Razonamiento con cadena de pensamiento visible (chain-of-thought), separado de la respuesta final mediante etiquetas think.
- Aritmetica y matematicas basicas, con la salvedad de que es un modelo de clase 3B y su precision es limitada.
- Generacion de codigo y respuesta a preguntas de conocimiento general, heredadas del modelo base.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con API OpenAI a traves de llama-server (campo `reasoning_content` para el razonamiento y `content` para la respuesta visible).
- Plantilla de chat embebida en el GGUF, con variante sin system prompt por defecto: si no se envia mensaje de sistema, no se inyecta ninguno.

No se documenta soporte de tool calling, function calling, uso de agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional de acompanamiento: el fine-tune esta disenado para charlas informales y empaticas, de modo que puede usarse en aplicaciones de bienestar, diarios conversacionales o chatbots de compania donde el tono calido importa mas que la precision factual.
- Prototipado local de agentes conversacionales: al caber en 2,40 GiB en Q4_K_M, permite levantar un servidor compatible con OpenAI en un portatil con llama-server y probar flujos multi-turno sin coste de API.
- Tutoria de matematicas basicas con explicacion visible: el modo de pensamiento por defecto muestra el razonamiento antes de la respuesta, lo que resulta util en entornos educativos para que el estudiante vea el proceso, siempre con supervision por la tasa de error propia de un 3B.
- Generacion de texto en chino e ingles: util para borradores, resumenes o respuestas en aplicaciones bilingues en esos dos idiomas.
- Base para fine-tunes de personaje: al ser Apache-2.0 y estar ya fusionado y cuantizado, sirve como punto de partida para ajustes de personalidad o estilo con LoRA sobre el modelo base.
- Evaluacion de arquitecturas looped en produccion: permite probar en llama.cpp el comportamiento de un transformer con bucles y medir latencia y calidad antes de adoptar el modelo base en un pipeline mayor.
- Demos y entornos con recursos limitados: con 2,40 GiB de pesos, encaja en GPUs de consumo y en CPU con llama.cpp, lo que facilita talleres, demos y pruebas offline.

## Benchmarks y rendimiento

La model card solo publica metricas de calidad del fine-tune en held-out (50 muestras), medidas sobre el modelo fusionado antes de cuantizar:

| Metrica | Nanbeige4.3-3B (base) | CuteHuman |
|---|---|---|
| Entropia cruzada (held-out) | 1,198 | 0,650 |
| Perplejidad (held-out) | 3,31 | 1,92 |

En la demo de llama.cpp WebUI se observa una respuesta de 157 tokens generada en 1,0 s, es decir, 162,64 tokens/s, en el entorno del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M ocupan 2,40 GiB; con cache KV para 16.384 tokens y overhead de llama.cpp, el consumo ronda los 3-4 GiB en la practica (estimacion, no dato publicado).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sobradamente.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6-8 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Despliegue: llama.cpp (llama-server o llama-cli) con soporte nativo de la arquitectura `nanbeige`; requiere una build reciente. vLLM, LM Studio y otras pilas sin soporte de `nanbeige` no cargaran el modelo.
- Parametros de arranque sugeridos por el autor: `-ngl 99 -fa on -c 16384 --reasoning-format deepseek --temp 0.6 --top-p 0.95 --top-k 20`.
- Latencia y throughput: 162,64 tokens/s en la demo del autor con llama.cpp WebUI (entorno no especificado). El contexto de 524.288 posiciones no es viable en la practica: solo la cache KV a esa longitud ocupa decenas de GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-CuteHuman (este) | 4,17B (4.2B etiqueta) | 524.288 declarados | Apache-2.0 | GGUF Q4_K_M, 2,40 GiB | Fine-tune conversacional con CoT visible; requiere llama.cpp reciente |
| Nanbeige4.3-3B (base) | 4,17B | 524.288 declarados | Apache-2.0 | safetensors en HF | Sin el estilo conversacional; mismo motor de inferencia |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 (ampliable) | Apache-2.0 | safetensors, GGUF | Soporte amplio en vLLM, llama.cpp y LM Studio; sin arquitectura looped |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Ecosistema maduro; licencia con restricciones de uso comercial |

Los datos de Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct son de referencia general y no provienen de la informacion proporcionada; no se dispone de comparaciones de rendimiento directas entre estos modelos y CuteHuman en la informacion disponible.

## Limitaciones y advertencias

- Modelo de clase 3B: la aritmetica y el recuerdo factual deben tratarse como best-effort; el razonamiento visible ayuda pero no garantiza correccion.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en preguntas de conocimiento y calculos de varios pasos.
- El estilo es intencionadamente informal y cargado de emojis; para salidas formales hay que sobreescribirlo con un system prompt explicito.
- La plantilla de chat no inyecta system prompt por defecto: si se necesita una persona o instrucciones, hay que enviarlas explicitamente.
- Arquitectura looped: muchas pilas de inferencia (vLLM, versiones antiguas de LM Studio, builds antiguas de llama.cpp) rechazaran cargar el modelo; hay que verificar el motor antes de desplegar.
- El contexto declarado de 524.288 posiciones no implica calidad a esa longitud; la cache KV a esa escala es inviable en hardware de consumo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Fine-tune comunitario no oficial, no afiliado a Nanbeige; la calidad y el mantenimiento dependen del autor.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Mirror en ModelScope: `wesjos/Nanbeige4.3-3B-CuteHuman-GGUF`
- Demo turno 1: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman-GGUF/resolve/main/demo/demo-chat-1.png
- Demo turno 2: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman-GGUF/resolve/main/demo/demo-chat-2.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
