# RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon

## Resumen

HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon es una compresión del modelo Qwen4-35B-A3B Chiseled (un Qwen4 MoE «abliterated», es decir, sin censura, reajustado por WarCollarIndustries para consumir menos tokens), publicada por RagingGirlAI. No es un modelo nuevo: el autor describe un proceso de mejora recursiva (RSI) en el que un agente genera versiones comprimidas, las evalúa frente al original y usa el resultado para construir la siguiente; la build publicada, `RSI16-22`, es la número 22 y la más reciente data del 26 de diciembre de 2026, en una serie de 113 builds.

El objetivo es ejecutar un MoE de 35B con menos de 16 GB de memoria en un portátil Snapdragon X con 16 GB de RAM: el modelo y el motor suman 9,4 GiB de RAM y ocupan 22,4 GB en disco frente a los 60,9 GB del original en 8 bits. Sin embargo, solo funciona con el motor HexaDragon-16GB para Linux incluido en el repositorio, y no con llama.cpp, LM Studio ni Ollama. Según la model card, la medición se hizo en un mini PC con 32 GB y no se ha probado todavía en un portátil de 16 GB, donde podría ser más lento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B, con soporte de MTP y decodificación especulativa; cuantización y compresión específicas del motor HexaDragon |
| Parametros totales | 35B (20.480.458.752 parámetros de pesos en los metadatos del Hub) |
| Parametros activos | «A3B» indica aproximadamente 3B activos; el desglose exacto no está disponible |
| Longitud de contexto | No disponible de forma explícita; se han medido prompts de 32.768 tokens |
| Tipos de cuantizacion | No disponible (GGUF comprimido con tabla n-gram de 11,5 GB integrada) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 22,4 GB; original 8-bit: 60,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B en la variante Chiseled de WarCollarIndustries, con etiquetas de MTP (multi-token prediction) y decodificación especulativa. RagingGirlAI no reentrena los pesos: aplica una búsqueda automatizada de compresión en la que un agente propone una build, la compara con el original en 8 bits mediante divergencia KL y métricas de calidad, y emplea ese resultado para la siguiente iteración. La build publicada (`RSI16-22`) alcanza una distancia KL de 0,141, con una pérdida de calidad del 4,0 % en 32 textos fuera del conjunto de búsqueda (2,0 % en la tabla de builds) y un 87 % de coincidencia en el siguiente token respecto al original; el ajuste es mejor en razonamiento y código (91,5 % de coincidencia) y peor en chino (82,2 %).

El repositorio incluye además una tabla n-gram de 11,5 GB sobre los 22,4 GB totales, que el motor lee por filas desde SSD en lugar de cargarla en RAM. El modelo base es un Qwen4 «abliterated», es decir, sin censura, y las etiquetas del autor incluyen `recursive-self-improvement` y `image-text-to-text`, aunque la model card no detalla la parte multimodal. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con el pipeline declarado `image-text-to-text` (capacidad de imagen no documentada en detalle).
- Programación: el autor evalúa la retención de código con 80 tareas de programación, de las que resuelve 38 (el original en 8 bits, 46).
- Predicción de múltiples tokens (MTP) y decodificación especulativa para acelerar la generación.
- Inferencia en dispositivo (on-device) sobre NPU Hexagon de Snapdragon X, en Linux y arm64.
- Modelo sin censura («abliterated»), lo que afecta al comportamiento ante peticiones sensibles.
- Soporte de tool calling, function calling y modo agente: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en portátil Snapdragon X con 16 GB de RAM: es el caso diseñado, ya que el modelo y el motor ocupan 9,4 GiB y dejan margen para el sistema operativo y las aplicaciones.
- Generación de código en local sin conexión: con una retención del 91,5 % de coincidencia en tokens de código frente al original, es adecuado para autocompletado y generación de utilidades donde no se puede enviar código a la nube.
- Asistencia de razonamiento en el dispositivo: la tabla de builds sitúa el razonamiento entre las áreas con mejor retención (91,5 % en código, 82,2 % en idiomas), lo que permite análisis de texto y planificación local.
- Procesado de documentos largos: el autor ha medido prompts de 32.768 tokens a 426 tokens/s de prefilling, útil para resumir o consultar documentos extensos en local.
- Aplicaciones en chino e inglés en dispositivos sin conectividad, con la advertencia de que el chino es el idioma con mayor degradación respecto al original.
- Prototipado y evaluación de cuantizaciones: el repositorio expone las 113 builds con métricas, lo que sirve como banco de pruebas para estudiar compresión de MoE y decodificación especulativa.
- Despliegue en entornos Linux arm64 con NPU Hexagon: aplicaciones embebidas o de borde que necesiten un modelo de 35B (3B activos) sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | HexaDragon RSI16-22 | Original 8-bit |
|---|---|---|
| Distancia KL | 0,141 | 0 |
| Pérdida de calidad, % | 4,0 | 0 |
| Mismo siguiente token, % | 87 | 100 |
| Mismo siguiente token en código, % | 91,5 | 100 |
| Mismo siguiente token en idiomas, % | 82,2 | 100 |
| Tareas de código resueltas (de 80) | 38 | 46 |
| Velocidad de lectura (prefill) | 729 tok/s (426 en prompt de 32.768) | No disponible |
| Velocidad de escritura (generación) | 57 tok/s | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que las diferencias inferiores a 10 tareas en código pueden deberse al azar.

## Requisitos de hardware

- RAM estimada: 9,4 GiB en total entre modelo y motor; la tabla n-gram de 11,5 GB debe residir en SSD y no en RAM.
- Almacenamiento: 22,4 GB en disco para el repositorio.
- Plataforma: Linux arm64 con Snapdragon X y NPU Hexagon; no hay soporte GPU convencional documentado.
- Consumer GPU (RTX 4090, etc.): no soportado según la model card; está pensado para NPU Snapdragon y motor propio.
- Opciones de despliegue: únicamente el motor HexaDragon-16GB incluido en el repositorio; no funciona en llama.cpp, LM Studio, Ollama, vLLM ni TGI.
- Rendimiento medido: 729 tok/s de prefill (426 tok/s con prompt de 32.768 tokens, 77 s de lectura) y 57 tok/s de generación en un mini PC con 32 GB.
- Riesgo: no se ha probado en un portátil de 16 GB real, donde el autor anticipa mayor lentitud.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Valoración |
|---|---|---|---|---|---|
| HexaDragon-16GB RSI16-22 | 35B MoE (~3B activos) | No disponible (medido a 32.768) | Apache-2.0 | GGUF + motor propio, solo Linux arm64/NPU | Retención del 87 % del original; 22,4 GB frente a 60,9 GB |
| Qwen4-35B-A3B-Chiseled (original 8-bit) | 35B MoE (~3B activos) | No disponible | Apache-2.0 | GGUF estándar, 60,9 GB | Referencia de calidad; resuelve 46/80 tareas de código |
| HexaDragon-32GB | 35B MoE (~3B activos) | No disponible | Apache-2.0 | Motor no publicado | Más próximo al original, según el autor |
| llama.cpp / Ollama como alternativa de ejecución | — | — | — | — | No compatible con esta cuantización concreta |

## Limitaciones y advertencias

- El modelo solo se ejecuta con el motor HexaDragon-16GB para Linux arm64; no es portable a llama.cpp, LM Studio, Ollama ni a GPUs convencionales.
- No se ha validado en un portátil real de 16 GB; las cifras de rendimiento proceden de un mini PC con 32 GB.
- La tabla n-gram de 11,5 GB debe mantenerse en SSD: cargarla en RAM rompe el presupuesto de memoria de 16 GB.
- Degradación medida del 4,0 % de calidad y 13 % de divergencia en el siguiente token; el chino es el idioma más afectado (82,2 %).
- El modelo base es «abliterated» (sin censura), lo que puede producir respuestas inapropiadas o no alineadas en producción.
- No hay datos de sesgos, toxicidad ni evaluación de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el motor tienen sus propias condiciones (el motor de HexaDragon-32GB no está publicado).
- Riesgo de alucinación no documentado por el autor; la evaluación se limita a retención de tokens y tareas de código.
- Repositorio con 0 descargas y 0 «likes» en el momento de la consulta, sin validación externa conocida.

## Enlaces

- https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/resolve/main/assets/speed-map-RSI16-22.png
- https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/resolve/main/assets/tradeoff.png
- https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/blob/main/engine/README.md
- https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/blob/main/candidates/all.md
- https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon/blob/main/candidates/RSI16-22.md
