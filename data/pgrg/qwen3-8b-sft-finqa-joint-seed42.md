# PGRG/Qwen3-8B-SFT-FinQA-Joint-seed42

## Resumen

Qwen3-8B-SFT-FinQA-Joint-seed42 es un ajuste fino por supervisión (SFT) del modelo Qwen/Qwen3-8B, publicado por el usuario PGRG en Hugging Face. Se trata de un experimento de investigación en el que se parte de las 8.190.735.360 parámetros del Qwen3-8B base y se aplica una única época de entrenamiento sobre 1.371 demostraciones fijas de respuesta.

Las demostraciones provienen de la tarea final de una trayectoria Joint GRPO que recorre las tareas DeepMath, Knights and Knaves y MMOPD Finance. Conviene subrayar que FinQA aparece en el nombre del modelo como conjunto de evaluación, no como corpus de entrenamiento. El objetivo declarado es explorar si el ajuste sobre respuestas seleccionadas de una trayectoria de razonamiento transferida mejora el comportamiento en razonamiento matemático y financiero.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con text-generation-inference y endpoints de Hugging Face. Con 0 descargas y 0 likes, se trata de un artefacto experimental de publicación muy reciente (2027-01-01), sin validación comunitaria ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B; detalles de atención y capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en fp/bf16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B en el commit `b968826d9c46dd6066d109eabc6255188de91218`, con 8.190.735.360 parámetros. No se documentan en la model card cambios estructurales sobre el modelo base; el ajuste es únicamente de pesos mediante SFT.

El entrenamiento consistió en una época de SFT sobre tokens de respuesta, con 43 pasos de AdamW a una tasa de aprendizaje de 1e-6, tamaño de lote 32 (incluyendo una posible cola más corta) y semilla 42. El corpus son 1.371 demostraciones fijas extraídas de la tarea final de una trayectoria Joint GRPO (DeepMath, Knights and Knaves y MMOPD Finance); FinQA se usa como evaluación, no como entrenamiento. Cada respuesta seleccionada terminó de forma natural dentro del presupuesto y superó comprobaciones estrictas de formato y respuesta final. Se eligió una respuesta elegible por pregunta mediante hash con semilla. Las posiciones de gradiente de parámetros usan el modo Joint (alpha joint) y se preservan los gradientes completos de entrada. La calidad del razonamiento de las respuestas no se verificó de forma independiente, según indica la propia model card.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas heredados del Qwen3-8B base (idiomas exactos no documentados).
- Razonamiento matemático de varios pasos, reforzado mediante demostraciones de DeepMath y Knights and Knaves.
- Razonamiento financiero y de preguntas numéricas sobre tablas y documentos financieros (orientado a evaluación tipo FinQA, aunque sin resultados publicados).
- Modo de razonamiento con etiquetas think heredado del Qwen3 base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el ajuste).
- Capacidad de conversación multi-turno heredada de la arquitectura Qwen3-8B.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Evaluación de investigación en razonamiento financiero: reproducir experimentos sobre FinQA y comparar las respuestas del modelo ajustado frente al Qwen3-8B base, aprovechando que el corpus de entrenamiento evita la contaminación con FinQA.
- Análisis de estados financieros y preguntas numéricas: el modelo está orientado a responder preguntas cuantitativas sobre informes, aunque requiere validación humana por la ausencia de benchmarks.
- Generación de razonamiento paso a paso en problemas matemáticos: usar el modo think heredado para tareas de aritmética y lógica similares a DeepMath y Knights and Knaves.
- Estudio de técnicas de transferencia de razonamiento: comparar cómo el SFT sobre respuestas de una trayectoria GRPO con selección por hash afecta al desempeño respecto al modelo base.
- Pipelines de generación de texto con endpoints de Hugging Face: el tag `endpoints_compatible` permite desplegarlo directamente como servicio de generación.
- Experimentos de ablación sobre hiperparámetros de SFT: con 43 pasos y lr 1e-6, sirve como punto de referencia reproducible (semilla 42) para comparar variantes del procedimiento Joint.
- Base para дальнейшие ajustes (RLHF, DPO): al estar bajo Apache 2.0 y en safetensors, puede cargarse con transformers para continuar el postentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16 GB de pesos más memoria para el KV cache (depende de la longitud de contexto, no documentada).
- Cuantización a 8 bits: alrededor de 8-9 GB; a 4 bits (GGUF Q4_K_M o AWQ/GPTQ): aproximadamente 5-6 GB.
- GPU recomendadas: NVIDIA A100 40GB, H100 80GB o L40S 48GB para bf16 sin restricciones de contexto; GPU de 24 GB (RTX 4090, RTX 3090) adecuadas en bf16 con contexto moderado o en cuantización de 8 bits.
- Cabida en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización de 8 o 4 bits; en GPUs de 16 GB (RTX 4060 Ti/4080) solo con cuantización de 4 bits y contextos reducidos.
- Opciones de despliegue: vLLM, TGI (text-generation-inference, etiqueta presente), llama.cpp/Ollama tras conversión a GGUF, y endpoints de Hugging Face por ser `endpoints_compatible`.
- Latencia y throughput: no disponibles, ya que no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B (base) | 8.190.735.360 | No disponible en esta ficha | Documentado por el autor original | Apache 2.0 | Hugging Face |
| PGRG/Qwen3-8B-SFT-FinQA-Joint-seed42 | 8.190.735.360 | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Otros ajustes SFT de Qwen3-8B para FinQA | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base Qwen/Qwen3-8B es el comparador natural, al compartir arquitectura, tamaño y licencia; sus resultados de benchmarks están publicados por Qwen pero no se reproducen aquí. No se dispone de datos de otros ajustes comparables publicados en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente que la calidad del razonamiento de las respuestas de entrenamiento no se verificó de forma independiente.
- El entrenamiento usa solo 1.371 demostraciones y 43 pasos, lo que implica un ajuste muy ligero; el impacto sobre el rendimiento general es desconocido.
- No hay benchmarks publicados; no se puede afirmar que el ajuste supere al modelo base en ninguna tarea.
- Riesgo de alucinación en cifras y respuestas numéricas, inherente a modelos de 8B sin validación específica.
- Los idiomas soportados no están documentados; se asume la cobertura del Qwen3-8B base.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-8B debe cumplirse también la licencia del modelo base (Apache 2.0).
- El modelo tiene 0 descargas y 0 likes y fue publicado el 2027-01-01, por lo que no existe evidencia de uso en producción ni validación comunitaria.
- Al usarse FinQA como evaluación no entrenada, comparaciones directas con modelos ajustados sobre FinQA no son homogéneas.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-SFT-FinQA-Joint-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
