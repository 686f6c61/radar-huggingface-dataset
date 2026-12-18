# sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ8e

## Resumen

Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ8e es una cuantización en formato MLX (oQ8e, 8,74 bits por peso de media) del modelo multimodal Qwen4-35B-A3B-OBLITERATED, una variante "abliterada" (sin mecanismos de rechazo) del Qwen4-35B-A3B de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario sunkencity en Hugging Face y está empaquetado para Apple Silicon, con el modelo de lenguaje, el codificador de visión, el embedding n-gram y la cabeza oficial de predicción multi-token (MTP) en un único repositorio.

El modelo resuelve el despliegue local de un MoE multimodal de gran tamaño en Macs con memoria unificada, ofreciendo una precisión equivalente a un GGUF Q8_0 pero con inferencia nativa en MLX a través del runtime oMLX. Según las mediciones del autor en un MacBook Pro con M4 Max y 128 GB de RAM, rinde entre 1,28× y 1,67× más rápido que el GGUF Q8_0 ejecutado con llama.cpp, con una perplejidad prácticamente idéntica (6,564 frente a 6,559 en WikiText-2).

Es relevante ahora porque demuestra que la decodificación especulativa mediante la cabeza MTP propia del modelo y las cuantizaciones MLX de 8 bits permiten ejecutar modelos MoE de 35B con visión en hardware de consumo de Apple sin sacrificar calidad medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP para decodificación especulativa y codificador de visión |
| Parametros totales | 35B (según el nombre del modelo; el recuento no está verificado) |
| Parametros activos | 3B (según el nombre del modelo; el recuento no está verificado) |
| Longitud de contexto | No disponible (las pruebas del autor usan prompts de hasta 9.200 tokens) |
| Tipos de cuantizacion | oQ8e (8,74 bits por peso de media); existen variantes oQ4e (4,96 bits) y oQ6e (6,86 bits) del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (62,1 GB en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen con 35B parámetros totales y 3B activos por token, al que se ha aplicado un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) para producir la variante OBLITERATED. Esta cuantización conserva el modelo de lenguaje, el embedding n-gram, el codificador de visión y la cabeza oficial de predicción multi-token (MTP) con los pesos MTP actualizados de Qwen del 7 al 8 de diciembre de 2026.

La innovación técnica destacable es el uso de la cabeza MTP como mecanismo de decodificación especulativa: el modelo predice varios tokens por paso y los verifica, lo que acelera la generación sin alterar el contenido de las respuestas. La cuantización oQ8e se realizó con el runtime oMLX y se validó frente al GGUF Q8_0: la perplejidad en WikiText-2 y código Python queda dentro del margen de error (±0,17 y ±0,02), y el 92,4 % y 97,3 % de los tokens top coinciden con el GGUF. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento (thinking) activable.
- Generación de código: el autor midió la escritura de un módulo Python con tests.
- Comprensión de imágenes (pipeline image-text-to-text): incluye codificador de visión y superó 4 de 4 comprobaciones de lectura de imagen.
- Decodificación especulativa mediante la cabeza MTP propia del modelo.
- Capacidad de resumir documentos largos (probado con un documento de 9.200 tokens).
- Modelo "abliterado" y sin censura: no aplica rechazos por contenido.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Asistente de escritura local en Mac: el modelo genera ensayos a 100-109 tokens/s en un M4 Max con 128 GB, lo que permite redacción interactiva sin conexión a la nube.
- Generación de código en el portátil: con 100-146 tokens/s en tareas de módulos Python con tests, es viable integrarlo en flujos de desarrollo local mediante LM Studio u oMLX.
- Resumen de documentos largos: soporta prompts de al menos 9.200 tokens con un tiempo hasta el primer token de 5,97 s, adecuado para resumir informes o artículos extensos.
- Análisis de imágenes en local: el codificador de visión incluido permite describir o extraer información de imágenes sin enviar datos a servicios externos.
- Investigación sobre modelos sin censura: la variante abliterada sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.
- Evaluación de cuantizaciones: el repositorio incluye scripts de reproducción y resultados brutos, útil para comparar precisión y velocidad entre oQ4e, oQ6e y oQ8e en Apple Silicon.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en el Mac, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad y calidad comparadas con el GGUF Q8_0 en un MacBook Pro M4 Max con 128 GB:

| Metrica | GGUF Q8_0 (llama.cpp) | oQ8e (oMLX) | Mejora |
|---|---|---|---|
| Ensayo (tokens/s) | 68,8 | 100,8 | 1,46× |
| Ensayo con MTP (tokens/s) | 65,6 | 109,4 | 1,67× |
| Modulo Python con tests (tokens/s) | 68,8 | 100,5 | 1,46× |
| Modulo Python con MTP (tokens/s) | 105,7 | 146,1 | 1,38× |
| Resumen de 9.200 tokens (tokens/s) | 67,2 | 91,9 | 1,37× |
| Lectura de prompt de 9.200 tokens (tokens/s) | 1.121 | 1.542 | 1,38× |
| Tiempo hasta primer token (9.200 tokens) | 8,22 s | 5,97 s | 1,38× antes |
| Perplejidad WikiText-2 | 6,559 | 6,564 | dentro del error (±0,17) |
| Perplejidad codigo Python | 1,557 | 1,558 | dentro del error (±0,02) |
| Coincidencia de token top (WikiText-2 / Python) | referencia | 92,4 % / 97,3 % | — |
| Bateria de tareas evaluadas | 24 de 24 | 24 de 24 | igual |
| Comprobaciones de imagen | 4 de 4 | 4 de 4 | igual |

## Requisitos de hardware

- Memoria unificada: el autor reporta 58-59 GB en uso durante la ejecución con contexto de 16k; el repositorio ocupa 62,1 GB en disco.
- Hardware de referencia: MacBook Pro con Apple M4 Max y 128 GB de memoria unificada.
- No cabe en GPUs de consumo con 24 GB (RTX 4090) ni en Macs con menos de 64 GB de memoria unificada en esta cuantización; para equipos más pequeños existen las variantes oQ6e (48,7 GB) y oQ4e (35,2 GB).
- Despliegue: runtime oMLX (recomendado por el autor para obtener la velocidad medida) y LM Studio seleccionando el motor oMLX; no es compatible con llama.cpp, vLLM, TGI ni Ollama por ser formato MLX.
- Latencia y throughput medidos en M4 Max: 100,8 tokens/s en generación de texto y 1.542 tokens/s en lectura de prompt; con MTP activado, hasta 146,1 tokens/s en código.
- Requiere activar Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oQ8e (este) | 35B MoE (3B activos) | No disponible | 100,8 tokens/s (M4 Max, oMLX) | Apache 2.0 | MLX, 62,1 GB |
| oQ6e (mismo autor) | 35B MoE (3B activos) | No disponible | 106,0 tokens/s; misma calidad en las comprobaciones | Apache 2.0 | MLX, 48,7 GB |
| oQ4e (mismo autor) | 35B MoE (3B activos) | No disponible | 117,1 tokens/s; deriva medible frente a 8 bits | Apache 2.0 | MLX, 35,2 GB |
| GGUF Q8_0 (mismo autor) | 35B MoE (3B activos) | No disponible | 68,8 tokens/s (llama.cpp) | Apache 2.0 | GGUF, 60,0 GB |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: no aplica rechazos, por lo que puede generar contenido inapropiado o dañino sin filtros; requiere salvaguardas externas en producción.
- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- Riesgo de alucinación propio de los modelos de lenguaje, no evaluado en la información disponible.
- La cuantización de 8 bits no aporta mejora medible frente a oQ6e según las comprobaciones del autor, pero ocupa 13 GB más.
- La velocidad prometida depende del runtime oMLX; con el motor MLX por defecto de LM Studio el rendimiento puede ser inferior (el autor midió 62 tokens/s con el hermano de 6 bits).
- Requiere Trust Remote Code para cargar el tokenizador y el renderizado de chat.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado.
- La longitud de contexto no está documentada en la información disponible.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ8e
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante oQ6e: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e
- Variante oQ4e: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ4e
- Variante GGUF: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF
- Resultados brutos: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ8e/tree/main/results
- Scripts de reproducción: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ8e/tree/main/reproduce
