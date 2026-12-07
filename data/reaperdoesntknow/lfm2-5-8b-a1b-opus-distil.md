# reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil

## Resumen

LFM2.5-8B-A1B-Opus-Distil es un checkpoint experimental de ajuste fino supervisado (SFT) sobre el modelo base LiquidAI/LFM2.5-8B-A1B, un modelo de lenguaje causal de la familia Liquid Foundation Model con arquitectura híbrida y mezcla de expertos (MoE). Lo publica el usuario independiente reaperdoesntknow y está entrenado sobre el dataset `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k`, orientado a generar respuestas con estilo de razonamiento. El objetivo declarado es estudiar la adaptación eficiente de un backbone LFM mediante participación dispersa de parámetros, no reentrenar el modelo completo.

El checkpoint emplea una pila de optimización propia denominada CIxOpt (Convergent Intelligence optimizer), que enruta de forma heterogénea distintos tipos de parámetros hacia variantes tipo Lion, AdamW o Adamax, y congela la mayor parte del backbone preentrenado para adaptar solo superficies concretas, especialmente proyecciones y normalizaciones de las capas superiores. Se trata, por tanto, de un artefacto de investigación sobre optimizadores y ajuste selectivo, más que de un modelo listo para producción.

El modelo tiene 8.467.856.832 parámetros totales (aproximadamente 8,47 mil millones) y un tamaño de repositorio de 33,9 GB en safetensors. La licencia es Apache 2.0, heredada del modelo base, y el único idioma declarado es el inglés. Su relevancia actual es acotada: sirve como banco de pruebas para quienes investigan adaptación eficiente de modelos MoE híbridos y comportamiento de optimizadores personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model / modelo causal híbrido con mezcla de expertos (lfm2_moe) |
| Parametros totales | 8.467.856.832 (aprox. 8,47 mil millones) |
| Parametros activos | no disponible (el nombre A1B sugiere ~1B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se documenta uso en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-8B-A1B, descrito en la model card como un Liquid Foundation Model de tipo causal híbrido, con tag de arquitectura `lfm2_moe`, lo que indica mezcla de expertos. El ajuste fino se realizó sobre el dataset `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k`, procesado en formato de chat compatible con el tokenizador y filtrado de ejemplos vacíos o malformados antes de la tokenización. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal es el uso de CIxOpt, un stack de optimización que aplica enrutamiento heterogéneo según el tipo de parámetro: momentum de signo estilo Lion para matrices de proyección grandes, actualizaciones estilo AdamW para superficies de normalización sensibles, manejo estilo Adamax para embeddings o cabezas de lenguaje, estado del optimizador en fp32 para seguridad con bf16/fp16, centralización de gradientes, filtrado de cautela ante discrepancias en actualizaciones de signo, weight decay desacoplado y clipping de gradientes. La estrategia de entrenamiento congela la mayor parte de la estructura preentrenada y adapta solo superficies seleccionadas (proyecciones y normalizaciones de capas superiores), preservando el sustrato representacional inferior. No se documentan técnicas como decodificación especulativa o atención lineal específicas de este checkpoint.

## Capacidades

- Generación de texto causal en inglés con estilo de razonamiento explícito.
- Generación de trazas de razonamiento y compresión de las mismas.
- Explicaciones técnicas y respuestas analíticas.
- Seguimiento de instrucciones en formato conversacional (chat).
- Base experimental para agentes a pequeña escala.
- Capacidad de ajuste fino posterior o adaptación de dominio.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Capacidades multilingües: limitadas al inglés declarado.
- Modo thinking explícito: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre optimizadores: sirve para reproducir y evaluar el comportamiento de CIxOpt frente a AdamW o Lion estándar en un backbone LFM, comparando curvas de pérdida y estabilidad.
- Estudio de adaptación dispersa: permite analizar cómo afecta congelar el sustrato inferior y adaptar solo capas superiores al rendimiento en tareas de razonamiento.
- Generación de explicaciones técnicas: útil para producir respuestas analíticas en inglés sobre temas de ingeniería o ciencia, siempre con verificación humana.
- Compresión de trazas de razonamiento: el modelo puede resumir cadenas de razonamiento largas en explicaciones más breves, aprovechando el ajuste sobre datos de razonamiento.
- Banco de pruebas para agentes experimentales: puede integrarse como backbone en prototipos de agentes de un solo paso para estudiar formatos de prompt y estabilidad.
- Adaptación de dominio posterior: al ser un checkpoint SFT con licencia Apache 2.0, sirve como punto de partida para ajustes adicionales en dominios concretos.
- Evaluación comparativa de modelos pequeños: útil para contrastar con otros modelos de ~8B en pruebas internas de seguimiento de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no ha sido evaluado de forma completa en suites de seguridad, factualidad, código, matemáticas o seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 17 GB solo para pesos (8,47 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB para pesos; en 4 bits, aproximadamente 5-6 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con margen; GPUs de 16 GB solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 ajustado o cuantización; en GPUs de 16 GB requiere cuantización.
- Opciones de despliegue: transformers (soporte nativo documentado, con `trust_remote_code=True`); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM2.5-8B-A1B-Opus-Distil | 8,47 mil millones | no disponible | Apache 2.0 | Checkpoint SFT experimental, solo inglés |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47 mil millones | no disponible | Apache 2.0 | Modelo base sin ajuste de razonamiento |
| Modelos densos de ~8B (p. ej. Llama 3.1 8B) | ~8 mil millones | 128K (referencia) | licencia propia | Comparación orientativa; no verificado para este checkpoint |

La comparación con alternativas queda limitada porque no se han publicado métricas de rendimiento para este checkpoint ni se detallan las del modelo base en la información disponible.

## Limitaciones y advertencias

- Puede alucinar hechos, citas, fechas y atribuciones de fuentes.
- Puede heredar sesgos y artefactos del modelo base y del dataset de ajuste.
- Tiende a producir explicaciones de estilo razonamiento incluso cuando se prefieren respuestas breves.
- Es sensible al formato del prompt.
- No ha sido evaluado en suites de seguridad, factualidad, código, matemáticas ni seguimiento de instrucciones.
- El ajuste sobre datos de razonamiento no garantiza razonamiento correcto.
- La adaptación dispersa puede dejar capacidades desiguales respecto al modelo base.
- Solo soporta inglés declarado.
- No apto como único decisor en contextos de alto riesgo (médico, legal, financiero, emergencias, ciberseguridad ofensiva, selección de personal, vigilancia).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Dataset de ajuste: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
