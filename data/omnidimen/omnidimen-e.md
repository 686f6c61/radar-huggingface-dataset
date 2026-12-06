# OmniDimen/OmniDimen-e

## Resumen

OmniDimen-e es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B desarrollado por OmniDimen, especializado en reconocimiento de emociones y generación de texto emocionalmente consciente. Con 27.356 millones de parámetros (27,3B) y pesos en formato safetensors BF16, se posiciona como una variante de la familia Qwen3.8 orientada a tareas donde la detección del tono afectivo y la producción de respuestas empáticas son el eje central, en lugar del razonamiento genérico.

El modelo hereda la arquitectura, el tokenizador y el comportamiento base de Qwen3.8-27B, e incorpora una ventana de contexto por defecto de 262.144 tokens, extensible hasta 1.000.000 mediante escalado RoPE con YaRN. Está publicado con licencia MIT, lo que permite uso comercial sin restricciones adicionales, y soporta únicamente los idiomas chino (zh) e inglés (en) según la model card.

Es relevante ahora porque cubre un nicho poco atendido en modelos abiertos de gran tamaño: la generación afectivamente condicionada con contexto largo. Además, la disponibilidad de pesos en GGUF (F16, Q8_0, Q6_K, Q4_K_M) y el soporte de motores de servicio como vLLM, SGLang y KTransformers lo hacen desplegable tanto en entornos de producción como en hardware de consumo, siempre que se acepten los requisitos de memoria de un modelo de 27B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; detalles de capas y atención no disponibles) |
| Parametros totales | 27.356.728.560 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por defecto; hasta 1.000.000 con escalado RoPE (YaRN) |
| Tipos de cuantizacion | BF16 (safetensors); GGUF F16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

OmniDimen-e es un fine-tune del modelo base Qwen/Qwen3.8-27B, por lo que comparte su arquitectura transformer (no se especifican en la información disponible el número de capas, la configuración de atención ni si emplea componentes híbridos). El modelo base pertenece a la familia Qwen3.8, que según la model card incorpora capacidades de razonamiento extendido y un modo de pensamiento (etiquetas think) que se activa mediante parsers específicos en los motores de inferencia (`--reasoning-parser qwen3`).

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO. La model card indica únicamente la especialización en reconocimiento de emociones y generación emocionalmente consciente. Sí se documenta el soporte de Multi-Token Prediction (MTP) mediante decodificación especulativa (algoritmo NEXTN en SGLang y `qwen3_next_mtp` en vLLM), lo que sugiere que el modelo base incorpora cabezas de predicción especulativa reutilizables en el fine-tune.

## Capacidades

- Generación de texto conversacional con condicionamiento emocional: el modelo está especializado en reconocer y reflejar el tono afectivo del input.
- Reconocimiento de emociones en texto (clasificación implícita del estado afectivo del interlocutor).
- Razonamiento extendido mediante modo de pensamiento (etiquetas think), activable con los parsers `qwen3` en vLLM y SGLang.
- Soporte de tool calling / function calling, con parser dedicado `qwen3_coder` en ambos motores.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Procesamiento de contexto largo: hasta 262K tokens nativos y 1M con YaRN, útil para conversaciones o documentos extensos.
- Multilingüismo limitado a chino e inglés.
- Decodificación especulativa (MTP) para acelerar la inferencia en producción.
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible (aunque la referencia a `--language-model-only` en vLLM sugiere que el modelo base podría incluir un codificador visual; no confirmado para este fine-tune).

## Casos de uso

- Atención al cliente con sensibilidad emocional: el modelo puede detectar frustración o satisfacción en los mensajes del usuario y adaptar el tono de la respuesta, aprovechando la ventana de 262K tokens para mantener el hilo de conversaciones multi-turno largas.
- Moderación de comunidades y análisis de sentimiento a gran escala: clasificación del tono afectivo en foros o reseñas en chino e inglés, con contexto suficiente para analizar hilos completos sin truncamiento.
- Asistentes de salud mental de bajo riesgo (triaje y derivación): generación de respuestas empáticas y detección de señales emocionales para escalar a un profesional humano, con la advertencia de que no sustituye a un especialista.
- Generación de contenido editorial con tono controlado: redacción de textos publicitarios, comunicados o narrativa donde se especifica la emoción objetivo (alegría, urgencia, calidez) como condición del prompt.
- Investigación en NLP afectivo: fine-tune de referencia para experimentos de reconocimiento de emociones y generación condicionada, con licencia MIT que facilita la reproducibilidad y la comparación.
- Sistemas de agentes conversacionales con tool calling: integración en pipelines donde el agente debe consultar APIs (CRM, ticketing) y responder con un tono adecuado al estado emocional del cliente, usando el parser `qwen3_coder`.
- Análisis de transcripciones de soporte o entrevistas: procesamiento de documentos largos (hasta 1M tokens con YaRN) para extraer patrones emocionales y resumir la evolución afectiva de una conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, más KV cache; se recomienda un mínimo de 80 GB (A100 80GB, H100 80GB) para contexto moderado.
- En GGUF Q8_0: aproximadamente 29 GB de pesos; cabe en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas o con offloading parcial.
- En GGUF Q4_K_M: aproximadamente 16-17 GB de pesos; viable en una RTX 4090 (24 GB) o RTX 3090 con contexto reducido.
- Contexto largo: la KV cache para 262K tokens es muy exigente; para mantener 128K tokens se recomienda hardware con 80 GB o más, o bien tensor parallelism multi-GPU.
- Motores de despliegue recomendados: vLLM (rama main), SGLang (rama main) y KTransformers para computación heterogénea CPU-GPU. También es compatible con LM Studio, Ollama y PocketPal mediante los GGUF.
- Aceleración: decodificación especulativa MTP disponible en vLLM (`qwen3_next_mtp`) y SGLang (`NEXTN`), que reduce la latencia en generación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| OmniDimen-e | 27,3B | 262K (1M con YaRN) | MIT | zh, en | safetensors + GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3B | 262K (1M con YaRN) | no disponible en la información | zh, en (heredado) | safetensors |
| Alternativas de 27B especializadas en emoción | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros fine-tunes de emoción de tamaño similar no está disponible en la información proporcionada. Frente a su modelo base, OmniDimen-e añade la especialización afectiva manteniendo arquitectura, contexto y licencia permisiva (MIT), lo que lo diferencia en el eje de la tarea más que en el de las capacidades generales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, es probable que arrastre sesgos de sus datos de preentrenamiento, pero no se confirma.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; la especialización en emoción no elimina el riesgo en tareas factuales.
- Cobertura idiomática limitada a chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- La ventana de 1M tokens requiere escalado YaRN y no está activa por defecto; además, la model card advierte de que reducir el contexto por debajo de 128K puede degradar las capacidades de razonamiento.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar las obligaciones heredadas del modelo base Qwen3.8-27B, cuya licencia no se detalla en la información disponible.
- No se documentan evaluaciones de seguridad, filtros de contenido ni mitigaciones para aplicaciones sensibles (salud mental, moderación), por lo que su uso en estos dominios requiere salvaguardas externas.
- El modelo está pensado para reconocimiento y generación emocional; no debe asumirse un rendimiento equivalente al del base en tareas de código o matemáticas sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniDimen/OmniDimen-e
- Pesos GGUF: https://huggingface.co/OmniDimen/OmniDimen-e-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- SGLang: https://github.com/sgl-project/sglang
- Documentación de SGLang: https://docs.sglang.ai/get_started/install.html
- vLLM: https://github.com/vllm-project/vllm
- Documentación de vLLM: https://docs.vllm.ai/en/stable/
- KTransformers: https://github.com/kvcache-ai/ktransformers
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
