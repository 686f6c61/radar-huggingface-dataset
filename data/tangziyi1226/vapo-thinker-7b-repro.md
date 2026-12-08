# tangziyi1226/VAPO-Thinker-7B-repro

## Resumen

VAPO-Thinker-7B-repro es una reproducción independiente del modelo VAPO-Thinker-7B, presentado en el artículo "More Thought, Less Accuracy? On the Dual Nature of Reasoning in Vision-Language Models" (ICLR 2026, arXiv:2509.25848). El autor del repositorio, tangziyi1226, ha entrenado este checkpoint partiendo de Qwen/Qwen2.5-VL-7B-Instruct sobre el dataset xytian1008/VAPO-Thinker-train36k, aplicando aprendizaje por refuerzo con verificación (RLVR) mediante el algoritmo VAPO y anclajes visuales (K=20) durante 2 épocas (188 pasos).

El modelo aborda el problema del razonamiento multimodal: cómo mejorar la precisión en tareas de matemáticas visuales, lógica y percepción sin que el razonamiento extendido degrade el rendimiento en otras capacidades. La propuesta entrena al modelo para producir un monólogo interno de razonamiento (etiquetas think) antes de emitir una respuesta final encerrada en \boxed{}, lo que permite separar el proceso de razonamiento de la respuesta evaluable.

Con 8.292 millones de parámetros y una arquitectura basada en Qwen2.5-VL (transformer multimodal con visión), el modelo es relevante para investigadores que quieran reproducir resultados de RLVR multimodal y para desarrolladores que necesiten un modelo de 7B con capacidades de razonamiento visual mejoradas respecto al base, con licencia MIT y pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (image-text-to-text) |
| Parámetros totales | 8.292.166.656 (8,29 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors, compatible con cuantización estándar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un transformer multimodal que procesa imágenes y texto conjuntamente mediante un codificador visual y un decodificador de lenguaje. Sobre esta base se aplica un proceso de ajuste con aprendizaje por refuerzo con verificación (RLVR) utilizando el algoritmo VAPO, con anclajes visuales K=20. El entrenamiento se realizó durante 2 épocas (188 pasos) sobre el dataset xytian1008/VAPO-Thinker-train36k, y se seleccionó el mejor checkpoint de validación (global_step_140, con val/accuracy_reward = 49,59% y val/overall_reward = 0,5453).

La innovación principal es el uso de RLVR para incentivar un razonamiento visual explícito (monólogo interno con etiquetas think) antes de la respuesta final, con recompensas verificables sobre precisión. El artículo de referencia analiza la "doble naturaleza" del razonamiento en modelos visión-lenguaje, es decir, cómo más pensamiento puede mejorar unas tareas y degradar otras. No se dispone de información sobre la composición detallada del dataset ni sobre el número total de tokens de entrenamiento más allá de los 36k ejemplos del conjunto de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes junto con texto para responder preguntas que requieren comprensión visual y razonamiento.
- Razonamiento matemático visual: entrenado específicamente para tareas de matemáticas con figuras (MathVerse, MathVista, MathVision, WeMath, Geo3k).
- Razonamiento lógico visual: evaluación en LogicVista sugiere capacidad para tareas de lógica con imágenes.
- Modo de razonamiento explícito: produce un monólogo interno delimitado por etiquetas think antes de la respuesta final en \boxed{}.
- Comprensión de documentos y gráficos: heredada de la base Qwen2.5-VL (MMMU, MMStar).
- Mitigación de alucinación visual: el checkpoint reproducido muestra una mejora notable en HallusionBench (57,82 frente a 50,73 del base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el razonamiento interno por etiquetas think es un paso previo, pero no se describe un modo agente.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Resolución de problemas de geometría con figuras: el modelo puede recibir un diagrama geométrico y una pregunta, razonar paso a paso en el monólogo interno y emitir la respuesta final en \boxed{}. Es adecuado porque fue entrenado con recompensas verificables sobre Geo3k y tareas matemáticas visuales.
- Tutoría automática de matemáticas: integrado en una plataforma educativa, puede explicar el razonamiento detrás de la solución de un problema visual, mostrando el proceso interno (etiquetas think) y la respuesta final separada, lo que facilita la corrección automática.
- Evaluación de razonamiento en investigación: sirve como checkpoint de referencia para reproducir experimentos de RLVR multimodal y comparar el efecto del razonamiento extendido en distintas tareas (matemáticas, lógica, percepción).
- Análisis de gráficos y tablas en informes: con la base Qwen2.5-VL, puede extraer información de gráficos y responder preguntas cuantitativas, útil en entornos de análisis de datos donde se necesita razonamiento sobre la representación visual.
- Verificación de coherencia visual en pipelines de QA: su mejora en HallusionBench lo hace útil para tareas donde hay que detectar si una respuesta se contradice con la imagen, como en moderación de contenido o control de calidad de descripciones generadas.
- Prototipado de asistentes multimodales con presupuesto de 7B: al caber en GPUs de consumo con cuantización, permite desplegar un asistente que razona sobre capturas de pantalla o fotos en entornos de desarrollo y pruebas.
- Investigación sobre alucinación multimodal: su comportamiento diferenciado en HallusionBench frente al base lo convierte en un punto de partida para estudiar cómo el RLVR afecta a la fidelidad visual.

## Benchmarks y rendimiento

Evaluación controlada en 10 benchmarks (VLMEvalKit + MathRuler), con inferencia greedy idéntica y juez local Qwen2.5-14B-Instruct; Geo3k evaluado de forma determinista con mathruler sobre hiyouga/geometry3k@test.

| Modelo | MathVerse | MathVista | MathVision | LogicVista | WeMath | Geo3k | MMMU | MMStar | HallusionBench | MMVet | Media (10) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen2.5-VL-7B-Instruct | 16,12 | 70,20 | 25,99 | 45,19 | 31,81 | 38,44 | 50,00 | 63,00 | 50,73 | 32,89 | 42,44 |
| Oficial xytian1008/VAPO-Thinker-7B | 38,45 | 74,90 | 31,25 | 50,11 | 47,62 | 44,09 | 58,33 | 66,47 | 48,60 | 34,40 | 49,42 |
| Reproducido VAPO-7B (step 140, mejor validación) | 34,01 | 72,40 | 24,01 | 44,07 | 42,19 | 43,43 | 54,89 | 64,40 | 57,82 | 33,39 | 47,06 |
| Reproducido VAPO-7B (step 188, 2 épocas) | 35,15 | 73,40 | 26,97 | 46,09 | 41,90 | 42,10 | 54,11 | 64,13 | 55,69 | 33,67 | 47,32 |

El checkpoint reproducido queda por debajo del oficial en la mayoría de benchmarks (media 47,06-47,32 frente a 49,42), pero supera al oficial en HallusionBench (57,82 frente a 48,60) y mejora claramente al base en matemáticas visuales y lógica.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (bf16/fp16), aproximadamente 16,6 GB solo para pesos, más memoria para el codificador visual, activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- Cuantización: al ser safetensors de transformers, puede cuantizarse a 8 bits (~8-9 GB) o 4 bits (~5-6 GB) con herramientas estándar (bitsandbytes, AWQ, GPTQ), aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 para mayor throughput; en consumer, RTX 4090 (24 GB) en bf16 o cuantizado, RTX 3090 (24 GB) similar, y GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 16 GB con cuantización.
- Opciones de despliegue: transformers (código de ejemplo en la model card con Qwen2_5_VLForConditionalGeneration y qwen_vl_utils), text-generation-inference (tag endpoints_compatible), y potencialmente vLLM si soporta la arquitectura Qwen2.5-VL; llama.cpp/Ollama dependerían de conversión a GGUF no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 10 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAPO-Thinker-7B-repro (este) | 8,29 B | no disponible | 47,06-47,32 | MIT | Hugging Face |
| VAPO-Thinker-7B oficial | ~8,29 B (base Qwen2.5-VL-7B) | no disponible | 49,42 | no disponible en la información | Hugging Face (xytian1008) |
| Qwen2.5-VL-7B-Instruct (base) | ~8,29 B | no disponible | 42,44 | no disponible en la información | Hugging Face (Qwen) |

La comparativa se limita a los modelos incluidos en la evaluación del autor; no se dispone de datos de otros modelos de razonamiento visual de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al checkpoint oficial en la mayoría de benchmarks (media 47,06-47,32 frente a 49,42), aunque superior en HallusionBench.
- El razonamiento extendido puede degradar tareas de percepción: el propio artículo de referencia aborda la "doble naturaleza" del razonamiento, y en MathVision el checkpoint reproducido (24,01-26,97) queda por debajo del oficial (31,25) y cerca del base (25,99).
- Riesgo de alucinación: aunque mejora en HallusionBench, sigue siendo un modelo de 7B con riesgo inherente de inventar detalles visuales; requiere verificación en producción.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá de lo que herede de Qwen2.5-VL.
- Longitud de contexto no especificada en la información disponible; conviene consultar la model card de Qwen2.5-VL-7B-Instruct para el límite real.
- Licencia MIT permite uso comercial, pero el modelo base Qwen2.5-VL puede tener sus propias condiciones que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una reproducción de investigación, no un modelo validado en producción.
- El formato de respuesta esperado (etiquetas think + \boxed{}) debe respetarse en el prompt para obtener el comportamiento entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/tangziyi1226/VAPO-Thinker-7B-repro
- Artículo de referencia: https://arxiv.org/abs/2509.25848
- Modelo oficial: https://huggingface.co/xytian1008/VAPO-Thinker-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/xytian1008/VAPO-Thinker-train36k
- Dataset de validación: https://huggingface.co/datasets/xytian1008/VAPO-Thinker-val1k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
