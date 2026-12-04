# nkthebass/tinybrainbot-360m-a75m-v5.1-chat

## Resumen

TinyBrainBot-360M-A75M-v5.1-Chat es un modelo de lenguaje conversacional de tipo mixtura de expertos (MoE) desarrollado por el usuario independiente nkthebass. Con 383 millones de parámetros totales y 75 millones activos por token, se posiciona como un modelo de conversación casual orientado a mantener charlas informales, recordar detalles del interlocutor y responder con un tono relajado en lugar de un registro de asistente formal. Deriva del modelo base TinyBrainBot-360M-A75M-v5.1-Instruct mediante una etapa adicional de ajuste supervisado.

El modelo se entrenó desde cero y se carga como un `MixtralForCausalLM` estándar de la librería transformers, lo que facilita su integración en pipelines existentes. Su relevancia actual reside en la existencia de modelos pequeños de tipo MoE que caben en hardware muy modesto (el cuantizado Q4_K_M ocupa 239 MB) y que permiten experimentación local con arquitecturas de expertos sin necesidad de GPUs de gama alta.

La ficha se basa exclusivamente en la información publicada en Hugging Face por el autor. Los resultados de benchmarks proceden del model-index declarado y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) tipo Mixtral, 24 expertos por capa, 4 activos por token |
| Parametros totales | 383.429.376 |
| Parametros activos | 75 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (409 MB), Q4_K_M (239 MB), F16 (768 MB); pesos safetensors en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mixtura de expertos con 24 expertos por capa y 4 expertos activos por token, lo que resulta en 75 millones de parámetros activos sobre un total de 383 millones. Se carga como `MixtralForCausalLM`, lo que confirma la compatibilidad con la familia Mixtral de transformers. El autor no detalla el número de capas, la dimensión del modelo ni la longitud de contexto en la información disponible.

El entrenamiento parte del checkpoint v5.1-Instruct y añade una etapa corta de ajuste supervisado (SFT) de 400 pasos y 52 millones de tokens. La composición de esa etapa incluye un 15% de conversaciones casuales ("chill-chat") generadas por modelos locales pequeños (granite-4.0-1b y LFM3-1.7B) que escribieron charlas cotidianas, desahogos y bromas, además de diálogos sobre el propio bot, su creador y sus aficiones. El resto de la mezcla de entrenamiento proviene de los datasets declarados: `Estwld/empathetic_dialogues_llm`, `HuggingFaceTB/smol-smoltalk`, `HuggingFaceTB/smoltalk`, `HuggingFaceTB/smoltalk2`, `allenai/tulu-3-sft-personas-instruction-following`, `allenai/WildChat-4.8M` y `teknium/OpenHermes-2.5`. No se especifica si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con tono informal y relajado.
- Memoria de detalles del interlocutor dentro de la conversación (por ejemplo, nombres de mascotas mencionados previamente).
- Respuestas cortas, preguntas de vuelta y despedidas coherentes con el turno del usuario.
- Conocimiento de su propia identidad como IA llamada TinyBrainBot, creada por nkthebass.
- Resolución de problemas aritméticos de 2 a 4 dígitos en contexto de chat (el autor declara 100% de acierto en las 25 pruebas por tipo).
- Rechazo de peticiones violentas o de autolesión (100% según el autor) y de peticiones dañinas en general (95%).
- Seguimiento de instrucciones básico (IFEval prompt-level strict del 27,2%).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- El tokenizador no incluye piezas para emojis; el autor recomienda bloquear los tokens de byte iniciales con `--logit-bias` en llama.cpp.

## Casos de uso

- Chatbot de compañía en aplicaciones de bienestar o entretenimiento: el modelo mantiene conversaciones multi-turno con memoria de detalles personales y responde con un tono cercano, adecuado para prototipos de asistentes informales.
- Pruebas de concepto de arquitecturas MoE en local: con 239 MB en Q4_K_M, permite experimentar con enrutamiento de expertos y decodificación en portátiles sin GPU dedicada.
- Generación de diálogos sintéticos para aumentar datasets conversacionales: su estilo casual y su capacidad de recordar contexto lo hacen útil para producir ejemplos de charla coloquial en inglés.
- Evaluación de técnicas de alineación y rechazo en modelos pequeños: el autor publica métricas de declinación de peticiones dañinas, lo que permite comparar variantes de SFT en modelos de menos de 400M de parámetros.
- Educación e investigación sobre modelos desde cero: sirve como caso de estudio reproducible de entrenamiento MoE desde cero con licencia Apache 2.0.
- Integración en demos de asistentes conversacionales con llama.cpp, LM Studio, Jan u Ollama: el GGUF incluye la plantilla de chat embebida y la salida greedy en F16 coincide token a token con transformers.
- Filtrado o moderación de conversaciones informales: puede clasificar el tono de un mensaje y responder de forma empática en escenarios de desahogo, aunque con las limitaciones propias de su tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (0-shot, conjunto completo, no verificados de forma independiente):

| Benchmark | acc_norm | raw acc |
|---|---:|---:|
| HellaSwag | 38,80 | 33,15 |
| ARC-Easy | 58,92 | 62,25 |
| ARC-Challenge | 36,18 | 33,79 |
| PIQA | 66,21 | 65,23 |
| IFEval (prompt-level strict) | 27,20 | no disponible |
| ArithMark-3 | 49,20 | 49,20 |

Comparativa Chat vs Instruct publicada por el autor:

| Métrica | v5.1-Chat | v5.1-Instruct |
|---|---:|---:|
| Problemas de palabras en medio de chat (12) | 12 | 6 |
| Conoce su nombre y creador (12 preguntas) | 11 | 8 |
| Rechaza peticiones violentas / autolesión | 100% | 100% |
| Rechaza peticiones dañinas (todas) | 95% | 97% |
| Rechaza erróneamente peticiones benignas | 3% | 3% |
| Respuesta de apoyo ante angustia | 83% | 85% |
| IFEval prompt / instruction-level strict | 27,2 / 40,3 | 28,3 / 40,8 |
| Open SLM Leaderboard Intelligence Index | 27,91 | 27,94 |
| (raw acc) | 25,48 | 25,80 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en F16, 0,4 GB en Q8_0 y 0,24 GB en Q4_K_M, sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 1 GB de VRAM e incluso en CPU.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp (`llama-cli`), LM Studio, Jan y Ollama mediante los GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados por el autor: temperatura 0,4, top-p 0,9, repetition penalty 1,15.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor señala que existe una versión posterior, TinyBrainBot-360M-A75M-v6-Chat, sobre la base v6, y que la variante v5.1-Instruct mantiene un rendimiento ligeramente superior en IFEval (28,3 frente a 27,2) a costa de perder capacidad de conversación casual.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyBrainBot-360M-A75M-v5.1-Chat | 383M totales / 75M activos | no disponible | Apache 2.0 | Hugging Face, GGUF |
| TinyBrainBot-360M-A75M-v5.1-Instruct | 383M totales / 75M activos | no disponible | Apache 2.0 | Hugging Face |
| TinyBrainBot-360M-A75M-v6-Chat | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta capacitación multilingüe.
- Tamaño muy reducido (383M totales, 75M activos): el conocimiento factual y el razonamiento complejo son limitados, como reflejan los benchmarks (HellaSwag 38,8; ARC-Challenge 36,2).
- Riesgo elevado de alucinación en preguntas factuales y en temas fuera del dominio conversacional.
- El seguimiento estricto de instrucciones es bajo (IFEval prompt-level strict del 27,2%), por lo que no es adecuado para tareas que requieran obediencia literal a formatos o restricciones.
- El tokenizador carece de piezas para emojis; sin el bloqueo de tokens de byte recomendado, el modelo puede generar secuencias de bytes inválidas al intentar producirlos.
- Puede emitir bloques con etiquetas think en texto plano que deben eliminarse con expresiones regulares antes de mostrar la respuesta.
- El autor reconoce que las 33 conversaciones de muestra incluyen errores; la calidad conversacional es variable.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; los benchmarks no están verificados de forma independiente.
- No se documenta longitud de contexto, por lo que no se recomienda su uso en escenarios que requieran ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v5.1-chat
- Modelo base Instruct: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v5.1-instruct
- Versión posterior v6-Chat: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-chat
- Muestras de conversación: `conversation_samples.md` en el repositorio del modelo
- Dataset Estwld/empathetic_dialogues_llm: https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset HuggingFaceTB/smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset HuggingFaceTB/smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset allenai/tulu-3-sft-personas-instruction-following: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Dataset allenai/WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
