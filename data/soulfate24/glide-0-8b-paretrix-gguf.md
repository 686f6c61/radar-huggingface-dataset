# Soulfate24/GLiDE-0.8B-Paretrix-GGUF

## Resumen

GLiDE-0.8B-Paretrix-GGUF es una familia de cuantizaciones GGUF del modelo fastino/GLiDE-0.8B, un modelo de decisión y clasificación zero-shot de aproximadamente 1.000 millones de parámetros construido sobre la arquitectura Qwen3.5. Lo publica el usuario Soulfate24 bajo el paraguas de su Paretrix Quantization Suite, una metodología de cuantización empírica y consciente de activaciones que planifica cada nivel de compresión mediante un knapsack exacto sobre mediciones por clase de tensor, en lugar de aplicar una única familia de bits a toda la red.

El modelo base no es un generador de texto generalista: su pipeline declarado es zero-shot-classification y su propósito es emitir decisiones tipadas (typed decisions) con calibración explícita, es decir, elegir entre opciones predefinidas y acompañar la elección con una distribución de probabilidad calibrada. Esto lo sitúa en la categoría de modelos de enrutamiento, clasificación y decisión para agentes, más que en la de asistentes conversacionales.

La relevancia de este repo concreto reside en la granularidad de sus niveles de cuantización: ofrece catorce variantes entre 431 MiB y 1032 MiB, cada una evaluada contra la referencia BF16 en un conjunto propio llamado JevBench (231 decisiones tipadas) y en las primeras 1.000 preguntas de cuatro flujos de trabajo de agentes, con métricas de fidelidad (respuestas idénticas), calibración (KL sobre distribuciones de opciones, Brier, AUROC) y latencia medida en una RTX 4060 de 8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5, según la model card) |
| Parámetros totales | 1.006.672.704 (dato real de safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (según la model card) |
| Tipos de cuantización | BF16 de referencia, Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, más niveles propietarios Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (Fastino Community License), con LICENSE, NOTICE y licencia Apache-2.0 de Qwen3.5 incluidos |
| Formato de pesos | GGUF (compatible con llama.cpp y gguf-py) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de unos 1.000 millones de parámetros derivado de Qwen3.5, que la model card identifica como Apache-2.0. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos figuran como no disponibles. La model card menciona una "readout quick-think" empleada durante la conversión, lo que sugiere un modo de lectura rápida orientado a producir decisiones en lugar de cadenas de razonamiento largas.

La innovación técnica del repo no está en el modelo base sino en el método de cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, mueve esa clase sola a cada tipo disponible y mide la respuesta contra los logits BF16. Con esas celdas de medición, un knapsack exacto planifica cada nivel y un duelo en el régimen de veredicto (contexto 4096, ocho ejecuciones) decide si el plan sustituye al campeón. El resultado declarado son 25 dominaciones estrictas de Pareto sobre las cuantizaciones estándar de llama.cpp, con build 12420 como referencia de motor.

## Capacidades

- Clasificación zero-shot: asigna una etiqueta entre un conjunto de opciones sin entrenamiento específico por tarea.
- Decisiones tipadas: emite una opción concreta entre alternativas y una distribución de probabilidad sobre ellas, lo que permite umbrales de confianza y abstención.
- Calibración de confianza: las métricas del repo (KL sobre opciones, Brier, AUROC) indican que el modelo está pensado para que su probabilidad declarada sea utilizable en producción.
- Enrutamiento en flujos de agentes: la evaluación cubre las primeras 1.000 preguntas de cuatro flujos de trabajo de agentes, lo que apunta a selección de herramienta o de siguiente paso.
- Conversación: la etiqueta conversational aparece en los metadatos del repo, aunque la función principal declarada es la clasificación.
- Integración con llama.cpp: pesos GGUF listos para inferencia local y compatible con endpoints.
- Capacidades multimodales, de audio o de visión: no disponibles.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el mensaje del usuario y una lista cerrada de categorías o colas (facturación, soporte técnico, reclamación, cancelación) y devuelve la categoría con su probabilidad, lo que permite derivar a un humano cuando la confianza cae por debajo de un umbral. Su contexto de 262.144 tokens permite incluir historial completo de la conversación y políticas internas en el mismo prompt.
- Selección de herramienta en agentes: dado un objetivo y un catálogo de funciones disponibles, el modelo elige qué función invocar como decisión tipada; los niveles Mini-30pc (596 MiB) y Nano-27pc (541 MiB) permiten ejecutar este paso en la misma máquina que el agente sin coste de API.
- Moderación y clasificación de contenido: clasificación zero-shot de textos entrantes en políticas predefinidas, con la distribución de opciones como señal para revisión humana en los casos límite.
- Triaje de tickets en CI/CD o en sistemas de observabilidad: clasificar fallos, alertas o issues en categorías accionables antes de asignarlos a un equipo, usando el nivel Precision-42pc (812 MiB) cuando se requiere fidelidad alta respecto a BF16.
- Despliegue en dispositivos de borde: los niveles Femto-21pc (431 MiB) y Pico-24pc (486 MiB) caben en entornos con poca memoria y mantienen, según la tabla, entre el 88,3 % y el 91,5 % de respuestas idénticas al BF16 en decisiones tipadas, lo que los hace viables para clasificación local en hardware modesto.
- Evaluación de calidad de pipelines de cuantización: el repo sirve como referencia metodológica para equipos que quieran medir el impacto de comprimir un modelo de decisión, ya que publica por nivel la fidelidad, la calibración y la latencia en un hardware concreto (RTX 4060 8 GB, mediana de 39-47 ms por petición).
- Extracción de campos estructurados con elección cerrada: cuando el esquema de salida es un conjunto finito de valores (por ejemplo, tipo de documento o estado de un pedido), el modelo puede formularlo como decisión tipada en lugar de generación libre, reduciendo el riesgo de salidas inválidas.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a JevBench (231 decisiones tipadas) y al conjunto de decisiones tipadas, medidos sobre las primeras 1.000 preguntas de cuatro flujos de agentes. La columna "same" indica el porcentaje de respuestas idénticas a las del BF16.

| Modelo | MiB | JevBench acc · same | typed acc · same | decisive | opt KL | p50 ms |
|---|---:|---|---|---:|---:|---:|
| BF16 (referencia) | 1932 | 85,3 · ref | 61,9 · ref | no disponible | no disponible | 47 |
| Q8_0 (stock) | 1032 | 84,8 · 98,7 | 61,6 · 98,9 | 100,0 | 0,0006 | 40 |
| Fidelity-48pc | 936 | 85,3 · 99,1 | 61,4 · 98,6 | 100,0 | 0,0007 | 40 |
| Precision-42pc | 812 | 83,1 · 97,8 | 61,6 · 98,2 | 100,0 | 0,0012 | 39 |
| Q6_K-imx (stock) | 800 | 84,4 · 98,3 | 61,1 · 97,5 | 100,0 | 0,0025 | 39 |
| Q5_K_M-imx (stock) | 721 | 84,0 · 95,2 | 61,8 · 95,8 | 99,0 | 0,0080 | 41 |
| Quality-36pc | 706 | 84,8 · 97,0 | 61,7 · 97,4 | 100,0 | 0,0025 | 41 |
| Compact-33pc | 651 | 85,3 · 99,1 | 61,7 · 96,7 | 100,0 | 0,0034 | 43 |
| IQ4_XS-imx (stock) | 615 | 85,7 · 94,4 | 62,2 · 89,6 | 96,0 | 0,0259 | 39 |
| Mini-30pc | 596 | 84,0 · 97,4 | 61,1 · 96,6 | 100,0 | 0,0048 | 42 |
| IQ3_M-imx (stock) | 542 | 82,3 · 90,0 | 61,3 · 84,3 | 92,4 | 0,0680 | 42 |
| Nano-27pc | 541 | 82,3 · 94,4 | 61,8 · 94,5 | 98,5 | 0,0101 | 40 |
| Pico-24pc | 486 | 82,7 · 92,6 | 61,5 · 91,5 | 98,0 | 0,0250 | 41 |
| Femto-21pc | 431 | 82,3 · 90,5 | 61,6 · 88,3 | 95,4 | 0,0423 | 41 |

La model card define dos niveles de garantía. El nivel de dos estrellas ("authentic") conserva el 98,5 % de las respuestas del BF16 y el 99,5 % de las decisivas en cada pasada, con KL medio sobre opciones ≤ 0,003 (p95 ≤ 0,015), KLD de desarrollo ≤ 0,015 y Brier y AUROC dentro de 0,005. El nivel de una estrella ("robust") conserva el 97 % de las respuestas y el 99 % de las decisivas, con precisión dentro de 1,5 puntos y Brier dentro de 0,015, AUROC dentro de 0,015, p95 de KL sobre opciones ≤ 0,045 y KLD de desarrollo ≤ 0,05. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 431 MiB y 1032 MiB solo para los pesos, según el nivel elegido; hay que sumar la memoria del contexto, que con la ventana completa de 262.144 tokens puede superar con holgura la de los propios pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para los niveles pequeños; una RTX 4060 de 8 GB es el hardware de referencia de las mediciones publicadas.
- Cabe en GPU de consumo: sí, todos los niveles caben en GPUs de consumo modernas e incluso en iGPU con memoria compartida suficiente para los niveles Femto y Pico.
- Opciones de despliegue: llama.cpp (build 12420 como referencia), gguf-py y cualquier runtime compatible con GGUF; los metadatos indican compatibilidad con endpoints.
- Latencia y throughput: mediana de 39-47 ms por petición en JevBench con una pregunta y dos slots sobre RTX 4060 8 GB; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-0.8B-Paretrix-GGUF | ~1,0 B | 262.144 | Decisión y clasificación zero-shot, cuantización Pareto | fastino-community | Hugging Face, GGUF |
| fastino/GLiDE-0.8B (BF16) | ~1,0 B | 262.144 | Modelo base de decisión | fastino-community | Hugging Face |
| Qwen3.5-0.8B | ~0,8 B | no disponible | Generación de texto generalista | Apache-2.0 | Hugging Face |

La comparación con modelos de clasificación zero-shot de propósito general (por ejemplo, DeBERTa o modelos NLI pequeños) no está disponible en la información proporcionada, y tampoco se ofrecen métricas cruzadas con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado para decidir entre opciones predefinidas; no debe emplearse como generador de texto libre sin validar su comportamiento en esa tarea.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni cobertura lingüística, por lo que la evaluación de sesgo queda enteramente en manos de quien lo despliega.
- Riesgo de alucinación: aunque el formato de decisión tipada lo reduce, la distribución de opciones puede estar mal calibrada fuera de los dominios cubiertos por JevBench y por los cuatro flujos de agentes evaluados.
- Los benchmarks publicados son internos del autor (JevBench y el conjunto typed-decisions) y no están contrastados con evaluaciones independientes.
- La licencia fastino-community no es de código abierto: incluye la obligación de atribución «Built with Fastino GLiDE» y un acuerdo separado por encima de un umbral de ingresos. Es imprescindible revisar LICENSE antes de un uso comercial.
- El contexto declarado de 262.144 tokens no está validado en los benchmarks publicados, que se ejecutan en un régimen de veredicto de 4096 tokens por ocho pasadas; el rendimiento más allá de esa ventana es desconocido.
- Las latencias publicadas corresponden a una única GPU (RTX 4060 8 GB) y a un tipo de petición concreto; no deben extrapolarse a otros hardware o cargas.
- El repo acumula 2.541 descargas y 0 likes en el momento de la consulta, y su fecha de creación es posterior a la de la mayoría de modelos de referencia; la madurez de la suite Paretrix fuera de las mediciones del autor no está contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/GLiDE-0.8B-Paretrix-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-0.8B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Qwen3.5 (Apache-2.0): https://huggingface.co/fastino/GLiDE-0.8B
