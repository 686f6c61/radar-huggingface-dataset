# ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF es una cuantización GGUF de precisión mixta del modelo Swift Qwen4-35B-A3B, desarrollado por UkisAI como derivado de Qwen4-35B-A3B (Qwen). El modelo base es un transformer MoE con atención híbrida, y la variante Swift se centra en reducir el número de tokens de razonamiento (thinking tokens) sin sacrificar calidad: según la model card, usa un 54,2 % menos de tokens de pensamiento en mediana (48,2 % menos en media) en Terminal-Bench 2.1 mientras mejora las puntuaciones del modelo base en código, matemáticas, seguimiento de instrucciones y tareas agénticas.

Esta versión concreta (GSQ-RCO) es una cuantización GGUF mixta por tensor construida sobre las asignaciones de precisión y los tensores GSQ-RCO del release de ISTA-DASLab, empaquetada para llama.cpp. El repositorio ocupa 60,9 GB, lo que sugiere múltiples niveles de cuantización o una cuantización de alta precisión para un modelo de 35B totales con 3B activos. La licencia es Apache 2.0.

El interés actual radica en la combinación de eficiencia de razonamiento (menos tokens de pensamiento por respuesta), arquitectura MoE con solo 3B parámetros activos y disponibilidad en formato GGUF para despliegue local. No obstante, la información pública disponible es limitada: no se detallan idiomas, tipos de cuantización concretos ni especificaciones completas de arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (según model card) |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF de precisión mixta GSQ-RCO (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Swift Qwen4-35B-A3B parte de Qwen4-35B-A3B, un transformer MoE con atención híbrida y 35B parámetros totales de los que 3B están activos por token. UkisAI aplica un post-entrenamiento orientado a la eficiencia de razonamiento: identifica tokens de alta entropía asociados a "sobrepensamiento patológico" y los penaliza sin recompensar directamente una longitud de razonamiento más corta. La receta combina destilación on-policy contextual (arXiv:2608.07935) con adaptive entropy-sparing (arXiv:2611.11901) y añade destilación on-policy con módulos desacoplados adaptada a la arquitectura MoE de atención híbrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza la reducción agresiva de tokens y mejoras en matemáticas y código, mientras que las capas de atención se anclan con KL respecto al base para preservar la precisión agéntica de horizonte largo.

La cuantización GSQ-RCO de este repositorio reutiliza las asignaciones por tensor y los tensores GSQ-RCO sin modificar del release de ISTA-DASLab, es decir, una cuantización de precisión mixta que asigna distintos niveles de bits según la sensibilidad de cada tensor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (menos tokens de pensamiento que el base).
- Codificación y matemáticas: mejoras reportadas de +7,1 pp en LiveCodeBench y +1,3 pp en AIME 2026 frente al base.
- Tareas agénticas y de terminal: +7,0 pp en Terminal-Bench 2.1 y +1,2 pp en DeepSWE v1.1.
- Seguimiento de instrucciones (mejora reportada sin cifra concreta).
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face), lo que implica capacidades multimodales de entrada imagen y texto.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento eficiente con etiquetas think (según la model card).

## Casos de uso

- Agentes de terminal y automatización de shell: el modelo está evaluado en Terminal-Bench 2.1 y DeepSWE v1.1, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de línea de comandos, con menos tokens de razonamiento por paso.
- Generación de código en producción: con mejoras en LiveCodeBench, puede integrarse en pipelines de revisión y generación de parches, y su formato GGUF permite desplegarlo en infraestructura propia con llama.cpp.
- Asistencia matemática y resolución de problemas: la mejora en AIME 2026 lo hace adecuado para tutores o verificadores de demostraciones donde importa la precisión del razonamiento y el coste por respuesta.
- Despliegue local en estaciones de trabajo: al ser un MoE de 3B activos en GGUF, permite inferencia en hardware de consumo con cuantización agresiva, útil para prototipado sin GPU de datacenter.
- Análisis de imágenes con texto (image-text-to-text): el pipeline declarado permite tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes, aunque no se detallan los benchmarks multimodales.
- Razonamiento de horizonte largo en agentes multi-paso: la receta de entrenamiento ancla las capas de atención para preservar la precisión agéntica, lo que lo hace apto para flujos con muchas interacciones encadenadas.
- Reducción de costes de inferencia en producción: el ahorro de tokens de pensamiento (54,2 % en mediana) reduce directamente el coste por consulta en servicios de razonamiento.

## Benchmarks y rendimiento

Los datos de la model card comparan Swift Qwen4-35B-A3B con Qwen4-35B-A3B (base). Las puntuaciones son medias sobre cinco semillas (0-4) para evaluaciones de un solo turno.

| Benchmark | Cambio frente al base |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de pensamiento (mediana, Terminal-Bench 2.1) | -54,2 % |
| Tokens de pensamiento (media) | -48,2 % |

No se han publicado en la información disponible los valores absolutos de estos benchmarks ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 60,9 GB, lo que corresponde probablemente a la suma de varios ficheros de cuantización. Una cuantización de ~4 bits de un modelo de 35B rondaría los 18-20 GB, y una de ~8 bits los 35-38 GB, pero los niveles concretos no están especificados.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un MoE de 35B totales requiere al menos 24 GB de VRAM en cuantización de 4 bits para caber en una RTX 4090; para precisión mayor se necesitarían A100 (40/80 GB) o H100.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) con cuantización de 4 bits, y en GPUs de 16 GB solo con cuantizaciones muy agresivas y posible offload a CPU; no confirmado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otras herramientas compatibles con GGUF como Ollama o LM Studio son plausibles pero no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantización mixta; razonamiento eficiente |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Modelo original de Qwen; referencia de comparación |
| Swift-Qwen4-35B-A3B (safetensors) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Versión sin cuantizar del mismo modelo |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B totales / 3B activos | no disponible | no disponible | GGUF | Cuantización GSQ-RCO del base, sin el post-entrenamiento Swift |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento se limita a las mejoras relativas reportadas frente al base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen4, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; la reducción de tokens de pensamiento podría aumentar el riesgo de respuestas precipitadas en tareas de razonamiento complejo, aunque la model card reporta mejoras de precisión.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar un rendimiento multilingüe o conversaciones de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los tensores GSQ-RCO de ISTA-DASLab, cuyas licencias no se detallan.
- Madurez: el repositorio tiene 0 descargas y 6 likes, creado en diciembre de 2026; es un release muy reciente y con poca validación externa.
- Cuantización: al ser precisión mixta, el rendimiento puede degradarse respecto al modelo en safetensors; no se publican evaluaciones de la versión GGUF frente a la original.
- Producción: sin datos de latencia, throughput ni estabilidad en despliegues largos, se recomienda validación propia antes de usar en sistemas críticos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Swift Qwen4-35B-A3B (safetensors): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web de UkisAI: https://ukisai.com
- Página de producto Swift: https://ukisai.com/products/swift
- Configuraciones de evaluación: https://github.com/UkisAI/Benchmark_configs
- Paper de destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Licencia Apache 2.0: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/main/LICENSE-APACHE-2.0
