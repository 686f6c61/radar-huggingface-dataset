# PososAgapo/memfp-ckpt-olmo-2-0425-1b

## Resumen

`PososAgapo/memfp-ckpt-olmo-2-0425-1b` es un repositorio de checkpoints de investigación derivados de `allenai/OLMo-2-0425-1B`, el modelo base de 1.000 millones de parámetros publicado por el Allen Institute for AI (AI2). No se trata de un modelo entrenado para uso general, sino de una colección de pesos resultantes de ejecuciones cortas de preentrenamiento continuado (continued pretraining) sobre el modelo base, de unos pocos cientos de pasos cada una, organizadas en carpetas separadas por ejecución y por paso.

El propósito declarado por el autor es puramente experimental: servir como material de estudio para analizar la evolución de los pesos durante un preentrenamiento breve. La model card indica explícitamente que no está pensado como modelo utilizable. El repositorio contiene únicamente pesos, sin tokenizador propio ni configuración de inferencia documentada más allá de la carga mediante `AutoModelForCausalLM` con el parámetro `subfolder`.

La relevancia de esta ficha es, por tanto, acotada: resulta útil para quien quiera reproducir o inspeccionar experimentos de continued pretraining sobre OLMo 2 1B, pero no como base para aplicaciones en producción. La licencia heredada es Apache 2.0, la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de OLMo-2-0425-1B) |
| Parámetros totales | 1.000 millones (aproximado, según el modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base soporta hasta 4.096 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente en precisión de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OLMo 2 1B de AI2: un transformer decoder-only con atención causal, normalización RMSNorm no parametrizada en la salida de cada bloque, atención con RoPE y sesgo QK normalizado, entrenado originalmente sobre el corpus Dolma. El checkpoint aquí publicado no modifica esa arquitectura; solo aporta pesos adicionales tras un preentrenamiento continuado corto.

El entrenamiento realizado por el autor consiste en ejecuciones de unas pocas centenas de pasos cada una sobre el modelo base. No se documentan en la información disponible el dataset utilizado, el número exacto de tokens procesados, la tasa de aprendizaje ni si hubo fases de ajuste fino supervisado o preferencias. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, mezcla de expertos). La model card solo indica que se trata de checkpoints de investigación y que los pesos se organizan en subcarpetas por ejecución y paso.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base OLMo 2 1B.
- Razonamiento básico y respuesta a instrucciones en la medida en que lo permita el modelo base, aunque estos checkpoints no han sido ajustados para seguir instrucciones.
- Capacidad multilingüe limitada y no documentada; el modelo base está entrenado mayoritariamente en inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- Uso previsto: inspección de la evolución de pesos durante preentrenamiento continuado, no inferencia de propósito general.

## Casos de uso

- Análisis de dinámica de pesos: comparar los tensores de distintas subcarpetas para estudiar cómo cambian los pesos de OLMo 2 1B tras unos cientos de pasos de preentrenamiento continuado.
- Reproducción de experimentos de continued pretraining: servir como referencia de resultados intermedios para validar pipelines propios de entrenamiento sobre el mismo modelo base.
- Investigación sobre olvido catastrófico: evaluar la degradación o el desplazamiento de capacidades del modelo base tras un ajuste breve con datos nuevos.
- Estudio de estabilidad numérica: analizar la norma de los gradientes y la magnitud de las actualizaciones en las primeras fases del entrenamiento.
- Docencia y formación: usar los checkpoints como ejemplo práctico de cómo se estructuran los artefactos intermedios de un entrenamiento en Hugging Face.
- Comparación de hiperparámetros: si el autor publica varias ejecuciones con distintas configuraciones, contrastar su efecto en los pesos resultantes a igual número de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 2 GB solo para pesos, más memoria para activaciones y caché KV; con contexto largo puede acercarse a 4-6 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,2-1,5 GB para pesos; en 4 bits, en torno a 0,7-1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4). Para cuantización 4 bits cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más en fp16, y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")`, vLLM, llama.cpp u Ollama si se convierten los pesos a GGUF, y TGI.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 1.000 millones de parámetros, en una RTX 4090 se espera un throughput del orden de miles de tokens por segundo en batching, pero no hay mediciones publicadas para estos checkpoints.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-olmo-2-0425-1b | ~1.000 M | no disponible | Apache 2.0 | Hugging Face | Checkpoints de investigación, no aptos para producción |
| allenai/OLMo-2-0425-1B | ~1.000 M | 4.096 tokens | Apache 2.0 | Hugging Face | Modelo base completo, sí utilizable |
| allenai/OLMo-2-1124-7B | ~7.000 M | 4.096 tokens | Apache 2.0 | Hugging Face | Versión mayor de la misma familia |
| Qwen2.5-1.5B | ~1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con contexto mayor |

## Limitaciones y advertencias

- No es un modelo utilizable: la propia model card lo describe como checkpoints de investigación y no como modelos de uso general.
- No se ha realizado ajuste para seguir instrucciones; las respuestas pueden ser incoherentes o divagatorias.
- No hay información sobre sesgos, dataset de entrenamiento ni evaluación de seguridad.
- Riesgo elevado de alucinación y de degradación de capacidades respecto al modelo base, dado el entrenamiento breve y no documentado.
- Idiomas soportados no documentados; se hereda el sesgo hacia el inglés del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de pesos derivados de OLMo 2 1B conviene revisar las condiciones del modelo base y citar adecuadamente a AI2.
- En producción no debería desplegarse este repositorio; en su lugar, usar `allenai/OLMo-2-0425-1B` o un ajuste supervisado del mismo.
- El tamaño del repositorio (8,9 GB) sugiere que contiene múltiples subcarpetas con pesos; la carga requiere indicar el `subfolder` correcto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-olmo-2-0425-1b
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Familia OLMo 2 de AI2: https://allenai.org/olmo
- Repositorio de código de OLMo: https://github.com/allenai/OLMo
- Paper de OLMo 2: https://arxiv.org/abs/2501.00656
