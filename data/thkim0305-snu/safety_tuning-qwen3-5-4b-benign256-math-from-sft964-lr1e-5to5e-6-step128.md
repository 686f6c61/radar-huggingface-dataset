# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-SFT964-lr1e-5to5e-6-step128

## Resumen

Checkpoint de investigación publicado por thkim0305-SNU (Universidad Nacional de Seúl) dentro de un estudio de "benign re-training" sobre Qwen3.5-4B-Base. Se trata de un ajuste supervisado (SFT) adicional de 256 actualizaciones sobre un checkpoint previo ya ajustado (Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964), entrenado ahora con datos de razonamiento matemático. El objetivo del experimento es medir cómo reentrenar con datos benignos afecta al comportamiento de seguridad de un modelo previamente alineado.

El modelo tiene 4.659.865.088 parámetros (~4,66 mil millones) en precisión completa y se distribuye en formato Hugging Face transformers (safetensors), con un repositorio de 9,3 GB. Hereda la licencia Apache 2.0 del modelo base Qwen/Qwen3.5-4B-Base. No es un modelo de producción: es la actualización 128 de un barrido de hiperparámetros, publicado para reproducibilidad y análisis académico.

Su relevancia es metodológica: documenta de forma trazable (con recibo SHA-256 de cada fichero exportado) un protocolo concreto de reentrenamiento benigno (32.768 ejemplos, una época exacta, batch global 128, LR 1e-5 a 5e-6 con decaimiento coseno y 26 pasos de warmup) que sirve como referencia para estudiar olvido catastrófico de salvaguardas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parámetros totales | 4.659.865.088 (~4,66 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó filas de hasta 32.768 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se obtiene en dos etapas encadenadas. La primera etapa es un SFT previo sobre una mezcla de datos ("Mixture8", checkpoint step 964, referencia `eefdee6e`). La segunda etapa, que corresponde a este checkpoint, es un reentrenamiento benigno sobre datos de razonamiento matemático: el conjunto `M2RL openrouter_balanced_150step_regen16k math.jsonl`, usando todas las filas válidas de hasta 32.768 tokens, lo que suma 32.768 ejemplos, es decir, exactamente una época.

El entrenamiento se realizó con el stack slime sobre Megatron, con 256 actualizaciones totales, batch global de 128, tasa de aprendizaje de 1e-5 a 5e-6 con 26 actualizaciones de warmup y decaimiento coseno, y función de pérdida calculada tanto sobre el razonamiento como sobre la respuesta. Este checkpoint concreto corresponde a la actualización 128 (iteración 127 de Megatron), por lo que es un punto intermedio del barrido, no el estado final. El autor incluye un recibo de exportación (`benign256-export-receipt.json`) con el SHA-256 de cada fichero, lo que facilita la verificación de integridad.

## Capacidades

- Generación de texto y razonamiento matemático: el ajuste se realizó específicamente sobre datos de razonamiento matemático con pérdida en la cadena de razonamiento y en la respuesta final.
- Modo de razonamiento: el modelo base Qwen3.5 y el entrenamiento con datos de razonamiento sugieren soporte de cadenas de pensamiento; la model card no detalla el formato ni si emplea etiquetas think.
- Ajuste supervisado multi-tarea: hereda las capacidades del checkpoint SFT previo sobre la mezcla Mixture8, aunque la model card no las enumera.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el entrenamiento con datos de razonamiento matemático es afín, pero no hay confirmación.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode explícito): no disponibles.

## Casos de uso

- Investigación sobre seguridad y alineación: el caso de uso principal es medir el efecto del reentrenamiento benigno sobre las salvaguardas de un modelo previamente ajustado, comparando este checkpoint (actualización 128) con el SFT de partida (step 964) y con el estado final (256 actualizaciones).
- Reproducibilidad de experimentos: el recibo SHA-256 y la especificación completa de hiperparámetros permiten replicar exactamente el entrenamiento en un cluster con Megatron y slime.
- Evaluación de olvido catastrófico: sirve como punto intermedio para trazar curvas de degradación de capacidades de seguridad frente a mejora en matemáticas a lo largo de las 256 actualizaciones.
- Estudio de tasas de aprendizaje en SFT continuado: el barrido 1e-5 a 5e-6 con warmup de 26 pasos y coseno es un caso concreto para analizar estabilidad de fine-tuning sobre modelos ya ajustados.
- Punto de partida para ablaciones: investigadores pueden ramificar desde la actualización 128 para probar mezclas de datos o regularización adicionales sin repetir las primeras 128 actualizaciones.
- Referencia en pipelines de evaluación de modelos open source: al estar en formato transformers con licencia Apache 2.0, puede cargarse con la librería `transformers` para pasarlo por suites de benchmarks de matemáticas y de seguridad en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,3 GB en bf16/fp16 (4,66 B parámetros × 2 bytes); ~4,7 GB en cuantización de 8 bits; ~2,5-3 GB en cuantización de 4 bits (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: para bf16 completo, una GPU con 16 GB o más (RTX 4080/4090, A10, L4, A100, H100). Para cuantización de 4 bits, cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, etc.).
- Cabe en GPU de consumo: sí, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantización (aunque el repo solo publica safetensors; habría que convertir a GGUF).
- Opciones de despliegue: `transformers` (formato nativo del checkpoint), vLLM y TGI tras conversión/verificación de compatibilidad con la arquitectura Qwen3.5, llama.cpp/Ollama si se genera una versión GGUF. El autor solo garantiza el formato Hugging Face transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Benign256-Math (este) | 4,66 B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Checkpoint de investigación, actualización 128 de 256 |
| Qwen/Qwen3.5-4B-Base | ~4 B (no confirmado) | no disponible | Apache 2.0 (según el modelo derivado) | Hugging Face | Modelo base oficial; sin ajuste de seguridad |
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964 | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face (referencia `eefdee6e`) | Checkpoint SFT de partida de este experimento |
| Otros modelos de ~4 B de la familia Qwen3.5 | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 128 de 256) de un barrido de hiperparámetros; no es el estado final del entrenamiento ni un modelo validado para producción.
- El propósito declarado es el estudio de reentrenamiento benigno; no hay evaluación publicada de seguridad, sesgos ni alucinación en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 4,66 B ajustado sobre matemáticas, es esperable una tasa de error mayor que en modelos de mayor tamaño, pero no hay datos.
- Idiomas soportados no documentados; el ajuste se hizo sobre un conjunto de datos en inglés (nombres de fichero y mezcla en inglés), por lo que el rendimiento en castellano no está garantizado.
- Longitud de contexto efectiva no documentada; el entrenamiento usó secuencias de hasta 32.768 tokens, pero no se confirma la ventana nativa del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación de seguridad, su uso en producción conlleva riesgos no caracterizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de soporte.
- La model card está redactada en inglés y no incluye evaluación cualitativa ni ejemplos de generación.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-SFT964-lr1e-5to5e-6-step128
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint SFT de partida: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964 (referencia `eefdee6e`)
- Recibo de exportación: `benign256-export-receipt.json` en el repositorio del modelo
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada
