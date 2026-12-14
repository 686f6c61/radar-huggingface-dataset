# YashSax/blockdreamer-ministral-8b

## Resumen

blockdreamer-ministral-8b es un ajuste fino del modelo Ministral 3-8B Instruct de Mistral AI, desarrollado por YashSax para la competición WhiteCircle Halo. El modelo está especializado en la generación de código Python que construye estructuras a gran escala en Minecraft, con soporte para volúmenes de hasta 128x128x128 bloques. En lugar de generar bloques de forma nativa, el modelo escribe programas que invocan una API mínima de tres comandos (safeSetBlock, safeFill y summon) para materializar construcciones.

El modelo parte de la arquitectura Mistral 3 (transformer denso) con aproximadamente 8.900 millones de parámetros y fue sometido a un ajuste fino completo (sin LoRA) seguido de un proceso de rejection sampling guiado por un juez multimodal. La relevancia de este modelo radica en su enfoque: demuestra que el post-entrenamiento especializado sobre un modelo base pequeño puede convertir un LLM generalista en un generador de estructuras 3D vía código, con una tasa de éxito de ejecución que pasó del 29% al 80% tras la fase de SFT.

La licencia es Apache-2.0, heredada del modelo base, y el modelo está pensado exclusivamente para inglés y para la tarea concreta de generación de builds de Minecraft. No es un modelo de propósito general ni compite en benchmarks estándar de razonamiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 3), ajuste fino completo |
| Parametros totales | 8.918.026.240 (~8,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrenado con secuencias de hasta 6.400 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Tamano del repo | 17,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Mistral 3, con unos 8,9B de parámetros, inicializado desde Ministral-3-8B-Instruct-2512-BF16. El post-entrenamiento se realizó en tres fases. La primera fue un SFT completo (sin LoRA) con la receta de Halo (whitehalo 1.3.0), ejecutado en una B200 en Modal durante 1 época (1.548 pasos), con learning rate pico de 1e-5, warmup de 10 pasos, decaimiento coseno, batch efectivo de 16 secuencias, longitud máxima de 6.400 tokens, sin packing y pérdida calculada solo sobre tokens del asistente. El conjunto de datos se generó a partir de Opus 5.5 como modelo profesor: ~8k programas convertidos en 24k muestras tras aumentar cada prompt con tres reescrituras válidas. El entrenamiento consumió unos 64M tokens, 56M de ellos en respuestas. La pérdida de entrenamiento bajó de 0,85 a 0,22 y la precisión de tokens de 77% a 93%; en el split de validación (3%) la pérdida final fue 0,40 con 87% de precisión.

La segunda fase consistió en rejection sampling: se generaron 4 completions por petición (a temperatura 1.0) sobre ~320 requests, se puntuaron con un juez multimodal que evalúa 5 vistas isométricas del build según cuatro criterios (ajuste a la petición, estructura, detalle e interior) y se hizo SFT sobre la mejor completion de cada grupo. Esto elevó la puntuación media del juez un 4,4% y la tasa de éxito de ejecución un 5%. La innovación clave es el uso de una API mínima de tres comandos (safeSetBlock, safeFill, summon) y un renderizador propio que evita tener que construir cada rollout en un mundo de Minecraft real.

## Capacidades

- Generación de código Python especializado en la API de construcción de Minecraft (safeSetBlock, safeFill, summon).
- Creación de estructuras a gran escala de hasta 128x128x128 bloques a partir de un único prompt en lenguaje natural.
- Generación de escenas, estructuras, redstone y otros elementos de Minecraft dentro del mismo flujo de código.
- Razonamiento multi-paso implícito: el modelo planifica y escribe programas completos que se ejecutan de forma autónoma.
- Capacidad de generar entidades (mobs, armor stands) mediante el comando summon.
- Soporte de conversación multi-turno heredado del modelo base Instruct.
- Capacidades multilingües limitadas al inglés (idioma declarado en la model card).
- No se documenta soporte de tool calling genérico, visión ni audio en este ajuste.

## Casos de uso

- Generación automática de megabuilds en Minecraft: un usuario escribe una descripción en inglés y el modelo produce un programa Python que construye la estructura completa de hasta 128x128x128 bloques, adecuado para servidores y proyectos creativos.
- Herramientas de creación asistida para mapmakers: integración del modelo en un editor o plugin que traduzca ideas textuales en código ejecutable dentro del mundo, reduciendo el tiempo de diseño manual.
- Generación de escenas y decorados para mods o aventuras: el modelo puede producir estructuras temáticas (castillos, pueblos, paisajes) que se incorporan como assets en paquetes de mapas.
- Prototipado rápido de redstone y mecanismos: aunque el foco es la construcción, el dataset incluyó redstone, por lo que puede generar circuitos y mecanismos básicos como punto de partida.
- Evaluación e investigación en post-entrenamiento: sirve como caso de estudio reproducible de SFT + rejection sampling con juez multimodal sobre un modelo de 8B, útil para investigadores que estudien RLHF/GRPO aplicado a dominios estructurados.
- Generación de datos sintéticos para entrenar otros modelos: los programas generados pueden filtrarse con el juez y reutilizarse como datos de entrenamiento para modelos más pequeños o para aumentar el dataset original.
- Automatización de contenido en servidores: pipelines que reciban peticiones de jugadores y generen builds bajo demanda, con validación previa de ejecución sin errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta métricas internas del proceso de entrenamiento y evaluación:

| Metrica | Antes del SFT | Despues del SFT | Tras rejection sampling |
|---|---|---|---|
| Tasa de builds que ejecutan sin errores | 29% | 80% | +5% (≈85%) |
| Puntuacion media del juez | no disponible | no disponible | +4,4% |
| Perdida de entrenamiento | 0,85 | 0,22 | no disponible |
| Precision de tokens (train) | 77% | 93% | no disponible |
| Perdida en validacion | no disponible | 0,40 | no disponible |
| Precision de tokens (validacion) | no disponible | 87% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para secuencias largas.
- Cuantización a 8 bits: ~9 GB de pesos; a 4 bits: ~5 GB, aunque no se documentan GGUF oficiales en el repo.
- GPU recomendadas: A100 40/80 GB, H100, B200 para entrenamiento; para inferencia, RTX 4090 (24 GB) o A6000 (48 GB) son suficientes en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización o en BF16 si se limita la longitud de contexto.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF, no incluida en el repo), Transformers con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en una sola B200, lo que sugiere que la inferencia en hardware equivalente es viable con baja latencia para secuencias de hasta 6.400 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blockdreamer-ministral-8b | ~8,9B | no disponible (entrenado a 6.400) | Generación de builds Minecraft vía código | Apache-2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 | ~8,9B | no disponible | Instruct generalista | Apache-2.0 | Hugging Face |
| Modelos de generación de estructuras Minecraft nativos | no disponible | no disponible | Generación nativa de bloques | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada. La comparación con alternativas especializadas en Minecraft no está documentada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para inglés y para la tarea de generación de builds de Minecraft; su rendimiento en otros dominios será muy inferior al del modelo base.
- Riesgo de alucinación: puede generar código que use bloques o entidades inexistentes, coordenadas fuera de rango o combinaciones inválidas de la API; la tasa de error de ejecución tras el ajuste es de aproximadamente el 15%.
- El juez multimodal usado para rejection sampling no está perfectamente alineado con preferencias humanas; la calidad estética de los builds puede variar y no está garantizada.
- El dataset de SFT se generó con Opus 5.5 como profesor; el autor asume que su uso cumple los términos de Anthropic, pero no hay verificación independiente de esta interpretación legal.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Ministral 3 puede tener condiciones adicionales que conviene revisar antes de desplegarlo en producción.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ); el despliegue en hardware limitado requiere conversión manual.
- El contexto máximo de entrenamiento fue de 6.400 tokens; secuencias más largas pueden degradar la calidad aunque el modelo base soporte ventanas mayores.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria ni reportes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YashSax/blockdreamer-ministral-8b
- Repositorio de código, datos y evaluaciones: https://github.com/YashSax/halo (carpeta `blockdreamer/`)
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
