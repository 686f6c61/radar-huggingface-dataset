# sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1

## Resumen

`dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario `sanggusti` sobre una base Qwen de la familia 3.5, según indica el propio identificador del repositorio y el tag de arquitectura `qwen3_5_text`. El modelo tiene 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones) según los pesos en safetensors, y se distribuye en formato transformers con pesos safetensors, con un tamaño de repositorio de 3,9 GB.

El entrenamiento se ha realizado con la librería TRL aplicando KTO (Kahneman-Tversky Optimization), una técnica de alineación por preferencias que, a diferencia de DPO, no requiere pares de respuestas emparejadas sino únicamente etiquetas binarias de deseabilidad. El nombre del checkpoint sugiere que el conjunto de datos de desarrollo empleado está relacionado con GSM8K (problemas matemáticos de primaria) y que se trata de una ejecución de preferencias (`pref`, `r1`) sobre una variante de 2B parámetros.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de alineación con KTO sobre un modelo pequeño de razonamiento matemático, útil para quienes investigan técnicas de preferencias con presupuestos de cómputo reducidos. La model card está generada automáticamente y no aporta información sustantiva sobre datos, hiperparámetros ni evaluación, por lo que muchos campos de esta ficha quedan marcados como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3_5_text`), familia Qwen 3.5 |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5, según el tag `qwen3_5_text` que figura en los metadatos del repositorio. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni sobre el mecanismo de atención (si emplea atención lineal, híbrida o estándar). Tampoco se documenta la longitud de contexto nativa del modelo base.

El entrenamiento se realizó con TRL aplicando KTO, una variante de optimización por preferencias que modela la utilidad según la teoría de Kahneman-Tversky y que solo necesita etiquetas binarias (buena/mala) por respuesta, sin emparejamiento explícito. El identificador sugiere una ejecución sobre datos derivados de GSM8K con una variante de preferencias (`pref`) y una iteración o semilla (`r1`). No se especifican el número de tokens de entrenamiento, la composición del dataset, hiperparámetros (learning rate, batch size, épocas) ni si hubo etapas previas de SFT. La model card no aporta ningún detalle técnico adicional.

## Capacidades

- Generación de texto conversacional, dado el tag `conversational` y el pipeline `text-generation`.
- Razonamiento matemático de tipo GSM8K, inferido del nombre del checkpoint y del dataset de desarrollo empleado.
- Alineación por preferencias mediante KTO, orientada a mejorar la deseabilidad de las respuestas según etiquetas binarias.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en alineación con KTO: el modelo sirve como banco de pruebas para estudiar cómo se comporta KTO frente a DPO o RLHF en modelos pequeños, comparando curvas de recompensa y deriva de estilo con presupuestos de cómputo reducidos.
- Evaluación de razonamiento matemático en modelos de ~2B: útil para medir la brecha entre modelos pequeños alineados y sus bases sin alinear en tareas tipo GSM8K, con la ventaja de que cabe en una sola GPU consumer.
- Destilación y generación de datos sintéticos: al ser un modelo pequeño y conversacional, puede emplearse para generar borradores de soluciones matemáticas que luego se filtran con un modelo mayor.
- Reproducción de experimentos de preferencias: dado que el identificador codifica la receta (`min-kto`, `gsm8k`, `pref`, `r1`), es adecuado para replicar el pipeline con TRL y comparar resultados entre semillas o configuraciones.
- Fine-tuning posterior con LoRA/QLoRA: sus 1,88 B de parámetros permiten ajustes adicionales en una RTX 4090 o incluso en GPUs de 16-24 GB con cuantización, lo que lo hace útil para prototipado rápido de tareas específicas.
- Despliegue en entornos con recursos limitados: para demos de chat o asistentes matemáticos en local, siempre que se acepte la falta de garantías de calidad por la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 5-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~2 GB para pesos; en 4 bits: ~1,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 no son necesarias y estarían sobredimensionadas.
- Cabe en GPU consumer: sí, en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama (requiere conversión a GGUF, no publicada por el autor), así como TRL para reentrenamiento.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1 | ~1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste KTO sobre base Qwen 3.5; sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Base oficial con evaluación publicada; alternativa consolidada |
| Qwen2.5-Math-1.5B-Instruct | 1,54 B | 4 096 tokens | Apache 2.0 | Hugging Face | Especializado en matemáticas; comparable en propósito |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña con licencia permisiva y benchmarks publicados |

La comparación con Qwen 3.5 no es posible porque no se dispone de datos verificables del modelo base en la información proporcionada; los modelos listados son alternativas de tamaño similar con licencia y evaluación conocidas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta datos, hiperparámetros ni evaluación; no hay garantías sobre la calidad del ajuste.
- No se han publicado benchmarks, por lo que no se puede afirmar que el modelo mejore a su base en GSM8K u otras tareas.
- Riesgo de alucinación: no evaluado; en modelos de ~2B alineados con KTO sobre un dataset estrecho, la deriva hacia respuestas plausibles pero incorrectas es un riesgo real.
- Sesgos conocidos: no documentados; al no conocerse la composición del dataset de preferencias, no se puede descartar sesgo de estilo o de dominio.
- Limitaciones de contexto e idioma: no disponibles; el nombre sugiere un foco en inglés y matemáticas, pero no está confirmado.
- Restricciones de licencia: la licencia no está indicada, lo que impide asumir uso comercial; hay que contactar con el autor o consultar la licencia de la base Qwen 3.5 subyacente.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa; no recomendable para producción sin evaluación propia.
- El identificador incluye `dev`, lo que sugiere un checkpoint de desarrollo, no una versión estable.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Paper de KTO (Kahneman-Tversky Optimization): https://arxiv.org/abs/2402.01306
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
