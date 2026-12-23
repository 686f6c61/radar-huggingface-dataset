# yadavkapil7155/Olmo-3-7B-Instruct-heretic

## Resumen

Olmo-3-7B-Instruct-heretic es una variante "abliterated" (sin censura, también etiquetada como uncensored, decensored y abliterated) del modelo allenai/Olmo-3-7B-Instruct-DPO, publicada por el usuario yadavkapil7155 en Hugging Face. El modelo base pertenece a la familia Olmo 3 de Allen Institute for AI (Ai2), una serie de modelos de lenguaje abiertos de 7B y 32B parámetros en variantes Instruct y Think, entrenados sobre los datasets Dolma 3 (preentrenamiento) y Dolci (postentrenamiento), con código, checkpoints y detalles de entrenamiento liberados.

La modificación heretic aplica una técnica de abliteration que elimina direcciones de activación asociadas al rechazo, reduciendo las negativas del modelo original de 98/100 a 39/100 según la propia model card, con una divergencia KL de 0,1749 respecto al modelo original. El resultado es un modelo de 7.298.011.136 parámetros, de tipo transformer autorregresivo, orientado a generación de texto conversacional en inglés.

Es relevante para desarrolladores e investigadores que necesitan un modelo abierto de 7B con licencia Apache 2.0 y comportamiento menos restrictivo para experimentación, evaluación de sesgos o aplicaciones donde las negativas del modelo base resultan un obstáculo, siempre asumiendo las implicaciones éticas y de seguridad de un modelo sin alineamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (estilo Olmo 3) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona carga en 8 bits con bitsandbytes para el modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de 7B parámetros derivado de allenai/Olmo-3-7B-Instruct-DPO. La familia Olmo 3 de Ai2 se preentrena sobre el dataset Dolma 3 y se postentrena sobre los datasets Dolci; el pipeline de postentrenamiento incluye SFT, DPO y una etapa final de RLVR (reinforcement learning with verifiable rewards). El dataset citado en las etiquetas del modelo es allenai/Dolci-Instruct-RL-7B.

Sobre ese modelo base, el autor aplicó abliteration con dirección por capa (direction_index: per layer) y pesos específicos para las proyecciones attn.o_proj (max_weight 1.44, min_weight 1.23) y mlp.down_proj (max_weight 0.88, min_weight 0.77), con posiciones y distancias definidas en la model card. Esta intervención modifica los pesos para suprimir la dirección de rechazo, manteniendo una divergencia KL de 0,1749 frente al original. No se dispone de información sobre el número de tokens de entrenamiento ni de la composición detallada del dataset en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat estilo ChatML (`<|im_start|>` / `<|im_end|>`).
- Razonamiento y respuesta a preguntas generales, heredados del modelo Instruct base.
- Soporte de function calling / tool calling: la plantilla de chat incluye un bloque `<functions></functions>` y un mensaje de sistema orientado a asistente de function calling.
- Comportamiento menos restrictivo (abliterated): reduce las negativas del modelo original de 98/100 a 39/100.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se dispone de información sobre modo thinking, visión, audio u otras capacidades especiales en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo la abliteration afecta a las tasas de rechazo (39/100 frente a 98/100) y a la calidad de las respuestas (KL 0,1749), comparando directamente con el modelo original.
- Evaluación de sesgos y robustez: útil para probar cómo un modelo sin dirección de rechazo responde a prompts sensibles y medir la degradación de calidad en tareas estándar.
- Generación de texto creativo sin fricción: para aplicaciones de escritura donde las negativas del modelo base interrumpen el flujo, como narrativa o guiones, asumiendo la supervisión humana necesaria.
- Asistentes conversacionales experimentales: con la plantilla de chat ChatML y el soporte de function calling, puede integrarse en prototipos de asistentes con herramientas, siempre con filtros de seguridad externos.
- Fine-tuning posterior: al ser Apache 2.0 y safetensors, sirve como punto de partida para ajustes específicos en dominios donde el comportamiento del modelo base resulta demasiado restrictivo.
- Benchmarking de técnicas de abliteration: el modelo publica sus parámetros de abliteration, lo que facilita reproducir y comparar el método con otras variantes heretic.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original (allenai/Olmo-3-7B-Instruct) |
|---|---|---|
| KL divergence | 0,1749 | 0 (por definición) |
| Refusals | 39/100 | 98/100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-15 GB en FP16/BF16 (7.298 millones de parámetros); alrededor de 7-8 GB en cuantización de 8 bits; aproximadamente 4-5 GB en cuantización de 4 bits (estimaciones según el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa; RTX 4090 (24 GB) permite FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16; en GPUs de 8-12 GB sería necesario cuantizar (8 bits o 4 bits).
- Opciones de despliegue: transformers (versión 4.57.0 o superior según la model card del base), bitsandbytes para carga en 8 bits; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct-heretic (este) | 7,298B | no disponible | 39/100 | Apache 2.0 | Hugging Face |
| allenai/Olmo-3-7B-Instruct | 7B | no disponible | 98/100 | Apache 2.0 | Hugging Face |
| allenai/Olmo-3-7B-Instruct-DPO (base directo) | 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| allenai/Olmo-3-7B-Think | 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Olmo 3 porque no se dispone de datos de rendimiento de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin las salvaguardas del modelo original.
- La divergencia KL de 0,1749 indica una degradación medible respecto al modelo base; puede afectar a la calidad en tareas de razonamiento y precisión.
- Riesgo de alucinación: inherente a los modelos de 7B; no hay datos específicos de evaluación en la información disponible.
- Idiomas: solo inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base de Ai2 se rige por sus Responsible Use Guidelines; el uso comercial de una variante abliterated debe evaluarse con cautela.
- Longitud de contexto no documentada en esta ficha; conviene verificar la del modelo base antes de usarlo en producción.
- El modelo tiene 176 descargas y 0 likes en el momento de la consulta; es una publicación de terceros sin validación oficial de Ai2.
- Para producción se recomienda añadir filtros de seguridad externos y evaluar el comportamiento en los casos de uso previstos.

## Enlaces

- Hugging Face: https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Modelo base directo: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Modelo original: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Olmo-3-7B (preentrenamiento): https://huggingface.co/allenai/Olmo-3-1025-7B
- Olmo-3-7B-Think: https://huggingface.co/allenai/Olmo-3-7B-Think
- Dataset Dolci-Instruct-RL-7B: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B
- Guías de uso responsable de Ai2: https://allenai.org/responsible-use
- arXiv referenciado en las etiquetas: arxiv:2512.13961 (no verificado en la información disponible)
