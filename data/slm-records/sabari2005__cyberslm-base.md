# SLM-Records/sabari2005__cyberslm-base

## Resumen

CyberSLM-base es un modelo de lenguaje causal (decoder-only) de 33,5 millones de parámetros desarrollado por SLM-Records (autor de la model card: Sabari2005) y entrenado desde cero sobre un corpus de ciberseguridad. El modelo emplea una arquitectura transformer clásica con 12 capas, dimensión oculta de 384, atención multi-cabeza de 6 cabezas (64 dimensiones por cabeza), codificación posicional RoPE, normalización RMSNorm en pre-norm y FFN con activación SwiGLU. No es un modelo ajustado por instrucciones: es un modelo base que continúa texto, no responde preguntas.

Su relevancia radica en que ejemplifica el entrenamiento completo desde cero de un pequeño modelo de dominio específico con recursos mínimos: una sola GPU A100-40GB y 71 minutos de cómputo para procesar 786 millones de tokens (4,04 épocas sobre un corpus de 194,8 millones de tokens). Es un caso de estudio reproducible de preentrenamiento eficiente en nicho (seguridad informática) y sirve como base para escalado o ajuste fino posterior.

La ventana de contexto es de 2048 tokens y el vocabulario de 32.000 tokens está construido con SentencePiece BPE con byte-fallback. El modelo se distribuye con licencia Apache-2.0 y solo contempla el idioma inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) |
| Parámetros totales | 33.531.264 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16 en entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), safetensors (tag del Hub) |

Detalles adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Capas | 12 |
| d_model | 384 |
| Cabezas / head_dim | 6 / 64 |
| FFN (SwiGLU) | 1024 |
| Vocabulario | 32.000 (SentencePiece BPE, byte-fallback) |
| Codificación posicional | RoPE, base 10000 |
| Normalización | RMSNorm, pre-norm |
| LM head | atada a los embeddings |
| Precisión de entrenamiento | bf16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con 12 bloques, dimensión de modelo 384, atención multi-cabeza con 6 cabezas de 64 dimensiones, caché KV para decodificación O(n), embeddings compartidos con la cabeza de lenguaje y FFN con SwiGLU de dimensión 1024. La tokenización corre a cargo de un modelo SentencePiece BPE de 32.000 tokens con byte-fallback, lo que evita tokens desconocidos en entradas arbitrarias.

El preentrenamiento se realizó desde cero con 786.432.000 tokens, equivalentes a 4,04 épocas sobre un corpus de 194,8 millones de tokens compuesto aproximadamente por un 60% de ciberseguridad repartida en 16 subdominios, un 20% de inglés general y razonamiento, un 15% de programación y un 5% de fundamentos de ciencias de la computación. Se ejecutaron 6000 pasos a 131.072 tokens por paso, con optimizador AdamW, tasa de aprendizaje de 3e-4 a 3e-5, 600 pasos de warmup, decaimiento coseno y recorte de gradiente de 1,0. El entrenamiento completo consumió 71 minutos en una única A100-40GB a 184.084 tokens/segundo.

No hay innovaciones técnicas destacables más allá del diseño compacto; el hito es la reproducibilidad y el coste mínimo del entrenamiento. No se documenta RLHF, DPO ni ajuste por instrucciones en esta variante base.

## Capacidades

- Generación de texto continuando un prompt (completado de documentos técnicos y prosa de seguridad).
- Dominio específico de ciberseguridad: el modelo reproduce patrones de avisos CVE, descripciones de vulnerabilidades y lenguaje técnico de seguridad informática.
- Comprensión limitada de programación y fundamentos de ciencias de la computación (forman parte del corpus de entrenamiento).
- Inglés únicamente (no hay evidencia de capacidades multilingües).
- No soporta tool calling ni function calling documentados.
- No soporta razonamiento agente ni multi-paso más allá de la continuidad del prompt.
- No dispone de instruction tuning: no responde preguntas, continúa el texto dado, incluidas preguntas si el prompt es una pregunta.
- No presenta capacidades de visión, audio ni modo "pensamiento" (no hay etiquetas think).

## Casos de uso

- Investigación en modelos de lenguaje pequeños: reproducir o extender el entrenamiento desde cero con bajo presupuesto de cómputo para estudiar curvas de pérdida y tokenización en dominios específicos.
- Generación de datos sintéticos de seguridad: producir borradores de descripciones de vulnerabilidades o avisos CVE que luego un humano revisa. El formato de aviso es frecuente en el corpus y el modelo lo reproduce con fluidez.
- Base para ajuste fino: usarlo como checkpoint inicial para fine-tuning supervisado (SFT/LoRA) en tareas de clasificación de incidentes, etiquetado de CVE o resumen de informes de seguridad.
- Complemento de autocompletado técnico en entornos de documentación: autocompletar descripciones de vulnerabilidades o guías de configuración cuando el prompt ya aporta contexto específico.
- Experimento didáctico de entrenamiento: dado su tamaño y coste (71 minutos en A100), sirve para ilustrar el pipeline completo de tokenización, preprocesamiento y entrenamiento de un LM.
- Evaluación de herramientas de inferencia: al ser tan pequeño, permite medir rendimiento de runtimes (decodificación con caché KV a 50-70 tokens/s en CPU) y verificar corrección de implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que no reclama precisión en benchmarks porque no hay un banco de preguntas de seguridad verificado contra contaminación. La evaluación publicada se limita a métricas de siguiente token sobre 409.600 tokens held-out, comparando la ventana de contexto idéntica entre checkpoints:

| Métrica | Este modelo | Checkpoint anterior |
|---|---|---|
| Pérdida de validación | 2,3627 | 2,6255 |
| Perplejidad | 10,62 | 13,81 |
| Bits por token | 3,4086 | 3,7878 |
| Precisión top-1 | 57,21% | 54,38% |
| Precisión top-5 | 72,64% | 69,55% |
| Repetición de 8-gramas | 23,7% | 34,0% |

La pérdida de validación durante el entrenamiento en el paso 6000 fue de 2,0247, pero medida sobre un subconjunto distinto; solo las métricas de la tabla son comparables entre sí. La evaluación corresponde a una única semilla.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 0,07 GB solo para los pesos (33,5 millones de parámetros × 2 bytes ≈ 67 MB), más la caché KV de 2048 tokens (12 capas × 2 × 6 cabezas × 64 × 2048 × 2 bytes ≈ 38 MB). El modelo cabe holgadamente en cualquier GPU consumer reciente.
- GPU recomendadas: cualquiera capaz de cargar 33,5 millones de parámetros; las más indicadas para producción serían T4, L4, A10G, RTX 4090 o incluso A100/H100 solo por margen de concurrencia. No requiere GPU de gama alta.
- Cabe en GPU consumer: sí, en RTX 3060/4060, RTX 4070, RTX 4090 y en prácticamente cualquier tarjeta con al menos 2 GB de VRAM.
- Opciones de despliegue: el autor proporciona un script `infer_base.py` con PyTorch y SentencePiece y un esqueleto de carga directa (`CyberSLMConfig`, `build_model`, `torch.load`). No hay documentación de vLLM, TGI u Ollama en la información disponible; al tratarse de un checkpoint `.pt` con definición propia en el repositorio `github.com/Sabari2005/cyberslm`, sería necesario exportarlo a formatos estándar (safetensors/GGUF) para esos despliegues.
- Latencia y throughput estimados: alrededor de 50-70 tokens por segundo en CPU con decodificación por caché KV (O(n) por token). En GPU no se publican cifras de inferencia; durante entrenamiento el throughput fue de 184.084 tokens/segundo en una A100-40GB.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible. Como referencia por categoría (modelos de dominio de seguridad de tamaño pequeño), no se dispone de datos verificados de alternativas directamente comparables; las alternativas típicas de la misma escala de parámetros (modelos decoder-only de 30-50 millones de parámetros) no aparecen evaluadas frente a este. Se indica "no disponible".

## Limitaciones y advertencias

- Tamaño y presupuesto de entrenamiento mínimos (33,5 millones de parámetros, 786 millones de tokens): el modelo produce prosa fluida con sabor de dominio de seguridad, pero no es fiable factualmente.
- Deriva hacia plantillas de avisos CVE: la alta prevalencia de ese patrón en el corpus provoca que las generaciones largas acaben pareciéndose a avisos de seguridad genéricos.
- Repetición en generaciones largas: se ha medido una tasa de repetición de 8-gramas del 23,7%.
- No es un modelo instruct: no responde preguntas y continuará una pregunta en lugar de contestarla; no debe evaluarse como asistente.
- Idioma: entrenado solo en inglés; el rendimiento en castellano no está documentado y se espera degradado.
- Ventana de contexto de 2048 tokens: insuficiente para documentos largos sin estrategias de truncado o ventana deslizante.
- Riesgo de alucinación elevado: no debe usarse para asesoramiento de seguridad ni en ningún escenario donde equivocarse tenga consecuencias.
- Licencia Apache-2.0 para código y pesos, pero el corpus de entrenamiento no se publica ni se redistribuye; el autor advierte de verificar las licencias de las fuentes originales antes de usos derivados.
- Evaluación limitada a una sola semilla y sin banco de preguntas de seguridad verificado contra contaminación.
- Número de descargas y likes muy bajo (0 en ambos) y metadatos creados el 2026-12-31: no hay evidencia de uso en producción.
- La etiqueta del Hub indica `safetensors`, pero la documentación de uso carga un `.pt` (`models/base.pt`); conviene verificar el formato real de los pesos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/sabari2005__cyberslm-base
- Modelo instruct asociado: https://huggingface.co/sabari2005/cyberslm-instruct
- Repositorio de código: https://github.com/Sabari2005/cyberslm
- No se han encontrado papers, blogs, demos ni otros enlaces relevantes en la información disponible.
