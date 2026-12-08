# open-athena/MarinSkyRL-Open-MOPD-SmolLM3-3B-step-32

## Resumen

MarinSkyRL-Open-MOPD-SmolLM3-3B-step-32 es un checkpoint intermedio de un estudiante de destilación on-policy, derivado del modelo SmolLM3-3B. Lo publica la organización open-athena, que lo entrena con su propio framework MarinSkyRL a partir del checkpoint SFT multidominio de los autores de Open-MOPD (BytedTsinghua-SIA). El modelo resuelve el problema de transferir capacidades de profesores de refuerzo especializados (matemáticas, código y seguimiento de instrucciones) a un modelo pequeño de 3B parámetros, mediante destilación on-policy con rutado por dominio.

Se trata de un export íntegro y sin cuantizar de un checkpoint FSDP2 de entrenamiento (`global_step_32`), distribuido en seis ficheros safetensors con 3.337.766.912 parámetros y 6,7 GB de repositorio. Es relevante ahora porque documenta de forma reproducible una etapa temprana del pipeline Open-MOPD con trazas de entrenamiento y evaluación retenidas, aunque no debe confundirse con el modelo final de los autores (step-200). Su licencia Apache 2.0 y su compatibilidad con `transformers` lo hacen directamente utilizable en experimentos de destilación y en evaluación de modelos pequeños con razonamiento.

La model card es explícita: se trata de un checkpoint temprano, evaluado de forma independiente en tres benchmarks (AIME 2024, AIME 2025 e IFEval), con resultados que no pretenden ser comparables a los del paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de SmolLM3-3B); detalles internos de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 3.337.766.912 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se publican pesos cuantizados; el export es sin cuantizar (safetensors). Cuantizaciones posteriores (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros), más `config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo parte de `BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT`, un checkpoint SFT multidominio sobre SmolLM3-3B, y se entrena con el framework MarinSkyRL (commit `12e6da9e`) durante 32 pasos de optimizador. El objetivo es una destilación on-policy: las respuestas del estudiante se puntúan con profesores de RL de matemáticas, código y seguimiento de instrucciones, enrutados por dominio, y se optimizan con un surrogate de política recortado que utiliza los 16 token IDs con mayor probabilidad seleccionados por el estudiante (top-16). El checkpoint exportado corresponde a un estado FSDP2 duradero; el entrenamiento alcanzó el paso 34 antes de detenerse.

La model card proporciona hashes de integridad: SHA-256 de `model.safetensors` (`bb7326640142069bc2e1fba5f54f15e0cccb1ff861f34f318b372eaab7abaf4b`) y del estado original del entrenador (`a3f50a849ed43f06deef731bc676a1bf8d31fcf5d34ed2f63c8b6aa1c985da34`). Se conservan trazas de entrenamiento y evaluación inline en el dataset `open-athena/marinskyrl-open-mopd-native-traces`, que incluyen respuestas del estudiante y metadatos de rutado de profesor, pero no los arrays históricos de puntuación por token. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento matemático, evaluado en AIME 2024 y AIME 2025 con protocolo mean@64.
- Seguimiento de instrucciones, evaluado con IFEval (mean@1).
- Capacidad de código: los profesores de RL incluyen un dominio de código y la model card menciona generación en LiveCodeBench v5/v6, aunque sin puntuaciones comparables al paper.
- Destilación multi-profesor por dominio: el modelo ha sido entrenado para responder a rutas de profesor diferenciadas (matemáticas, código, instrucciones).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el entrenamiento se orienta a razonamiento matemático y de código.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Evaluación de destilación on-policy: usar este checkpoint como referencia intermedia para medir la curva de aprendizaje entre el SFT de partida y el modelo final step-200, comparando las métricas de AIME e IFEval en cada etapa.
- Reproducción de experimentos de destilación: el repositorio incluye trazas y el artefacto `open-mopd-repro/open-mopd-reproduce.md` con la secuencia exacta de lanzamiento, lo que permite replicar el entrenamiento con MarinSkyRL en un entorno controlado.
- Razonamiento matemático en producción de bajo coste: con 3,3B parámetros, el modelo puede desplegarse en una GPU consumer para resolver problemas de competición con muestreo múltiple (mean@64), adecuado para sistemas de verificación de respuestas matemáticas.
- Generación y revisión de código asistida: al haber sido entrenado con un profesor de código, puede integrarse en pipelines de revisión automática o generación de parches, siempre con validación posterior mediante tests.
- Seguimiento de instrucciones en asistentes conversacionales: su puntuación IFEval del 74,49% permite usarlo en tareas de formato estructurado y respuestas guiadas donde el coste por token es crítico.
- Investigación sobre rutado de profesores: el modelo permite estudiar cómo el rutado por dominio afecta al comportamiento final, comparando respuestas ante prompts de matemáticas, código e instrucciones.
- Base para fine-tuning específico de dominio: al ser un checkpoint intermedio con licencia Apache 2.0, sirve como punto de partida para ajustes posteriores en dominios concretos sin partir de un modelo base genérico.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Correctas / salidas | Precisión |
|---|---|---:|---:|
| AIME 2024 | mean@64 | 423 / 1.920 | 22,03% |
| AIME 2025 | mean@64 | 448 / 1.920 | 23,33% |
| IFEval | mean@1 | 403 / 541 | 74,49% |

Estos son tres de los seis benchmarks objetivo publicados. LiveCodeBench v5/v6 e IFBench se generaron, pero la model card no reclama puntuaciones comparables al paper. No se han publicado resultados de benchmarks adicionales en la información disponible. La model card advierte que una respuesta greedy única no es comparable al protocolo mean@64.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones a partir del número de parámetros; no se publican pesos cuantizados oficiales).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluación a gran escala con mean@64; RTX 4090, RTX 3090 y RTX 4080 para inferencia en fp16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained` es la vía documentada; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, aunque al ser un transformer estándar en safetensors deberían ser compatibles tras conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| MarinSkyRL-Open-MOPD-SmolLM3-3B-step-32 | 3,34B | No disponible | Apache 2.0 | Hugging Face (open-athena) | Checkpoint intermedio, evaluación independiente en 3 benchmarks |
| Open-MOPD-SmolLM3-3B-Final (BytedTsinghua-SIA) | 3B (aproximado) | No disponible | No disponible en la información | Hugging Face | Modelo final step-200 de los autores; referencia directa del pipeline |
| Open-MOPD-SmolLM3-3B-MixSFT (BytedTsinghua-SIA) | 3B (aproximado) | No disponible | No disponible en la información | Hugging Face | Checkpoint SFT de partida, sin destilación on-policy |
| SmolLM3-3B (modelo base de la familia) | 3B (aproximado) | No disponible | No disponible en la información | Hugging Face | Modelo base original sobre el que se construye toda la cadena |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada, salvo las métricas del step-32 recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Es un checkpoint temprano (paso 32 de 200), no el modelo final; su rendimiento es inferior al del step-200 de los autores y no debe presentarse como resultado del paper.
- Las puntuaciones de AIME dependen del protocolo mean@64 con 64 muestras por pregunta; una inferencia greedy no es comparable.
- Riesgo de alucinación inherente a modelos de 3B entrenados con destilación; se recomienda verificación externa en matemáticas y código.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe homogéneo.
- Longitud de contexto no disponible; conviene validar empíricamente el límite antes de usarlo en producción con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero la model card exige cumplir la legislación aplicable y no ofrece garantías.
- El entrenamiento se detuvo en el paso 34 por decisión del propietario de la campaña; no hay garantía de que la curva de entrenamiento esté estabilizada.
- No se publican pesos cuantizados oficiales; cualquier cuantización posterior es responsabilidad del usuario y puede degradar las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/MarinSkyRL-Open-MOPD-SmolLM3-3B-step-32
- Modelo base SFT: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT
- Modelo final de los autores (step-200): https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-Final
- Dataset de trazas de entrenamiento y evaluación: https://huggingface.co/datasets/open-athena/marinskyrl-open-mopd-native-traces
- Dataset Open-MOPD-Data: https://huggingface.co/datasets/BytedTsinghua-SIA/Open-MOPD-Data
- Paper Open-MOPD (arXiv 2608.19098): https://arxiv.org/abs/2608.19098
- Repositorio MarinSkyRL (commit 12e6da9e): https://github.com/marin-community/MarinSkyRL/tree/12e6da9eacddf02d844b7f9e90ba5370ff45761b
