# ray0rf1re/hyperNix.4.0.2-nano

## Resumen

hyperNix.4.0.2-nano es un modelo de generación de texto de 3,48 millones de parámetros, desarrollado por el usuario ray0rf1re dentro del proyecto HyperNix (Blaze Industries). Se trata de un modelo de escala extrema entrenado desde cero con una librería propia denominada HyperNix (hypernix.wrap) y afinado posteriormente como modelo conversacional a partir de su checkpoint base hyperNix.4.0.2-nano-core.

El modelo está diseñado como experimento de investigación sobre modelos de lenguaje muy pequeños: el objetivo no es competir en capacidad general, sino explorar hasta dónde llega un transformer de ~3,5 M de parámetros en tareas de chat, aritmética simple y generación de funciones Python triviales. Su relevancia para desarrolladores es sobre todo metodológica y educativa: documenta de forma inusualmente completa el proceso de entrenamiento (presupuesto de tokens, hiperparámetros, tiempos, hardware, curvas de pérdida) en un entorno doméstico con una sola GPU GTX 1080.

El modelo usa un formato de chat ChatML con ventana de contexto de 1.664 tokens, está entrenado solo en inglés y se distribuye bajo la licencia MITNC-1.0 del proyecto MITNC. La stage de ajuste conversacional consumió 35.995.648 tokens y 169 pasos en 1,6 horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer, implementación propia en librería HyperNix 0.73.3) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 1.664 tokens |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en fp32; el repo no documenta cuantizaciones) |
| Idiomas soportados | englés (en) |
| Licencia | MITNC-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (formato nativo HyperNix); existe copia en formato Transformers con trust_remote_code |

## Arquitectura y entrenamiento

El modelo pertenece a la familia HyperNix0xV3, una arquitectura de tipo transformer definida por el propio framework HyperNix, que se carga mediante `hypernix.wrap.from_pretrained`. No se documentan en la información disponible detalles sobre capas, cabezas de atención, dimensiones ocultas ni activaciones. La ventana de contexto declarada es de 1.664 tokens, coherente con el presupuesto de entrenamiento de 212.992 tokens por paso (128 secuencias de 1.664, aproximadamente).

El entrenamiento de esta etapa de chat consistió en 169 pasos, 35.995.648 tokens procesados, 1,6 horas en una NVIDIA GeForce GTX 1080 de 8 GB en fp32, con el optimizador PressureCookerV7 (momentum en fp32 y LR máximo de 0,0004). La pérdida en held-out bajó de 3,707 a 3,386, y el loss se calcula solo sobre los tokens del asistente. Los datos, todos en streaming, se reparten en: 4.000.256 tokens de datos personalizados generados con `hypernix402.py` (aritmética, datos numéricos, identidad y funciones Python pequeñas), 401.024 tokens de 1.500 citas de Abirate/english_quotes convertidas en turnos de chat, 31.239.936 tokens de HuggingFaceTB/smoltalk2 y 354.432 tokens de scryptiam/anime-waifu-personality-chat. El modelo padre recibió además entrenamiento sobre fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1. No se menciona RLHF, DPO ni ninguna técnica de alineación.

## Capacidades

- Generación de texto y conversación multi-turno en inglés con formato ChatML.
- Aritmética elemental y listas de operaciones simples (por ejemplo, sumas de dos operandos), de forma inconsistente.
- Generación de funciones Python muy cortas y memorización de plantillas de código.
- Reproducción de citas literarias (contenido de english_quotes) en formato de turno de chat.
- Adopción de persona de asistente mediante prompts de sistema (los prompts sugeridos están en CHAT_FORMAT.md).
- Respuesta a preguntas sobre su propia identidad (Nombre del modelo, tamaño y autor).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de visión, audio ni modalidades distintas a texto.
- No dispone de modo de razonamiento explícito (etiquetas think) ni de decodificación especulativa documentada.
- No dispone de capacidades multilingües declaradas: solo inglés.

## Casos de uso

- Aprendizaje y demostración de pipelines de entrenamiento desde cero: por ejemplo, usar las curvas de pérdida y los logs de TensorBoard del repo para enseñar cómo un modelo de 3,5 M de parámetros completa un ciclo SFT en una GPU de 8 GB.
- Pruebas de integración del framework HyperNix: el modelo sirve como carga mínima para validar `hypernix.wrap.from_pretrained`, generación con `repetition_penalty` y el tokenizador antes de escalar a checkpoints mayores.
- Investigación sobre efectos del sobreentrenamiento en modelos diminutos: con 35,99 M de tokens para 3,48 M de parámetros (más de 10 tokens por parámetro), permite estudiar memorización frente a generalización en aritmética y hechos numéricos.
- Evaluación comparativa de herramientas del ecosistema: sus resultados publicados con lm-evaluation-harness (acc_norm) en HellaSwag, ARC-E, ARC-C y PIQA permiten validar harness y scripts ArithMark-4 en entornos locales.
- Generación de personajes sintéticos en demos interactivas: gracias al afinado con scryptiam/anime-waifu-personality-chat, se puede montar una demo de chatbot de personalidad en CPU o GPU antigua, con las limitaciones evidentes de la calidad de salida.
- Banco de pruebas de seguridad y robustez en modelos sin alineación: al declarar el autor que no hay safety tuning, sirve como caso base para medir sesgos, alucinación y loops degenerativos en modelos mínimos.
- Prototipado de plantillas de chat ChatML: sirve para depurar tokenizadores, stop tokens (IDs 2 y 0) y formateo de conversaciones antes de migrar a un modelo de mayor tamaño.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card son zero-shot, en float32, ejecutados con lm-evaluation-harness (métrica acc_norm) y los scripts de ArithMark de AxiomicLabs, todos en local mediante `hypernix.wrap`.

| Modelo | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-4 | AM-3 | AM-2 |
|---|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano | n/a | 26,99 | 33,46 | 22,10 | 53,70 | n/a | 28,70 | n/a |
| hyperNix.4.0.1-nano-core | n/a | 26,83 | 31,36 | 21,42 | 53,70 | n/a | 27,80 | n/a |
| hyperNix.4-nano | n/a | 26,41 | 31,99 | 22,10 | 55,06 | n/a | 29,20 | n/a |
| hyperNix.4.0.2-nano-core | 3,69 | 26,81 | 32,45 | 20,90 | 53,21 | n/a | 28,80 | n/a |
| hyperNix.4.0.2-nano | 4,71 | 27,05 | 31,44 | 20,82 | 54,95 | n/a | 30,00 | n/a |

Los valores son cercanos al azar en HellaSwag, ARC y PIQA, coherentes con un modelo de 3,5 M de parámetros. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks equivalentes en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan aproximadamente 14 MB (3.481.172 × 4 bytes); con estado de activaciones y ventana de 1.664 tokens, la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: el propio autor usó una NVIDIA GeForce GTX 1080 de 8 GB para el entrenamiento; para inferencia son suficientes iGPUs, GPUs de portátil o incluso CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060, RTX 4090 o GPUs integradas modernas, y en CPU con i7-7700 o equivalente.
- Opciones de despliegue: librería HyperNix 0.73.3 (`hypernix.wrap`) y, mediante la copia ray0rf1re/hyperNix.4.0.2-nano-hf, el formato Transformers con `trust_remote_code=True`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato de cómputo es el entrenamiento (169 pasos en 1,6 horas sobre GTX 1080).
- Ajuste de muestreo obligatorio en la práctica: temperatura 0,7, top-p 0,9 y, según el autor, repetition penalty cercana a 1,15 para mitigar bucles repetitivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyperNix.4.0.2-nano | 3,48 M | 1.664 | HellaSwag 27,05; PIQA 54,95; AM-3 30,00 | MITNC-1.0 | Hub (ray0rf1re) |
| hyperNix.4.0.2-nano-core | no disponible | no disponible | HellaSwag 26,81; PIQA 53,21; AM-3 28,80 | MITNC-1.0 | Hub (ray0rf1re) |
| hyperNix.4-nano | no disponible | no disponible | HellaSwag 26,41; PIQA 55,06; AM-3 29,20 | MITNC-1.0 (según la familia) | Hub (ray0rf1re) |
| hyperNix.4.0.1-nano | no disponible | no disponible | HellaSwag 26,99; PIQA 53,70; AM-3 28,70 | MITNC-1.0 (según la familia) | Hub (ray0rf1re) |

No se dispone de comparaciones con modelos de tamaño similar ajenos a la familia HyperNix en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación diminuto: el propio autor advierte de que se deben esperar datos erróneos, código roto y aritmética incorrecta. En los ejemplos de la model card, "12 + 30" se responde como "66" y la función de Fibonacci generada contiene expresiones matemáticas sin sentido.
- Tendencia a bucles y degeneración: sin repetition penalty (en torno a 1,15) el modelo se repite; incluso con ella, los ejemplos muestran texto corrupto y mezcla de caracteres no ingleses.
- Riesgo alto de alucinación: la ventana de 1.664 tokens y el tamaño de 3,5 M hacen inviable el conocimiento factual fiable; no se recomienda su uso en aplicaciones que requieran precisión.
- Sesgos conocidos: no se documentan análisis de sesgo; el modelo no tiene safety tuning y se ha afinado con datos de chat de temática anime/waifu y citas literarias, lo que puede condicionar su estilo de respuesta.
- Limitaciones de idioma: solo está entrenado en inglés; no debe esperarse calidad en castellano ni en otros idiomas.
- Restricciones de licencia: MITNC-1.0 (etiqueta "other" en el Hub). La información disponible incluye el enlace al texto de la licencia (MITNC-1.0, proyecto MITNC, repositorio the-shop/mitnc), pero no detalla sus condiciones; antes de uso comercial es imprescindible revisar LICENSE.
- Entorno de ejecución: requiere la librería HyperNix 0.73.3, un framework propio con adopción muy reducida; la ruta opcional en Transformers necesita `trust_remote_code=True`, lo que implica ejecutar código del autor.
- El prompt debe respetar el formato ChatML y los stop tokens (IDs 2 y 0, o las cadenas `<|im_end|>` y `<|endoftext|>`; el autor sugiere detener también en `<|im_start|>`). No usa BOS.
- Advertencia de producción: el repo tiene 0 descargas y 0 likes en el momento de la ficha, y su tamaño declarado es 0,0 GB; no hay mantenimiento ni garantías documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano
- Checkpoint base (core): https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core
- Copia en formato Transformers: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-hf
- Modelo padre de la etapa de preentrenamiento citado: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Dataset HuggingFaceTB/smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset scryptiam/anime-waifu-personality-chat: https://huggingface.co/datasets/scryptiam/anime-waifu-personality-chat
- Dataset Abirate/english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
- Documentación de formato de chat (CHAT_FORMAT.md) y ejemplos: disponibles en el propio repositorio de Hugging Face del modelo.
