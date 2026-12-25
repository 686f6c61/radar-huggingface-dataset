# Soulfate24/d1-2B-Paretrix-GGUF

## Resumen

d1-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo LiquidAI/d1-2B, un modelo de decisión multimodal de 1.728.801.600 parámetros (aproximadamente 1,73 mil millones) desarrollado por LiquidAI y cuantizado por el usuario Soulfate24 mediante su suite Paretrix. El modelo original emplea la familia de arquitectura "liquid" (etiquetas lfm3, system-one, hybrid) y está orientado a decisiones tipadas ("typed decisions"), clasificación, extracción y calibración, además de tareas de visión y texto-imagen (pipeline image-text-to-text).

La relevancia de esta publicación reside en la metodología de cuantización: frente a las cuantizaciones uniformes estándar, Paretrix planifica cada nivel ("rung") mediante un problema de mochila exacto sobre mediciones de activaciones por clase de tensor, buscando la frontera de Pareto entre tamaño y fidelidad. El resultado son 13 variantes que abarcan desde Q8_0 (1761 MiB) hasta IQ2_M-imx (640 MiB), con métricas de fidelidad frente al BF16 de referencia (3306 MiB) en conjuntos de evaluación propios (JevBench, typed-decisions y JevOCRBench).

El modelo declara soporte para 16 idiomas (incluido el español), una ventana de contexto de 128.000 tokens y licencia lfm1.0. Su tamaño lo sitúa en el rango "edge" y permite su despliegue en GPU de consumo, como muestra el propio autor al medir latencias sobre una RTX 4060 de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia lfm3, etiquetas "liquid", "hybrid", "system-one"); transformer híbrido multimodal con proyector de visión; no se detalla la composición exacta |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx, además de las variantes Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc y Pico-24pc; cuantización híbrida con imatrix y proyector de visión cuantizado (Paretrix-Balanced, de 361 a 234 MiB) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (campo license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (repo de 27,6 GB con múltiples variantes); el modelo base se publica en safetensors bajo transformers |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B pertenece a la familia "liquid" de LiquidAI, asociada a las etiquetas lfm3, system-one y decision-model, y está catalogado como multimodal (visión y texto-imagen). Esta ficha corresponde a una redistribución cuantizada en GGUF, por lo que la información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones de inferencia del modelo original como decodificación especulativa o atención lineal.

La contribución técnica documentada es la metodología Paretrix: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se modifica individualmente a cada tipo de cuantización y se mide frente a los logits del BF16; después, un problema de mochila exacto planifica cada nivel a partir de esas celdas de medición, y un "duelo" en el régimen de veredicto (contexto 4096 por 8) decide si el plan sustituye al campeón. El autor reporta 33 dominaciones estrictas de Pareto, y las mediciones se heredan entre modelos de la misma familia.

## Capacidades

- Decisión tipada ("typed decisions") y clasificación: el modelo está orientado a producir respuestas estructuradas del tipo sí/no o de opción cerrada, con tablas de calibración y temperaturas ajustadas en la cuantización.
- Extracción de información y tareas de decisión evaluadas con JevBench (231 decisiones tipadas) y el conjunto typed-decisions (primeras 1.000 preguntas de cuatro flujos de agentes).
- Visión e imagen-texto: soporta preguntas visuales de tipo sí/no, evaluadas mediante JevOCRBench (300 filas), con un proyector de visión cuantizado incluido en los GGUF.
- Capacidad de calibración: la suite documenta divergencia KL sobre distribuciones de opciones, Brier y AUROC frente al BF16.
- Multilingüismo declarado en 16 idiomas, incluido el español.
- Integración con llama.cpp (build 13415, que incorpora los PR #31802 y #34380) y gguf-py; etiquetas "endpoints_compatible" y "conversational".
- No se documenta tool calling ni function calling explícito en la información disponible.
- No se documenta razonamiento multi-paso ni modo de pensamiento con etiquetas think en la información disponible.

## Casos de uso

- Clasificación binaria en producción: el modelo está calibrado para decisiones sí/no con AUROC medido (0,792 en BF16 sobre JevOCRBench), lo que permite usarlo como clasificador ligero con umbral ajustable.
- Extracción de campos estructurados de documentos: al estar entrenado en decisiones tipadas y con proyector de visión, puede extraer valores de imágenes y formularios convirtiendo cada campo en una decisión cerrada.
- Flujos de agentes con preguntas cerradas: el benchmark typed-decisions se construye con las primeras 1.000 preguntas de cuatro flujos de agentes, por lo que el modelo encaja como filtro de decisión dentro de pipelines de agentes.
- Verificación OCR y control de calidad visual: JevOCRBench (300 filas, pregunta visual de sí/no) demuestra su uso para validar que una transcripción coincide con la imagen.
- Despliegue en edge o en portátiles con GPU de consumo: las variantes Compact-33pc (1120 MiB) y Mini-30pc (1026 MiB) permiten ejecutar en GPU de 8 GB con latencias medidas de 46-48 ms p50 por petición en una RTX 4060.
- Filtrado y moderación en tiempo real: con p50 de ~45-54 ms por petición en la RTX 4060, las variantes Q8_0 a Compact-33pc son adecuadas para clasificación de alto volumen por debajo de 60 ms.
- Evaluación comparativa de cuantizaciones: el propio repo sirve como referencia para estudiar el compromiso tamaño-fidelidad entre 640 MiB (IQ2_M-imx) y 1761 MiB (Q8_0).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (BF16 de referencia frente a las variantes Paretrix y las estándar). "acc/same" = precisión en la tarea y porcentaje de respuestas idénticas al BF16; "decisive" = porcentaje mínimo de respuestas decisivas conservadas; "opt KL" = máxima KL media entre distribuciones de opciones; "p50" = latencia mediana en RTX 4060 8 GB.

| Modelo | MiB | JevBench acc / same | typed acc / same | JevOCRBench acc / AUROC / same | Decisive | opt KL | p50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 3306 | 76,6 / ref | 60,0 / ref | 72,7 / 0,792 / ref | - | - | 61 |
| Q8_0 (stock) | 1761 | 76,6 / 99,6 | 60,4 / 98,7 | 73,0 / 0,794 / 99,7 | 100,0 | 0,0002 | 54 |
| Fidelity-48pc | 1590 | 76,6 / 99,1 | 60,3 / 99,0 | 73,3 / 0,794 / 98,7 | 100,0 | 0,0002 | 47 |
| Precision-42pc | 1401 | 76,6 / 99,6 | 61,1 / 97,4 | 72,0 / 0,795 / 97,3 | 100,0 | 0,0006 | 45 |
| Q6_K-imx (stock) | 1362 | 76,6 / 99,6 | 61,2 / 97,3 | 72,0 / 0,796 / 98,0 | 100,0 | 0,0008 | 49 |
| Quality-36pc | 1215 | 76,6 / 98,7 | 59,9 / 96,5 | 73,0 / 0,794 / 98,3 | 99,5 | 0,0015 | 50 |
| Q5_K_M-imx (stock) | 1200 | 77,9 / 98,3 | 60,2 / 96,4 | 72,7 / 0,800 / 97,3 | 99,5 | 0,0022 | 49 |
| Compact-33pc | 1120 | 76,2 / 97,8 | 60,2 / 97,0 | 73,3 / 0,797 / 98,0 | 99,5 | 0,0018 | 48 |
| Mini-30pc | 1026 | 77,1 / 96,1 | 61,0 / 95,1 | 72,0 / 0,795 / 93,3 | 99,0 | 0,0054 | 46 |
| IQ4_XS-imx (stock) | 957 | 77,1 / 93,5 | 61,3 / 90,2 | 71,0 / 0,782 / 91,7 | 98,5 | 0,0101 | 52 |
| Nano-27pc | 932 | 78,4 / 94,4 | 60,1 / 91,2 | 75,0 / 0,814 / 94,3 | 98,5 | 0,0087 | 50 |
| Pico-24pc | 838 | 77,5 / 93,1 | 61,5 / 91,7 | 69,7 / 0,773 / 91,7 | 98,0 | 0,0112 | 48 |
| IQ3_M-imx (stock) | 829 | 76,2 / 94,8 | 60,4 / 85,0 | 67,3 / 0,744 / 83,3 | 97,1 | 0,0269 | 47 |
| IQ2_M-imx (stock) | 640 | 77,1 / 86,6 | 60,8 / 77,9 | 70,7 / 0,773 / 78,7 | 91,0 | 0,0830 | 49 |

Criterios de estrellado declarados por el autor: dos estrellas ("autenticidad") exigen conservar el 98,5 % de las respuestas del BF16 y el 99,5 % de las decisivas en cada pasada, con KL de opciones media ≤ 0,003 (p95 ≤ 0,015), KLD de desarrollo ≤ 0,015 y Brier y AUROC dentro de 0,005; una estrella ("robustez") exige conservar el 97 % de las respuestas y el 99 % de las decisivas, con precisión a menos de 1,5 puntos y Brier a menos de 0,015. Se marcan con dos estrellas Fidelity-48pc y con una Compact-33pc.

## Requisitos de hardware

- VRAM según la variante: de 640 MiB (IQ2_M-imx) a 1761 MiB (Q8_0) de pesos; con petición en contexto 4096 el uso real añade la caché KV.
- GPU de consumo: el autor mide latencias en una RTX 4060 de 8 GB; todas las variantes caben holgadamente en ese requisito, desde Pico-24pc (838 MiB) hasta Q8_0 (1761 MiB).
- GPU de centro de datos: no se publican mediciones en A100, H100 ni RTX 4090; dado el tamaño, cualquier GPU con 4 GB o más es suficiente para las variantes más comprimidas.
- Despliegue: llama.cpp (build 13415 con los PR #31802 y #34380) y gguf-py; el pipeline declarado es transformers image-text-to-text para el modelo base. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia: p50 entre 45 y 61 ms por petición JevBench (una pregunta, dos slots) en RTX 4060 8 GB; BF16 61 ms, Fidelity-48pc 47 ms, Q8_0 54 ms, IQ2_M-imx 49 ms.
- Throughput: no disponible.
- Nota de ejecución: la model card indica leer todo el prompt en un único lote (opciones -b y -ub al menos tan grandes como los tokens del prompt).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| d1-2B-Paretrix-GGUF (esta ficha) | 1.728.801.600 | 128.000 | lfm1.0 | GGUF en Hub, 13 variantes | Cuantizaciones Paretrix; métricas propias en JevBench, typed-decisions, JevOCRBench |
| LiquidAI/d1-2B (base) | 1.728.801.600 | 128.000 | lfm1.0 | Safetensors en Hub | Modelo de referencia BF16 (3306 MiB) |
| Q8_0 / Q6_K-imx / IQ4_XS-imx / IQ3_M-imx / IQ2_M-imx estándar | 1.728.801.600 | 128.000 | lfm1.0 | En el mismo repo | Cuantizaciones uniformes con imatrix, usadas como línea base; Paretrix las domina en la mayoría de los puntos |
| Alternativas de otros fabricantes de ~1-3B | no disponible | no disponible | no disponible | no disponible | No hay datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Licencia lfm1.0: aunque el campo license aparece como "other", el nombre es lfm1.0 y el enlace apunta al archivo LICENSE; los términos de uso comercial deben verificarse en dicho archivo antes de desplegar.
- Riesgo de alucinación: las métricas de precisión son moderadas (exactitud de 60,0 en typed-decisions y 72,7 en JevOCRBench en BF16); no es un modelo de generación abierta, sino de decisión cerrada.
- Cuantización agresiva: por debajo de Compact-33pc la fidelidad cae (Mini-30pc conserva el 95,6 % de respuestas idénticas en desarrollo y el 93,3 % en JevOCRBench; IQ2_M-imx baja al 86,6 % en JevBench y tiene KL de 0,0830). El autor recomienda no bajar de Pico en modelos de decisión.
- Evaluaciones propias del autor: los benchmarks son diseños del propio cuantizador (JevBench, JevOCRBench, typed-decisions), no estándares públicos como MMLU, HumanEval o GSM8K; no son directamente comparables con terceros.
- Contexto y ejecución: los benchmarks se midieron en régimen de contexto 4096×8, no en la ventana máxima de 128.000; a contextos largos el comportamiento puede degradarse.
- Idioma: la etiqueta "es" está declarada, pero no hay evaluación específica por idioma publicada.
- Construcción de llama.cpp: se requiere una build concreta (13415 con los PR #31802 y #34380) que añade temperaturas y tablas de calibración; versiones anteriores pueden dar resultados diferentes.
- Requisito de lote completo del prompt: con -b y -ub menores que la longitud del prompt el modelo puede comportarse de forma distinta; hay que ajustar ambos parámetros al tamaño del prompt.
- Sin benchmark de tool calling ni de agentes multi-paso más allá de las 1.000 preguntas de typed-decisions, por lo que el soporte de agentes no está validado.

## Enlaces

- https://huggingface.co/Soulfate24/d1-2B-Paretrix-GGUF
- https://huggingface.co/LiquidAI/d1-2B
- https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- https://github.com/ggml-org/llama.cpp
- PR de llama.cpp #31802 y PR #34380 (citados en la model card como necesarios para la build 13415)
