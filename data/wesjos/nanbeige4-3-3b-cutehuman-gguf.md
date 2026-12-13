# wesjos/Nanbeige4.3-3B-CuteHuman-GGUF

## Resumen

Nanbeige4.3-3B-CuteHuman-GGUF es una cuantización Q4_K_M en formato GGUF del fine-tune CuteHuman, un ajuste supervisado (SFT) sobre el modelo base Nanbeige/Nanbeige4.3-3B. Lo publica el usuario wesjos en Hugging Face como contribución de la comunidad, sin afiliación con Nanbeige. El objetivo del fine-tune es dotar al modelo de un registro conversacional cálido, empático y coloquial, con uso intensivo de emojis, sin sacrificar las capacidades de razonamiento matemático, código y conocimiento del modelo base, que expone mediante cadenas de pensamiento visibles.

El modelo base emplea una arquitectura de transformer "looped" (con bucles recurrentes sobre los bloques) de 22 bloques aplicados dos veces, con 4.169.800.704 parámetros reales según safetensors (etiquetados como 4.2B), atención con GQA (48 cabezas de consulta y 8 de clave/valor, dimensión de cabeza 128) y un vocabulario de 166.144 tokens estilo Llama. La ventana de contexto declarada es de 524.288 posiciones, aunque el propio autor advierte que se trata de `max_position_embeddings` y no de una garantía de calidad a esa longitud.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura de transformer con bucles (que rompe la compatibilidad con muchas pilas de inferencia), un fine-tune de personalidad conversacional y un empaquetado GGUF listo para llama.cpp con plantilla de chat y parámetros de muestreo embebidos. Es una opción práctica para quien quiera un modelo pequeño (2,40 GiB en Q4_K_M) con razonamiento visible y tono humano, ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (`nanbeige`), 22 bloques × 2 bucles (`num_loops = 2`) |
| Parametros totales | 4.169.800.704 (etiqueta 4.2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 posiciones declaradas (`max_position_embeddings`); el ejemplo del autor usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (`general.file_type = 15`) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `Nanbeige4.3-3B-CuteHuman-Q4_K_M.gguf`, 2,40 GiB) |

Otros datos técnicos del encabezado GGUF: dimensión oculta 3072, FFN 10752, RoPE con theta = 120.000.000, tokens BOS/EOS 166100/166101, tokenizador BPE estilo Llama con 166.144 entradas.

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer con bucles: 22 bloques que se aplican dos veces (`num_loops = 2`), lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Usa atención con GQA (48 cabezas de consulta, 8 de clave/valor, `head_dim` 128), dimensiones ocultas de 3072 y FFN de 10752, con RoPE de theta elevado (120.000.000) para soportar contextos largos. El vocabulario es de 166.144 tokens con tokenizador BPE estilo Llama.

El fine-tune CuteHuman se realizó mediante SFT sobre un LoRA de rango 64 y alpha 128, que posteriormente se fusionó sobre los pesos completos del modelo base antes de la cuantización. La model card reporta la evaluación en held-out (50 muestras) medida sobre el fine-tune fusionado antes de cuantizar: la entropía cruzada baja de 1,198 a 0,650 y la perplejidad de 3,31 a 1,92. No se detalla el volumen ni la composición del dataset de SFT, ni si hubo etapas de RLHF o DPO adicionales. La cuantización Q4_K_M se generó a partir de los pesos fusionados y el GGUF incluye la plantilla de chat de entrenamiento (variante "sin system prompt por defecto") y los parámetros de muestreo por defecto (`temp 0.6 / top_p 0.95 / top_k 20`).

## Capacidades

- Generación de texto conversacional con un registro cálido, empático y coloquial, con uso intensivo de emojis.
- Razonamiento con cadena de pensamiento visible: el modo "thinking" está activado por defecto y la respuesta contiene un bloque de razonamiento (en chino, según el ejemplo de la model card) más la respuesta visible.
- Razonamiento aritmético y matemático de nivel 3B, con el razonamiento separado de la respuesta final.
- Generación de código y conocimiento general heredados del modelo base.
- Separación de razonamiento y respuesta mediante `--reasoning-format deepseek` en llama.cpp, que expone el campo `reasoning_content` en la API compatible con OpenAI.
- Soporte de conversaciones multi-turno y cambio de rol dentro de una misma sesión (por ejemplo, primero aritmética y después role-play).
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Compañero conversacional de escritorio: el modelo está afinado explícitamente para un tono humano y empático, por lo que encaja en aplicaciones de chat personal o de acompañamiento donde se busca cercanía en lugar de formalidad, ejecutándose localmente en un solo archivo de 2,40 GiB.
- Asistente educativo con razonamiento visible: al exponer la cadena de pensamiento separada de la respuesta, permite mostrar al estudiante el proceso de resolución de un problema aritmético antes del resultado, útil en tutoría de matemáticas de nivel básico.
- Prototipado rápido de chatbots con llama.cpp: la plantilla de chat y los parámetros de muestreo están embebidos en el GGUF, de modo que `llama-server` arranca con `--jinja` y sirve una API compatible con OpenAI sin configuración adicional.
- Role-play y simulación de personajes: el fine-tune mantiene la capacidad de cambiar de rol dentro de una conversación, lo que sirve para demos de agentes conversacionales con personalidad definida mediante un system prompt explícito.
- Generación de código asistida en local: hereda del modelo base la capacidad de código y puede integrarse en editores o scripts mediante la API OpenAI-compatible de `llama-server`, con la ventaja de no requerir conexión externa.
- Evaluación de arquitecturas con bucles: investigadores interesados en transformers recurrentes pueden usar este GGUF como caso práctico para medir latencia y calidad en hardware de consumo, con un throughput reportado de 162,64 t/s en el ejemplo del autor (llama.cpp WebUI).
- Base para nuevos fine-tunes: al ser Apache-2.0 y estar disponible en GGUF, sirve como punto de partida para ajustes ligeros orientados a otros dominios o idiomas.

## Benchmarks y rendimiento

La model card solo reporta métricas de calidad del fine-tune en held-out (50 muestras), medidas sobre el modelo fusionado antes de cuantizar:

| Metrica | Nanbeige4.3-3B (base) | CuteHuman |
|---|---|---|
| Entropia cruzada (held-out) | 1,198 | 0,650 |
| Perplejidad (held-out) | 3,31 | 1,92 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

En cuanto a rendimiento de inferencia, el ejemplo de la model card reporta 157 tokens en 1,0 s (162,64 t/s) para una respuesta en llama.cpp WebUI con el alias `nanbeige43-cute`, sin especificar el hardware empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,40 GiB; con overhead de contexto y caché KV, un presupuesto de 4-6 GiB es razonable para contextos moderados (el ejemplo usa `-c 16384`). A la longitud máxima declarada de 524.288 posiciones, el propio autor advierte que la caché KV sola ocupa decenas de GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GiB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para el modelo cuantizado; en el extremo profesional, A100 y H100 lo ejecutan con holgura y permiten contextos mucho mayores.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GiB o más, y también en CPU mediante llama.cpp (más lento).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `-ngl 99`, `-fa on`, `--reasoning-format deepseek`). El autor advierte que muchas pilas de inferencia (vLLM, versiones de LM Studio sin soporte `nanbeige`) rechazarán cargar el modelo por su arquitectura con bucles; es necesario comprobar el soporte del motor antes de desplegar.
- Latencia y throughput: 162,64 t/s reportados en el ejemplo del autor (hardware no especificado); la latencia por respuesta de 157 tokens fue de 1,0 s en ese mismo ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-CuteHuman-GGUF | 4,17B | 524.288 declarados | Apache-2.0 | GGUF Q4_K_M, 2,40 GiB | Fine-tune conversacional con razonamiento visible; requiere llama.cpp reciente |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17B | 524.288 declarados | Apache-2.0 | Pesos completos en Hugging Face | Sin el tono conversacional; misma arquitectura con bucles |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 nativos (128K con RoPE) | Apache-2.0 | Safetensors, GGUF, múltiples cuantizaciones | Amplio ecosistema y soporte en vLLM, TGI y Ollama; sin razonamiento visible por defecto |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community License | Safetensors, GGUF | Licencia con restricciones de uso comercial; soporte universal en motores de inferencia |

La comparativa con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct se ofrece como referencia de categoría (modelos de ~3B); no se dispone de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clase 3B: la aritmética y el recuerdo factual deben tratarse como best-effort; el razonamiento visible ayuda pero no garantiza corrección.
- El estilo es intencionadamente coloquial y cargado de emojis; para salidas formales o estrictas hay que sobreescribirlo con un system prompt.
- La arquitectura con bucles implica que builds antiguos de llama.cpp y muchas pilas de inferencia (vLLM, versiones de LM Studio sin soporte `nanbeige`) rechazarán cargar el modelo; hay que verificar el motor antes de desplegar.
- La cifra de 524.288 posiciones es `max_position_embeddings`, no una garantía de calidad a esa longitud; la caché KV a ese tamaño ocupa decenas de GB.
- Idiomas soportados limitados a inglés y chino; no se documenta rendimiento en castellano.
- Riesgo de alucinación inherente a los modelos de este tamaño, especialmente en conocimiento factual.
- Es un fine-tune no oficial de la comunidad, sin afiliación con Nanbeige; la licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base.
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Demo de chat 1: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman-GGUF/resolve/main/demo/demo-chat-1.png
- Demo de chat 2: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman-GGUF/resolve/main/demo/demo-chat-2.png
