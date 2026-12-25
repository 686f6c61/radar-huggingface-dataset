# PGRG/Qwen3-8B-DeepMath-Gr-step100

## Resumen

Qwen3-8B-DeepMath-Gr-step100 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-8B publicado por el usuario PGRG en Hugging Face. Se trata de un experimento de entrenamiento de 100 pasos sobre el conjunto de datos DeepMath-Hard (filtrando problemas con dificultad de al menos 8.5), con una tasa de aprendizaje de 1e-6 y una semilla de entrenamiento fija (42).

El modelo conserva la arquitectura y el tamaño del Qwen3-8B original: 8.190.735.360 parámetros, pesos en safetensors y una ventana de contexto que no se especifica en la model card. Su relevancia es acotada: se trata de una publicación de investigación con 0 descargas y 0 likes en el momento de la consulta, orientada a estudiar el efecto de entrenar únicamente con gradientes en la posición de respuesta (alpha = 0) sobre problemas matemáticos de alta dificultad.

El propósito declarado es la inferencia en precisión BF16 y el análisis del impacto del ajuste fino selectivo en el razonamiento matemático. No hay datos publicados sobre benchmarks ni sobre el proceso completo de entrenamiento más allá de los hiperparámetros citados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parámetros. La model card no detalla la arquitectura interna (número de capas, cabezas de atención, tipo de atención ni contexto máximo), por lo que esos datos deben consultarse en la ficha del modelo base.

El ajuste fino se realizó durante 100 pasos sobre DeepMath-Hard, un subconjunto de problemas matemáticos con dificultad de al menos 8.5. La innovación técnica destacada es el uso de gradientes únicamente en la posición de respuesta (alpha = 0), lo que implica que el actualizador Adam solo recibe contribuciones de los tokens de respuesta y no de los tokens de entrada o de contexto. La tasa de aprendizaje fue de 1e-6 y la semilla de entrenamiento, 42. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Se recomienda BF16 para inferencia y se proporcionan digests SHA256 en `checksums.json`.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento matemático orientado a problemas de alta dificultad (entrenado sobre DeepMath-Hard con dificultad >= 8.5).
- Capacidad de ajuste selectivo: el entrenamiento solo actualizó parámetros a partir de gradientes en la posición de respuesta.
- Soporte de tool calling / function calling: no disponible (no documentado en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible.
- Otras capacidades especiales (modo thinking, visión, audio): no disponible. La model card no menciona etiquetas think ni modalidades adicionales.

## Casos de uso

- Evaluación de investigación sobre entrenamiento selectivo: el modelo sirve para comparar el efecto de alpha = 0 (solo gradientes en la posición de respuesta) frente al entrenamiento completo en tareas de razonamiento matemático, dado que el ajuste es de solo 100 pasos con hiperparámetros documentados.
- Generación de soluciones matemáticas de alta dificultad: al haberse ajustado sobre DeepMath-Hard (dificultad >= 8.5), es adecuado para probar la resolución de problemas matemáticos complejos y analizar si el ajuste selectivo mejora o degrada el rendimiento del Qwen3-8B base.
- Reproducibilidad experimental: con semilla 42, LR 1e-6 y 100 pasos documentados, el modelo permite reproducir experimentos de fine-tuning parcial y verificar los digests SHA256 incluidos en `checksums.json`.
- Integración en pipelines de transformers: la model card incluye un ejemplo de carga con `AutoModelForCausalLM` y `AutoTokenizer`, lo que permite insertarlo en flujos de evaluación existentes para modelos Qwen3.
- Estudio de degradación o deriva tras fine-tuning: útil para medir si el ajuste de 100 pasos sobre un dataset específico afecta a capacidades generales del modelo base (conversación, generación de texto) en comparación con Qwen3-8B.
- Base para futuros ajustes: al mantener la estructura y el tokenizador de Qwen3-8B, puede emplearse como punto de partida para experimentos adicionales de fine-tuning o cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos (el tamaño del repositorio es de 16,4 GB), más memoria adicional para activaciones y KV cache; se estima un mínimo de 18-20 GB de VRAM para inferencia en BF16.
- GPU recomendadas: no disponibles de forma explícita en la información proporcionada. Por el tamaño (8,2 mil millones de parámetros), encaja en GPU de 24 GB o superiores si se cuantiza, y en GPU de 40-80 GB (A100, H100) en BF16.
- ¿Cabe en GPU de consumo? No hay datos específicos. En BF16 un modelo de 8,2B suele requerir más de 16 GB, por lo que cabría en RTX 4090 (24 GB) con margen limitado; en cuantización de 8 bits o 4 bits cabría en GPU de 16 GB, pero no se documentan cuantizaciones publicadas.
- Opciones de despliegue: la model card solo muestra carga con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`, `use_safetensors=True`, `torch_dtype="auto"`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-DeepMath-Gr-step100 | 8,19B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B (modelo base) | ~8,19B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros ajustes sobre Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa parcial: el modelo se diferencia del Qwen3-8B base únicamente por 100 pasos de ajuste fino sobre DeepMath-Hard con entrenamiento selectivo de gradientes. No hay datos comparativos de rendimiento entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se publican benchmarks, por lo que no se conoce si el ajuste de 100 pasos mejora o degrada el rendimiento respecto al modelo base.
- La model card no especifica la longitud de contexto, los idiomas soportados ni las cuantizaciones disponibles.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 8B; no se documenta ningún mecanismo de mitigación.
- Sesgos conocidos: no disponibles. Al derivar de Qwen3-8B, hereda los sesgos del modelo base, que no se detallan en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-8B tiene su propia licencia que debe verificarse.
- El ajuste selectivo (solo gradientes en la posición de respuesta) puede afectar de forma no uniforme a las capacidades generales del modelo; se recomienda evaluar antes de usar en tareas distintas de las matemáticas.
- Los pesos están pensados para inferencia en BF16; no se garantiza el comportamiento en otras precisiones.
- Al ser un fine-tuning de solo 100 pasos, la especialización matemática es limitada y no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-DeepMath-Gr-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
