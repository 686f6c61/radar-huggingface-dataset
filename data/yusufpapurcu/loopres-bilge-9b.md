# yusufpapurcu/LoopRes-Bilge-9B

## Resumen

LoopRes-Bilge-9B es un derivado de investigación comunitario del modelo turco BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, que lo reconvierte en un transformer recurrente en profundidad (looped transformer). El autor, yusufpapurcu, aplica técnicas de LoopRes, gating selectivo de salida y especialización de bajo rango por paso para reutilizar el núcleo central de 18 capas varias veces durante la inferencia, sin reentrenar el backbone completo.

El modelo mantiene los 9.030 millones de parámetros del backbone Qwen3 de 36 capas y añade solo 171,1 millones de parámetros de bucle (+1,89%), alcanzando 9.203 millones totales. Al ejecutar el núcleo intermedio tres veces se obtienen 72 capas efectivas en inferencia, con una mejora reportada del +6,31% relativo en la suite oficial turca de cuatro tareas de TÜBİTAK BİLGEM y del +6,62% en la suite estándar de cinco tareas turco-inglés.

Su relevancia actual reside en que demuestra escalado de profundidad en tiempo de test (test-time depth scaling) controlable mediante el parámetro num_loop_steps, con ganancias monótonas de 60,84% a 63,03% en la suite turca. Está orientado a razonamiento y generación de texto en turco e inglés, con licencia comunitaria propia (bilge-community-1.0) que conviene revisar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3ForCausalLM) con bucle recurrente en profundidad (looped transformer) y LoopRes |
| Parámetros totales | 9.202.791.424 (9,20B) |
| Parámetros activos | No aplica (no es MoE); 171,1M corresponden a módulos de bucle |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada en la información proporcionada) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El backbone es un Qwen3ForCausalLM de 36 capas y 9,03B parámetros. LoopRes-Bilge-9B lo particiona en tres etapas: un preludio de 9 capas (0..8) que se ejecuta una vez por token, un núcleo recurrente de 18 capas (9..26, organizado en 3 bloques de 6 capas) que se ejecuta num_loop_steps veces, y una coda de 9 capas (27..35) más RMSNorm y cabeza LM. El paso 0 actúa como pasada anclada a la identidad y cachea las salidas de frontera de bloque en el banco de memoria LoopRes; los pasos t >= 1 son pasadas de refinamiento.

En cada frontera de bloque del núcleo (capas 9, 15 y 21) se inyecta una atención residual LoopRes con ventana sobre el estado del preludio, los estados de bloque del paso anterior y los del paso actual, mediante claves estáticas con aprendizaje y claves de contenido con RMSNorm, proyectadas a través de un cuello de botella de bajo rango (entry_bottleneck_dim=512). Cada paso de refinamiento activa adaptadores LoRA específicos de paso (rank=48, alpha=96) sobre las proyecciones de atención y MLP del núcleo, compartiendo las 18 capas base. Además, una compuerta selectiva de salida por token (gate_bottleneck_dim=256, factor 2.0 * sigmoid) mezcla el estado en curso con la salida refinada. No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en turco e inglés.
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple (ARC-Challenge, HellaSwag, PIQA en turco).
- Razonamiento matemático de varios pasos y resolución de problemas verbales (GSM8K-TR, Bilge-Tiny-MathQs).
- Escalado de profundidad en tiempo de inferencia mediante num_loop_steps=1, 2 o 3, ajustando el coste computacional al presupuesto disponible.
- Razonamiento multi-step implícito a través de las pasadas de refinamiento del núcleo recurrente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no documentadas en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).
- Modo thinking explícito con etiquetas think: no documentado en la información proporcionada.

## Casos de uso

- Razonamiento matemático en turco: el modelo mejora de 52,62% a 59,97% en GSM8K-TR con num_loop_steps=3, por lo que resulta adecuado para tutorización o resolución asistida de problemas verbales en turco con pasos intermedios.
- Preguntas de opción múltiple y evaluación educativa: con 52,73% en ARC-Challenge-TR y 72,80% en PIQA-TR, puede emplearse para generar y validar preguntas de ciencia y sentido común en turco.
- Investigación sobre transformers recurrentes: sirve como banco de pruebas para estudiar escalado de profundidad en inferencia, ya que permite comparar el mismo backbone con 36, 54 y 72 capas efectivas cambiando un solo parámetro.
- Generación de texto en turco para contenido divulgativo: el modelo conserva el rendimiento del backbone en tareas de lenguaje general (HellaSwag-TR en torno al 66%), útil para redacción asistida en turco.
- Ajuste fino eficiente sobre el núcleo recurrente: al congelar el backbone y entrenar solo los 171,1M parámetros de bucle, es viable adaptar el modelo a dominios concretos con recursos limitados.
- Evaluación comparativa de técnicas de bucle: permite reproducir y contrastar LoopRes, gating selectivo y LoRA por paso frente al modelo base en un mismo entorno de evaluación.
- Despliegue con control de coste: para respuestas cortas conviene num_loop_steps=1 (mejor resultado en Bilge-Tiny-MathQs, 70,26%), mientras que tareas de razonamiento se benefician de num_loop_steps=3.

## Benchmarks y rendimiento

| Benchmark (métrica, N) | Bilge-9B-base (36 capas) | LoopRes step=1 (36 ef.) | LoopRes step=2 (54 ef.) | LoopRes step=3 (72 ef.) |
|---|---:|---:|---:|---:|
| ARC-Challenge-TR (acc_norm, 1.172) | 45,48% | 48,21% | 50,60% | 52,73% |
| GSM8K-TR (5-shot EM, 1.319) | 52,62% | 55,42% | 59,67% | 59,97% |
| HellaSwag-TR (acc_norm, 1.554) | 66,73% | 67,25% | 65,57% | 66,60% |
| PIQA-TR (acc_norm, 1.838) | 72,31% | 72,47% | 72,25% | 72,80% |
| Media oficial 4 tareas turcas | 59,29% | 60,84% | 62,02% | 63,03% |
| ARC-Challenge-EN (acc_norm, 1.172) | 49,15% | 50,17% | 53,41% | 53,16% |
| Media estándar 5 tareas (TR4 + ARC-EN) | 57,26% | 58,70% | 60,30% | 61,05% |
| Bilge-Tiny-MathQs (4-shot EM, 306) | 65,03% | 70,26% | 53,92% | 53,92% |

Nota del autor: en Bilge-Tiny-MathQs con max_new_tokens=256, los pasos 2 y 3 generan derivaciones más largas que se truncan antes de imprimir el resultado final; para respuestas cortas recomienda num_loop_steps=1 o elevar el límite de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para margen operativo.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado.
- En GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) en bf16 con contexto corto; en GPUs de 16 GB requeriría cuantización, no documentada en la información proporcionada.
- Coste computacional del bucle: num_loop_steps=3 ejecuta el núcleo de 18 capas tres veces, por lo que el coste de inferencia se aproxima al de un modelo de 72 capas efectivas; num_loop_steps=1 es el más económico.
- Opciones de despliegue: transformers con custom_code (requiere cargar el código personalizado del repositorio); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopRes-Bilge-9B | 9,20B (72 capas ef. con step=3) | No disponible | 63,03% media 4 tareas TR | bilge-community-1.0 | Hugging Face |
| Bilge-9B-base | 9,03B (36 capas) | No disponible | 59,29% media 4 tareas TR | Bilge (TÜBİTAK BİLGEM) | Hugging Face |
| LoopRes (NUS-HPC-AI-Lab) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3 (familia base) | Variable | No disponible | No evaluado en la información | Apache 2.0 (según familia Qwen3) | Hugging Face |

La comparación más directa es con su propio backbone: LoopRes-Bilge-9B supera a Bilge-9B-base en +3,74 pp en la media turca y +3,79 pp en la media de cinco tareas, a cambio de un +1,89% de parámetros adicionales y un mayor coste de cómputo en los pasos de bucle. No se dispone de datos de benchmarks frente a otros modelos turcos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado de investigación comunitaria: no está afiliado ni respaldado por TÜBİTAK BİLGEM, según indica el propio autor.
- Licencia bilge-community-1.0 (license: other): es imprescindible revisar los términos del archivo LICENSE antes de cualquier uso comercial; las condiciones exactas no se detallan en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinación.
- Sesgos: no documentados en la información proporcionada; al entrenarse principalmente en turco e inglés, el rendimiento en otros idiomas no está garantizado.
- Cobertura limitada de idiomas: solo turco e inglés.
- Longitud de contexto no especificada: no se puede confirmar el soporte para contextos largos.
- El bucle no mejora todas las tareas: HellaSwag-TR empeora ligeramente con step=3 (-0,13 pp frente al base) y Bilge-Tiny-MathQs cae con step=2/3 por truncamiento de derivaciones largas.
- Requiere custom_code en transformers: la carga estándar puede fallar sin el código personalizado del repositorio.
- Escaso soporte comunitario: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación externa.
- Compatibilidad con motores de inferencia optimizados (vLLM, TGI, llama.cpp) no confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/LoopRes-Bilge-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio LoopRes (referencia técnica): https://huggingface.co/NUS-HPC-AI-Lab/LoopRes
- Benchmark ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Benchmark GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Benchmark HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Benchmark PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Benchmark Bilge-Tiny-MathQs: https://huggingface.co/datasets/BILGEM-AI/Bilge-Tiny-MathQs
