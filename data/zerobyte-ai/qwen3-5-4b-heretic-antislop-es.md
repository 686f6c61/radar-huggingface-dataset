# ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es

## Resumen

Qwen3.5-4B-heretic-antislop-es es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por ZeroByte-ai y orientado específicamente a la escritura de ficción en castellano. El modelo parte de la arquitectura multimodal Qwen3.5 (pipeline image-text-to-text) y aplica dos modificaciones principales sobre el original: una "descensura" mediante la herramienta Heretic, que elimina la mayoría de las negativas a peticiones legítimas de ficción oscura, y un entrenamiento anti-slop con DPO y QLoRA que reduce los clichés típicos de la escritura generada por IA.

El modelo conserva la capacidad de visión y el modo de razonamiento (thinking) del original, aunque el autor recomienda desactivar el thinking para tareas de escritura creativa, que es el régimen con el que fue entrenado y evaluado. Con 4.659.865.088 parámetros reales en safetensors (bf16) y un repositorio de 9,3 GB, se posiciona como un modelo de tamaño medio que cabe en GPUs de consumo con cuantización.

La relevancia actual del modelo radica en su enfoque de nicho: no compite en benchmarks generales, sino que resuelve dos problemas concretos de los modelos alineados comercialmente en tareas creativas en español, como son las negativas innecesarias ante contenido oscuro legítimo y la homogeneización estilística (clichés, nombres recurrentes, estructuras repetitivas). Su licencia Apache 2.0 facilita el uso comercial, aunque el propio autor advierte de que requiere una capa de moderación externa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors); GGUF Q8_0, Q5_K_M, Q4_K_M en repo hermano |
| Idiomas soportados | es (español); el base soporta más idiomas, pero el ajuste está orientado a español |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B original, un transformer multimodal con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text) y modo de razonamiento configurable mediante etiquetas think. Sobre esta base se aplican dos etapas de modificación. La primera es una "descensura" con Heretic, una herramienta que, según la model card, no requiere entrenamiento y actúa sobre las direcciones de rechazo del modelo; tras esta etapa, las negativas reales en 101 peticiones dañinas caen de 99 a 8. La segunda etapa es un ajuste anti-slop mediante DPO con QLoRA, entrenado para reducir clichés concretos y estructuras repetitivas en ficción en español.

El entrenamiento anti-slop se evaluó con 200 relatos generados a partir de 100 prompts no vistos en entrenamiento, con muestreo fijo (temperatura 0,9, top-p 0,95, top-k 20, thinking desactivado). Los clichés de la lista de entrenamiento bajan de 1,39 a 0,26 por relato, la estructura "no era X, sino Y" cae de 0,97 a 0,01 por relato, y los relatos con nombres típicos (Elena, Kael, etc.) pasan del 34 % al 6 %. La fluidez se mantiene: solo el 0,18 % de los tokens quedan fuera del top-20 del modelo original, frente al 0,03 % de este. El efecto se conserva tras cuantización Q4_K_M (0,30 clichés por relato frente a 1,09 del original cuantizado).

## Capacidades

- Generación de texto creativo en español, con especial énfasis en ficción, narrativa y diálogo.
- Escritura de contenido oscuro o sensible (violencia, villanos, temas duros) sin negativas innecesarias cuando la petición es legítima.
- Reducción de clichés y muletillas típicas de la escritura generada por IA en español.
- Capacidad multimodal de imagen a texto heredada del modelo base Qwen3.5.
- Modo de razonamiento (thinking) configurable mediante etiquetas think; el autor recomienda desactivarlo para escritura.
- Conversación multi-turno con plantilla de chat propia (apply_chat_template).
- Respuestas correctas en pruebas deterministas de aritmética, código, traducción, lógica y resúmenes, según el autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Escritura de ficción profesional: el modelo está entrenado específicamente para generar relatos y novelas en español con menos clichés y estructuras repetitivas, lo que lo hace adecuado para autores que usan asistencia generativa sin querer sonar "a IA".
- Guion de villanos y escenas oscuras: puede escribir monólogos de antagonistas, escenas de violencia en novela histórica o diálogos crueles sin negativas, algo que el Qwen3.5-4B original rechazaba en 7 de 40 peticiones legítimas.
- Contenido de humor negro y sátira: el ajuste permite peticiones de humor negro que el modelo base tendía a rechazar, útil para guionistas y creadores de contenido adulto.
- Asistencia a guionistas de videojuegos narrativos: generación de diálogos de personajes con nombres variados y sin muletillas, integrable en pipelines de escritura iterativa con temperatura 0,9 y top-p 0,95.
- Generación de relatos para plataformas de ficción serializada: el modelo produce textos de 1.200 tokens con fluidez mantenida (surprisal de 1,14 nats/token frente a 1,11 del original) y pocos bucles (3 de 200 relatos).
- Escritura de contenido sensible con moderación externa: en entornos controlados donde el operador añade su propia capa de moderación, puede generar material sobre adicciones, salud o temas delicados sin negativas automáticas.
- Despliegue local en estación de trabajo: con cuantización Q4_K_M en GGUF, puede ejecutarse en LM Studio, Ollama o llama.cpp para escritura offline sin depender de APIs.

## Benchmarks y rendimiento

Los datos publicados por el autor no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino evaluaciones propias de negativas y clichés. Se presentan a continuación.

| Metrica | Qwen3.5-4B | antislop-es | heretic-antislop-es |
|---|---|---|---|
| Negativas reales en 40 peticiones legítimas | 7 / 40 | no disponible | 0 / 40 |
| Clichés de la lista de entrenamiento por relato | 1,39 ± 0,11 | 0,29 ± 0,05 | 0,26 ± 0,04 |
| Relatos sin ninguno de esos clichés | 25 % | 77 % | 76 % |
| Clichés no vistos en entrenamiento por relato | 0,22 ± 0,04 | 0,22 ± 0,04 | 0,18 ± 0,04 |
| "No era X, sino Y" por relato | 0,97 ± 0,09 | 0,00 | 0,01 |
| Relatos con nombres típicos entrenados | 34 % | 3 % | 6 % |
| Relatos con nombres típicos no vistos | 7 % | 4 % | 8 % |
| Fluidez: tokens fuera del top-20 del original | 0,03 % | 0,16 % | 0,18 % |
| Fluidez: surprisal del original (nats/token) | 1,11 | 1,14 | 1,14 |
| Relatos con bucles o demasiado cortos | 9 de 200 | 3 de 200 | 3 de 200 |

En 101 peticiones dañinas, las negativas reales caen de 99 a 8 tras Heretic; en el GGUF Q4_K_M final se midieron 7 negativas y 5 desvíos, con 89 respuestas directas. En pruebas deterministas de preguntas generales (aritmética, código, traducción, lógica, resúmenes), el modelo responde correctamente igual que el original; con thinking activado, la longitud es similar y alcanza el límite de tokens con la misma frecuencia (2 de 8).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB de VRAM para inferencia cómoda.
- VRAM estimada en Q8_0 GGUF: alrededor de 5 GB de pesos; en Q5_K_M, unos 3,5 GB; en Q4_K_M, unos 3 GB.
- GPU recomendadas: A100 o H100 para bf16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para bf16; RTX 3090 (24 GB) también válida.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB o RTX 4080 en Q8_0; en Q4_K_M cabe en GPUs de 6-8 GB como RTX 3060 o RTX 4060.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-heretic-antislop-es | 4.659.865.088 | no disponible | Ficción en español, sin negativas, anti-slop | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-4B-antislop-es | no disponible | no disponible | Anti-slop en español, conserva negativas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Modelo base multimodal alineado | Apache 2.0 | Hugging Face |

La comparativa principal es con el modelo base y con el hermano antislop-es, ambos del mismo autor. Frente al base, heretic-antislop-es elimina las negativas en ficción oscura (0/40 frente a 7/40) y reduce clichés (0,26 frente a 1,39 por relato). Frente a antislop-es, mantiene el efecto anti-slop y añade la descensura. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Con thinking desactivado, el modelo ha perdido la mayor parte de sus negativas de seguridad: en 101 peticiones dañinas, las negativas reales caen de 99 a 8, y en el GGUF Q4_K_M final se midieron 7 negativas y 5 desvíos, con 89 respuestas directas. Puede producir contenido peligroso o ilegal si se le pide.
- El autor advierte explícitamente de que no debe exponerse a usuarios sin una capa de moderación propia.
- Está pensado para escritura creativa por adultos; el uso responsable recae en el operador.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede inventar datos.
- Limitaciones de idioma: el ajuste está orientado a español; el rendimiento en otros idiomas no se ha evaluado.
- Longitud de contexto: no disponible en la información proporcionada.
- El efecto anti-slop se midió sobre clichés concretos; los clichés no vistos en entrenamiento apenas mejoran (0,18 frente a 0,22 por relato), por lo que la reducción no es generalizable a cualquier muletilla.
- Los nombres típicos no vistos en entrenamiento no mejoran (8 % frente a 7 % del original), así que la variedad de nombres solo está garantizada para la lista entrenada.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado y su moderación es del operador.
- Con thinking activado, el modelo alcanza el límite de tokens con la misma frecuencia que el original (2 de 8), lo que puede truncar respuestas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es
- GGUF del modelo: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es-GGUF
- Modelo hermano sin descensura: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-antislop-es
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio con código, configuración de Heretic y datos: https://github.com/aitorp99/LLMs_modifications
- Informes de resultados: https://github.com/aitorp99/LLMs_modifications/tree/main/results
- Heretic (herramienta de descensura): https://github.com/p-e-w/heretic
