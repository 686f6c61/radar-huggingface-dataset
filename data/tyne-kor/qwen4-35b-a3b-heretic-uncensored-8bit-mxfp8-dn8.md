# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn8 es una variante modificada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Tyne-kor en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades de vision-lenguaje (pipeline image-text-to-text), al que se le ha aplicado la técnica Heretic ARA (refusal ablation) para reducir significativamente las negativas del modelo ante peticiones consideradas dañinas, y posteriormente se ha cuantizado a 8 bits en formato MXFP8 para el motor de inferencia Basalt.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). La modificación de Heretic reduce las frases de rechazo de 88 a 8 sobre 100 prompts dañinos, manteniendo una divergencia KL media de 0,029/0,022/0,023 respecto al modelo original en tres posiciones de la respuesta. El modelo está pensado para desarrolladores que necesitan un modelo MoE multimodal con menos restricciones de contenido y con un formato optimizado para el motor Basalt.

La relevancia actual radica en que combina tres tendencias: modelos MoE eficientes en cómputo, modelos multimodales (visión-lenguaje) y técnicas de ablación de rechazos (abliteration) cada vez más refinadas que buscan preservar el comportamiento original mientras reducen las negativas. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte de que la verificación de archivos seguía en curso en el momento de la publicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, con capacidades de visión-lenguaje |
| Parámetros totales | 35.000 millones (según el nombre del modelo, 35B) |
| Parámetros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit MXFP8 (esta versión); el autor también publica 2-bit GGUF y 4-bit GGUF en releases relacionados |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Basalt), con expertos cuantizados a 8-bit MXFP8 |
| Motor de inferencia | Basalt (librería `basalt`) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text (visión-lenguaje) |
| Tamaño de archivos | no disponible para esta versión MXFP8; la versión 2-bit GGUF ocupa 26,43 GB y la 4-bit GGUF 35,18 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad de representación de un modelo de 35B. El pipeline image-text-to-text indica que el modelo base incorpora un codificador visual y es capaz de procesar imágenes junto con texto.

Sobre los pesos originales en BF16 se aplicó Heretic 2.1.0 (ARA, Abliteration via Refusal Ablation). Heretic es una técnica que identifica y modifica las direcciones de activación asociadas a los rechazos, mediante adaptadores LoRA, para reducir la probabilidad de que el modelo se niegue a responder. En esta versión concreta se aplicó un LoRA de rango 24 sobre las capas 20 a 38 (19 capas), modificando 31 matrices de pesos (un 26,2 % menos que la release anterior de diciembre de 2026, que modificaba 42 matrices con rango 50 en 23 capas). La búsqueda que seleccionó esta configuración completó 319 ensayos en diez estudios, de los cuales nueve cumplieron los criterios finales con el modo de razonamiento desactivado.

La selección se hizo con tres restricciones simultáneas de divergencia KL (inicio, mitad y final de la respuesta, cada una por debajo de 0,04) y un máximo de 10 rechazos sobre 100 prompts dañinos. Los valores medidos antes de la fusión y cuantización fueron KL de 0,0288 (primer token), 0,0222 (token medio) y 0,0226 (último token), con 8 rechazos sobre 100. Posteriormente se fusionó la modificación en los pesos BF16 y se cuantizó a 8-bit MXFP8 para el motor Basalt, usando el conversor oficial v0.7.2 con verificación de integridad de archivos. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (visión-lenguaje): el pipeline image-text-to-text indica soporte para entrada de imágenes junto con texto.
- Razonamiento multi-paso y modo de pensamiento: la model card menciona mediciones con "thinking closed" (razonamiento desactivado), lo que implica que el modelo base soporta un modo de razonamiento activable.
- Reducción de rechazos: las frases de rechazo bajan de 88 a 8 sobre 100 prompts dañinos en las pruebas de Heretic.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos de idioma.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada; el autor indica que la estabilidad en agentes y tool use "queda por establecer mediante uso práctico".
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación de rechazos sobre el comportamiento del modelo, comparando las respuestas del original Qwen4-35B-A3B con las de esta variante mediante las métricas KL publicadas (0,0288 / 0,0222 / 0,0226).
- Evaluación de técnicas de cuantización MXFP8: al ser una versión cuantizada a 8 bits con expertos MXFP8 para el motor Basalt, sirve para medir la degradación de calidad frente a los pesos BF16 originales en tareas de visión-lenguaje.
- Despliegue en entornos con requisitos de contenido permisivos: aplicaciones de investigación o generación creativa donde las negativas del modelo base resultan un obstáculo, con la advertencia de que el autor no ha validado estabilidad en conversaciones largas ni en uso de herramientas.
- Procesamiento de imágenes con descripción textual en inglés o coreano: el pipeline image-text-to-text permite tareas de captioning, VQA o extracción de información de imágenes en esos dos idiomas.
- Benchmarking de motores de inferencia: la versión Basalt MXFP8 con conversor oficial v0.7.2 y verificación de integridad permite comparar el rendimiento del motor Basalt frente a llama.cpp (GGUF) en el mismo modelo base.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0 y conservar la arquitectura MoE multimodal del original, puede servir como punto de partida para ajustes específicos de dominio, aunque el autor no ha publicado datos sobre estabilidad tras fine-tuning.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de la búsqueda de Heretic, medidas sobre el modelo BF16 editado antes de la fusión y cuantización:

| Métrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Rechazos en 100 prompts dañinos (frases de rechazo, razonamiento desactivado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definición) | 0,0288 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0222 |
| Divergencia KL en el último token de respuesta | 0 | 0,0226 |
| Matrices de pesos modificadas | — | 31 (frente a 42 en la release anterior) |
| Rango LoRA / capas editadas | — | rango 24, capas 20-38 (19 capas) |
| Tamaño del GGUF más pequeño | — | 26,43 GB (2-bit), un 24,9 % menor que el 4-bit |

El autor indica explícitamente que no se han ejecutado otros benchmarks. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible. El autor también advierte de que las mediciones KL de la release anterior y la actual usan conjuntos de prompts y procedimientos de puntuación distintos, por lo que sus valores numéricos no permiten establecer un porcentaje de mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, la versión 2-bit GGUF ocupa 26,43 GB y la 4-bit GGUF 35,18 GB en disco; la versión MXFP8 de 8 bits requerirá más memoria que la 4-bit, previsiblemente en el entorno de 35-40 GB de VRAM para cargar los pesos, más overhead de contexto y del codificador visual.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, una GPU de 40-48 GB (A100 40GB, L40S, A6000) sería el mínimo razonable para la versión MXFP8; una H100 80GB o A100 80GB ofrecería margen para contexto largo.
- ¿Cabe en consumer GPU? La versión MXFP8 de 8 bits no cabe en GPUs de 24 GB (RTX 4090) sin offloading; las versiones GGUF de 2 y 4 bits (26,43 GB y 35,18 GB) tampoco caben íntegras en 24 GB, por lo que requerirían offloading a CPU o GPUs de mayor capacidad.
- Opciones de despliegue: motor Basalt (librería `basalt`, versión 0.7.2 o superior para esta release); el autor publica también versiones GGUF compatibles con llama.cpp y derivados (Ollama, LM Studio). No hay información sobre soporte en vLLM o TGI.
- Latencia y throughput: no disponible. Al ser un MoE con ~3B parámetros activos, el coste por token debería ser sensiblemente menor que el de un modelo denso de 35B, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | 88 / 100 | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Este modelo (Dn8, MXFP8) | 35B totales / ~3B activos | no disponible | 8 / 100 | Apache 2.0 | Hugging Face (Tyne-kor) |
| Release anterior (trial 78, NVFP4 y GGUF 4-bit) | 35B totales / ~3B activos | no disponible | 5 / 100 | Apache 2.0 | Hugging Face (Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt y GGUF) |
| Versión GGUF de esta release | 35B totales / ~3B activos | no disponible | 8 / 100 (misma edición) | Apache 2.0 | Hugging Face (Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF) |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de información sobre otros modelos de la misma categoría (MoE multimodal de ~35B con ablación de rechazos) en la documentación proporcionada.

## Limitaciones y advertencias

- Estado de publicación: la model card incluye un aviso de "UPLOAD AND VERIFICATION IN PROGRESS" que indica que algunos archivos podían faltar en el momento de la publicación; el autor pide esperar a que desaparezca el aviso antes de descargar o usar el modelo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación; la reducción de rechazos puede aumentar la probabilidad de respuestas inventadas o inseguras en dominios sensibles.
- Sesgos: no hay información sobre sesgos del modelo base ni del proceso de ablación. La reducción de rechazos elimina barreras de seguridad que el modelo base tenía, lo que puede facilitar usos dañinos.
- Idiomas: los metadatos solo declaran inglés y coreano; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto: la longitud de contexto no está disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Estabilidad en producción: el autor reconoce que las mejoras en conversaciones largas, código, tool use y estabilidad de agentes "quedan por establecer mediante uso práctico"; no hay validación en producción.
- Cuantización: las métricas KL se midieron antes de la fusión y cuantización, por lo que la calidad real de la versión MXFP8 de 8 bits no está medida; el autor no publica benchmarks posteriores a la cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y la técnica Heretic tienen sus propias condiciones; la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado (enlace en la model card).
- Compatibilidad de motor: la release anterior tenía un problema de compatibilidad con prompts largos en Basalt 0.7.0 (issue basalt#1540), corregido en 0.7.1; esta release usa el conversor oficial v0.7.2, pero se recomienda verificar la versión del motor antes de desplegar.
- Etiquetas think: el modelo base soporta un modo de razonamiento; las mediciones de rechazos se hicieron con el razonamiento desactivado, por lo que el comportamiento con razonamiento activado no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-8bit-MXFP8-Dn8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (repositorio de la técnica de ablación): https://github.com/p-e-w/heretic
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de compatibilidad de Basalt: https://github.com/jesdga95/basalt/issues/1540
