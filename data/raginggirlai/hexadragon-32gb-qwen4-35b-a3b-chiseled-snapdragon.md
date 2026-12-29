# RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon

## Resumen
HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon es una cuantización GGUF de Qwen4-35B-A3B Chiseled, un modelo MoE de 35.500 millones de parámetros (unos 55.518 millones según los metadatos del Hub) afinado por WarCollarIndustries a partir de Qwen4 para consumir menos tokens y con la moderación retirada. La publica RagingGirlAI con un objetivo muy concreto: hacer que un modelo de esa escala quepa y corra con holgura en un mini PC con Snapdragon X de 32 GB de memoria, aprovechando la NPU Hexagon, la CPU Oryon y la GPU Adreno.

El interés de esta ficha no está solo en el modelo base, sino en el proceso de construcción: un agente automatizado genera una versión, mide velocidad y calidad en la máquina, aprende del resultado y produce la siguiente (mejora recursiva, 80 iteraciones hasta diciembre de 2026). La build publicada es RSI-80: ocupa 33,7 GB frente a los 60,9 GB del original en 8 bits, con una pérdida de calidad declarada de −0,23 % y unas velocidades medidas de 620 tokens/s en prefill y 53 tokens/s en generación con el motor propio HexaDragon. Además es multimodal (pipeline image-text-to-text) y soporta decodificación especulativa MTP.

Es relevante ahora porque combina tres tendencias: cuantización guiada por búsqueda automática, despliegue local en ARM64 con aceleración NPU y modelos MoE de activación dispersa que permiten inferencia interactiva en hardware que no es de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con soporte de MTP para decodificación especulativa; cuantización GGUF para llama.cpp |
| Parámetros totales | 35B nominales (55.518.065.792 según metadatos del Hub) |
| Parámetros activos | A3B (aproximadamente 3.000 millones activos; no disponible el desglose exacto) |
| Longitud de contexto | No disponible (la evaluación usa prompts de hasta 16.384 tokens) |
| Tipos de cuantización | Q4_K y Q8_0 (build RSI-80 en GGUF; tabla de n-gramas imatrix) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tabla n-gramas imatrix de 11,5 GB) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B Chiseled: una arquitectura MoE de Qwen4 con unos 35.000 millones de parámetros totales y del orden de 3.000 millones activos por token, retocada por WarCollarIndustries para reducir el consumo de tokens y sin censura ("abliterated"). El autor no publica detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible. Sí se documenta la presencia de MTP (multi-token prediction) para decodificación especulativa.

La innovación de esta ficha es el proceso de compresión: un agente genera builds sucesivas (80 en total), mide en la máquina objetivo la velocidad de prefill y generación, la pérdida de calidad y la tasa de acierto en 80 tareas de código, y usa ese resultado para producir la siguiente build. Solo cambia la compresión, no el modelo. La build RSI-80 usa una tabla de n-gramas de 11,5 GB de los 33,7 GB totales, pensada para leerse desde SSD bajo demanda y no cargarse en RAM. También se menciona cuantización con imatrix.

## Capacidades
- Generación de texto conversacional multirrondo.
- Razonamiento y código: la evaluación propia mide 52 aciertos sobre 80 tareas de programación a la primera, frente a 46 del original en 8 bits.
- Entrada de imagen y texto (pipeline image-text-to-text), por lo que admite prompts multimodales.
- Decodificación especulativa mediante MTP, que acelera la generación cuando el motor la aprovecha.
- Cuantización optimizada para hardware Snapdragon X: NPU Hexagon, GPU Adreno y CPU Oryon en Linux ARM64.
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento sin censura heredado del modelo base abliterated, lo que cambia el tono de las respuestas frente al Qwen4 original.

No se documentan en la información disponible capacidades de tool calling, uso de agentes, modo de pensamiento ni audio.

## Casos de uso
- Asistente de código en local: con 53 tokens/s de generación y un contexto medido de hasta 16.384 tokens, el modelo permite autocompletado y refactorización en un mini PC ARM64 sin salida a la nube; encaja en entornos con requisitos de privacidad.
- Copiloto de programación en pipelines de CI/CD: los 52/80 aciertos en tareas de código a la primera lo hacen viable para sugerencias automáticas, revisión de parches y generación de tests en runners ARM64.
- Análisis de capturas y documentos: al aceptar imagen y texto, sirve para extraer información de capturas de pantalla, diagramas o documentación escaneada en local, sin enviar material sensible a terceros.
- Atención al cliente en inglés y chino: conversaciones multirrondo en los dos idiomas soportados, con coste marginal nulo al ejecutarse en hardware propio.
- Experimentación en investigación sobre cuantización: la tabla de builds (RSI-1 a RSI-80) y las métricas de pérdida de calidad frente a velocidad son material directo para estudiar el compromiso entre compresión e inferencia.
- Despliegue en dispositivos periféricos: portátiles y mini PCs con Snapdragon X y 32 GB pueden ejecutar una ventana útil del modelo junto a otras aplicaciones, con 23,6 GiB de RAM ocupados en llama.cpp según el autor.
- Generación de texto creativo sin moderación: el modelo base abliterated está pensado para escenarios donde las restricciones del Qwen4 original estorban; conviene evaluar los riesgos antes de usarlo en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas propias de la build RSI-80 frente al original en 8 bits:

| Métrica | Original 8 bits | RSI-80 |
|---|---:|---:|
| Tamaño en disco | 60,9 GB | 33,7 GB |
| Pérdida de calidad | 0 % | −0,23 % |
| Tareas de código resueltas a la primera | 46/80 | 52/80 |
| Prefill (tok/s) | no disponible | 620 |
| Generación (tok/s) | no disponible | 53 |
| RAM ocupada en llama.cpp | no disponible | 23,6 GiB |

El autor advierte de que las diferencias por debajo del 0,5 % en calidad, 8 tareas de código, 5 % en velocidad o 1 GB de RAM pueden deberse al azar.

## Requisitos de hardware
- VRAM/RAM: 23,6 GiB en llama.cpp con la tabla de n-gramas cargada; 34 GiB si se carga entera en RAM. El autor recomienda mantener la tabla en SSD.
- Máquina objetivo: mini PC con Snapdragon X (NPU Hexagon, CPU Oryon, GPU Adreno) y 32 GB de memoria. Para 16 GB existe la variante HexaDragon-16GB.
- Portabilidad: solo se ha medido en Snapdragon; el autor indica que puede funcionar bien en otras máquinas rápidas con pesos Q4_K y Q8_0, pero no hay mediciones publicadas.
- Despliegue: motor HexaDragon-32GB incluido en el repositorio y llama.cpp; no se documentan integraciones con vLLM, TGI ni Ollama.
- Rendimiento medido: 620 tokens/s de prefill (16.384 tokens en 26 s) y 53 tokens/s de generación en RSI-80.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaDragon-32GB (RSI-80) | 35B MoE (~3B activos) | no disponible | Apache 2.0 | GGUF, Snapdragon X |
| Qwen4-35B-A3B Chiseled (8 bits) | 35B MoE | no disponible | Apache 2.0 | GGUF 60,9 GB |
| HexaDragon-16GB | 35B MoE | no disponible | no disponible | GGUF para 16 GB |
| Qwen4-35B-A3B | 35B MoE | no disponible | no disponible | repositorio base de Qwen |

No hay datos de contexto, benchmarks estandarizados ni licencias confirmadas para todas las alternativas en la información disponible.

## Limitaciones y advertencias
- La tabla de n-gramas (11,5 GB) no debe cargarse al completo en RAM: en llama.cpp pasa de 23 a 34 GiB de consumo y puede agotar la memoria del equipo.
- El modelo base está "abliterated" (sin censura), con los riesgos de contenido inapropiado que ello implica en producción.
- Solo se ha validado en Snapdragon X; el rendimiento en otras GPU o CPU no está medido.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Riesgo de alucinación no cuantificado; no se han publicado benchmarks de razonamiento ni de matemáticas.
- El proceso de mejora recursiva supone una pérdida de calidad de −0,23 % frente al original, que el autor considera dentro del margen de ruido.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones del modelo base y de los datos de entrenamiento no se detallan.
- No consta soporte de tool calling ni de agentes; conviene verificarlo antes de integrarlo en flujos automatizados complejos.

## Enlaces
- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Original en 8 bits: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Variante de 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Detalle de builds: candidates/all.md (dentro del repositorio)
- Gráficas de rendimiento: assets/speed-map-RSI-80.png, assets/tradeoff.png, assets/tradeoff-quadrant.png, assets/tokens.png, assets/tokens-quadrant.png
