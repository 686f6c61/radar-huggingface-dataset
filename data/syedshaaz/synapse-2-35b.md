# SYEDSHAAZ/Synapse-2-35B

## Resumen

Synapse-2-35B es un modelo de generación de texto de tipo Mixture-of-Experts (MoE) desarrollado por SYEDSHAAZ, derivado mediante un adaptador del modelo base Qwen/Qwen4-35B-A3B y publicado bajo licencia Apache 2.0. Su propuesta principal es combinar razonamiento de alta calidad con un coste de memoria constante: la model card declara una arquitectura híbrida en la que las 40 capas usan atención lineal o estado sináptico de peso rápido, con un estado activo fijo de 26,25 MB por secuencia y 0,00 MB/token de crecimiento de caché KV.

El modelo declara 35B parámetros totales con unos 3B activos gracias al enrutamiento MoE, y se presenta como alternativa a modelos híbridos como NVIDIA Nemotron-3-Nano-30B-A3B, Moonshot Kimi-Linear-48B-A3B o TII Falcon-H1-34B, que mantienen capas de atención global residuales con crecimiento de memoria en contextos largos. Además, el autor enfatiza el modo de razonamiento directo sin etiquetas think, es decir, respuestas en una sola pasada greedy sin tokens de borrador de razonamiento.

Es relevante ahora porque los modelos de razonamiento abiertos suelen gastar decenas de miles de tokens de razonamiento en problemas complejos, mientras que las alternativas recurrentes puras pierden precisión en tareas científicas. Synapse-2-35B intenta cubrir ambos extremos con un único checkpoint y pesos abiertos, aunque con advertencias importantes sobre el runtime real de las implementaciones estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal y estado sináptico de peso rápido (40 capas, O(1) de memoria activa) |
| Parametros totales | 35B (denominación del modelo; no se detalla el desglose exacto) |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible de forma explícita (la model card menciona escenarios de 256K tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado por el autor (36,1 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) y GGUF (repo SS-Labs/Synapse-2-35B-GGUF) |

## Arquitectura y entrenamiento

Synapse-2-35B parte de Qwen/Qwen4-35B-A3B y se presenta como un adaptador sobre dicho modelo base. La innovación declarada es la conversión de todas las capas de atención global restantes en atención de estado fijo y estado sináptico de peso rápido, de modo que cada capa opera en O(1) respecto a la longitud de la secuencia: 26,25 MB por secuencia de estado activo y 46,37 MB de buffer preasignado total, sin crecimiento de KV por token. La model card afirma que esto cubre el 100% de las capas, a diferencia de híbridos como Nemotron-3-Nano, Kimi-Linear o Falcon-H1, que dejan entre un 10% y un 25% de capas de atención global.

El autor menciona un "dynamic router gate" privado y un runtime de atención O(1) que no están incluidos en el checkpoint público: las implementaciones estándar (Ollama, LM Studio, llama.cpp, vLLM) cargan los expertos MoE fusionados con una caché KV O(T) convencional. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El énfasis en razonamiento directo sin etiquetas think sugiere un post-entrenamiento orientado a respuestas de una sola pasada, pero el procedimiento exacto no está documentado.

## Capacidades

- Generación de texto y razonamiento matemático de alto nivel (GSM8K, MATH-500, AIME, HMMT).
- Generación de código (HumanEval con 92,07% de pass@1 declarado).
- Razonamiento científico y de conocimiento general (MMLU-Pro, GPQA Diamond).
- Seguimiento de instrucciones verificable (IFEval, IFBench).
- Modo de razonamiento directo sin etiquetas think, con respuestas en una sola pasada greedy.
- Memoria constante en contextos largos según el diseño declarado (0,00 MB/token de crecimiento KV en el runtime O(1) completo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo sin etiquetas think reduce el coste por consulta.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento matemático en producción: el modelo declara 96,21% en GSM8K y 93,60% en MATH-500 sin etiquetas think, lo que permite resolver problemas con una sola pasada y sin el coste de latencia de miles de tokens de borrador.
- Generación de código asistida: con 92,07% en HumanEval, puede integrarse en asistentes de autocompletado o revisión de código donde el coste por token de salida sea crítico.
- Procesamiento de documentos largos: el diseño O(1) de memoria activa (26,25 MB fijos por secuencia en el runtime completo) permite procesar prompts de cientos de miles de tokens sin crecimiento de caché KV, adecuado para análisis de contratos, informes o logs extensos.
- Atención al cliente multi-turno: conversaciones largas con coste de memoria plano, siempre que el runtime utilized sea el completo y no una implementación estándar con caché KV O(T).
- Evaluación científica y QA técnico: 80,12% en MMLU-Pro y 70,71% en GPQA Diamond sin modo thinking lo hacen útil para pipelines de preguntas y respuestas técnicas con presupuesto de tokens acotado.
- Investigación sobre arquitecturas lineales: el checkpoint y el adaptador sobre Qwen4-35B-A3B sirven como referencia reproducible para estudiar el compromiso entre memoria constante y precisión en tareas de razonamiento.
- Despliegue local con cuantización: el GGUF Q4_K_M de 36,1 GB permite ejecutar el modelo en estaciones de trabajo con GPU de consumo alta gama mediante Ollama o llama.cpp.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos con la anotación "0 etiquetas think" en el modo de razonamiento directo, salvo IFEval e IFBench):

| Benchmark | Metrica | Resultado declarado |
|---|---|---|
| GSM8K (test) | pass@1 | 96,21% |
| MATH-500 (test) | pass@1 | 93,60% |
| HumanEval (test) | pass@1 | 92,07% |
| IFEval | Prompt-Level Loose | 83,55% (80,78% Strict) |
| MMLU-Pro (test) | pass@1 | 80,12% |
| GPQA Diamond | pass@1 | 70,71% |
| AIME 2026 | pass@1 | 50,00% |
| HMMT Feb 2026 | pass@1 | 33,33% |
| IFBench | Prompt-Level Loose | 29,00% |

La model card también reporta una comparativa agregada de 9 benchmarks y 15.117 preguntas ejecutada con vLLM en bf16: Synapse-2-35B con expertos fusionados sin gating obtiene 81,72% micro y 70,72% Loose macro (5,74M tokens); la versión completa con gating O(1) obtiene 80,92% / 69,84% (5,55M tokens); y Qwen/Qwen4-35B-A3B de referencia obtiene 80,84% / 69,14% (7,62M tokens). El GGUF Q4_K_M no ha sido evaluado por separado según el autor. Estos datos no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 70 GB solo para pesos de 35B parámetros, más estado de atención (46,37 MB por secuencia en el runtime completo), lo que exige GPUs de 80 GB (A100, H100) o sharding multi-GPU.
- Cuantización Q4_K_M: el GGUF publicado ocupa 36,1 GB, por lo que requiere GPUs con al menos 40-48 GB de VRAM para cargar cómodamente en memoria (A6000, A100 80GB, H100) o configuraciones con offload parcial.
- GPU de consumo: no cabe en RTX 4090 (24 GB) a Q4_K_M completo; sería necesario offload a RAM del sistema o cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: Ollama, LM Studio y llama.cpp con el GGUF Q4_K_M; vLLM en bf16 para el checkpoint safetensors según la propia model card.
- Advertencia de runtime: las herramientas estándar cargan los expertos fusionados con caché KV O(T); el router dinámico y la atención O(1) completos no están incluidos en el checkpoint público.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| Synapse-2-35B | 35B totales / ~3B activos | MoE híbrido, O(1) de memoria en las 40 capas | No disponible (escenarios de 256K mencionados) | MMLU-Pro 80,12%; MATH-500 93,60%; GPQA Diamond 70,71% | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | MoE transformer estándar | No disponible | 80,84% micro / 69,14% Loose macro en la comparativa del autor | No disponible en la información |
| NVIDIA Nemotron-3-Nano | 30B totales / 3B activos | Híbrido Mamba-2 con capas de atención global residuales | No disponible | Superado por Synapse-2-35B según el autor; sin cifras propias en la información | No disponible |
| Moonshot Kimi-Linear | 48B totales / 3B activos | Híbrido con atención lineal parcial | No disponible | Superado por Synapse-2-35B según el autor; sin cifras propias en la información | No disponible |
| TII Falcon-H1 | 34B | Híbrido Mamba/atención parcial | No disponible | Superado según el autor; sin cifras propias en la información | No disponible |
| RWKV-7 | No disponible | Recurrente puro O(1) | No disponible | GPQA Diamond 33,7% según la model card | No disponible |

Los datos de los modelos comparables provienen exclusivamente de las afirmaciones de la model card de Synapse-2-35B y no están verificados de forma independiente.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados por terceros (marcados como "verified: false" en el model-index).
- Discrepancia importante de runtime: el checkpoint público no incluye el router dinámico ni el runtime de atención O(1) de 26,25 MB; las herramientas estándar aplican caché KV O(T) y el beneficio de memoria constante no se materializa sin el runtime privado.
- La cuantización Q4_K_M publicada no ha sido evaluada con benchmarks; no se conoce el impacto en precisión.
- Solo se declara soporte de inglés; no hay evaluación multilingüe.
- No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO), lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a modelos de razonamiento sin verificación: los resultados elevados en matemáticas no garantizan fiabilidad factual en dominios abiertos.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B puede tener condiciones propias que conviene revisar.
- Los resultados en IFBench (29,00%) y HMMT Feb 2026 (33,33%) son notablemente bajos y sugieren debilidades en seguimiento de instrucciones complejas y matemáticas de competición de alta dificultad.
- Modelo reciente (diciembre de 2026) con 568 descargas y 0 likes, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SYEDSHAAZ/Synapse-2-35B
- GGUF Q4_K_M: https://huggingface.co/SS-Labs/Synapse-2-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
