# sartajbhuvaji/bonsai-distilled-depth24-experts0-500-warmup75-lr1e4-fixedloss-best

## Resumen

Bonsai depth24/experts0 es un checkpoint experimental de investigación publicado por Sartaj Bhuvaji dentro del proyecto bonsai, cuyo objetivo es aplicar la receta de poda estructurada y destilación de conocimiento Minitron (Muralidharan et al. 2024, Sreenivas et al. 2024) a un modelo de mezcla de expertos (MoE), un eje de poda que ninguno de esos trabajos cubre. El modelo parte de Qwen/Qwen3-30B-A3B-Base y se especializa en autocompletado de código TypeScript.

La intervención consiste en una poda puramente de profundidad: se eliminan 24 de las 48 capas del transformer, conservando los 128 expertos enrutados por capa. El resultado son aproximadamente 15,58 mil millones de parámetros, un 51,1 % del total del modelo base. Posteriormente se realiza una destilación de conocimiento contra el profesor sin corregir durante 500 pasos.

El modelo es relevante como evidencia negativa más que como artefacto de producción: el propio autor lo desaconseja explícitamente. En la suite completa HumanEval-TS (159 problemas, temperatura 0,2, top-p 0,95) obtiene un pass@1 de 0,107 (17/159) frente al 0,717 (114/159) del Qwen3-30B-A3B-Base sin podar, es decir, un 14,9 % de la precisión del profesor conservando el 51,1 % de los parámetros. La conclusión del autor es que la poda de profundidad cuesta mucha más precisión por parámetro eliminado que una poda equivalente de expertos (depth0/experts64, de tamaño similar, obtiene 5,4 veces más precisión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), poda estructurada de profundidad |
| Parametros totales | 15.577.227.264 (~15,58B) |
| Parametros activos | no disponible (el modelo base Qwen3-30B-A3B activa ~3B; el checkpoint no lo declara) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura MoE del Qwen3-30B-A3B-Base (48 capas originales con 128 expertos enrutados por capa) pero con la mitad de las capas: se mantienen 24 de las 48. No se elimina ningún experto (0 de 128), de modo que la poda es exclusivamente en el eje de profundidad. El total resultante es de ~15,58B parámetros, el 51,1 % del baseline de ~30,5B.

El entrenamiento sigue la receta Minitron de poda estructurada más destilación de conocimiento, con un schedule corto de pérdida fija de 500 pasos, 75 pasos de warmup y un learning rate máximo de 1e-4. La destilación se hace contra el profesor sin corregir (uncorrected teacher). El checkpoint publicado es el paso 499 (el final del entrenamiento), sin mínimo anterior: no hubo una selección por mejor métrica intermedia. El autor señala que la poda de profundidad tiene un coste de precisión por parámetro muy superior al de una poda de expertos de tamaño comparable, lo que sugiere que en MoE el eje de profundidad es mucho más sensible que el de anchura de expertos.

## Capacidades

- Generación de texto autoregresiva estándar, heredada del modelo base.
- Autocompletado y generación de código TypeScript, objetivo declarado del ajuste.
- Conversación multi-turno (etiqueta `conversational` en el repo).
- Integración con la librería `transformers` y compatibilidad con endpoints de Hugging Face.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre poda de MoE: el checkpoint sirve como punto de comparación reproducible para medir cuánto degrada la poda de profundidad frente a la poda de expertos en un mismo modelo base. Es su uso principal y el que justifica su publicación.
- Estudio de destilación con schedules cortos: permite analizar el efecto de 500 pasos de destilación con pérdida fija sobre un modelo ya podado, útil para calibrar presupuestos de entrenamiento en recetas Minitron.
- Reproducción de resultados negativos: valida empíricamente la afirmación de que la profundidad es un eje de poda desaconsejado en arquitecturas MoE, con una métrica concreta (pass@1 en HumanEval-TS).
- Baseline de ablación en papers o tesis: sirve como referencia para trabajos que comparen ejes de poda (profundidad, expertos, anchura) sobre Qwen3-30B-A3B.
- Pruebas de pipelines de evaluación de código: al ser un modelo pequeño en disco (31,2 GB en safetensors) y con licencia Apache 2.0, se puede integrar en entornos de CI para validar harness de evaluación tipo MultiPL-E.
- Docencia y divulgación: ejemplo didáctico de cómo una poda agresiva sin suficiente recuperación destruye capacidades, útil para explicar el equilibrio entre compresión y rendimiento.

No se recomienda su uso en producción para autocompletado real: el propio autor lo desaconseja.

## Benchmarks y rendimiento

| Modelo | HumanEval-TS pass@1 | Problemas resueltos |
|---|---|---|
| Qwen3-30B-A3B-Base (sin podar) | 0,717 | 114/159 |
| Bonsai depth24/experts0 (este modelo) | 0,107 | 17/159 |

Condiciones: suite completa HumanEval-TS (TypeScript MultiPL-E) de 159 problemas, temperatura 0,2, top-p 0,95. El modelo retiene el 14,9 % de la precisión del profesor con el 51,1 % de sus parámetros. No se han publicado otros benchmarks (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 31 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPU de 40 GB o superior (A100 40/80 GB, H100, L40S).
- En cuantización de 8 bits cabría en GPUs de 24 GB (RTX 4090, A10G 24 GB), aunque el repo no publica versiones cuantizadas.
- En 4 bits podría caber en GPUs de 16 GB, pero no hay GGUF ni cuantizaciones oficiales disponibles.
- Opciones de despliegue: `transformers` (librería declarada), y presumiblemente vLLM o TGI al ser una arquitectura qwen3_moe estándar, aunque no está verificado en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-TS pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai depth24/experts0 | ~15,58B | no disponible | 0,107 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Base | ~30,5B | no disponible | 0,717 | Apache 2.0 | Hugging Face |
| Bonsai depth0/experts64 | tamaño similar (no especificado) | no disponible | ~0,578 (5,4x la de este modelo, según el autor) | Apache 2.0 | Colección bonsai |

La comparación interna del proyecto es la más informativa: con un tamaño comparable, la poda de expertos (depth0/experts64) conserva aproximadamente 5,4 veces más precisión que la poda de profundidad. No se dispone de datos de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa de capacidad: pass@1 de 0,107 frente a 0,717 del profesor, una pérdida del 85 % de precisión relativa. El autor lo marca explícitamente como "not recommended".
- Sesgos conocidos: no documentados, pero al derivar de Qwen3-30B-A3B-Base hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: elevado en la práctica por la pérdida de capacidad; no hay evaluación específica de factualidad.
- Limitaciones de idioma: no se declaran idiomas soportados; el ajuste está orientado a TypeScript, lo que puede degradar el rendimiento en otros lenguajes y en lengua natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado del modelo hace inviable su uso en producción.
- Checkpoint final sin selección: el autor confirma que el paso 499 es el mejor y que no hubo mínimo anterior, lo que indica que el entrenamiento no convergió a un óptimo claro.
- Longitud de contexto no documentada: no se puede asumir la del modelo base sin verificación.
- Repositorio de código privado: el writeup completo y el código están en un repositorio de GitHub privado, lo que limita la reproducibilidad.
- Madurez: 33 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/bonsai-distilled-depth24-experts0-500-warmup75-lr1e4-fixedloss-best
- Colección bonsai: https://huggingface.co/collections/sartajbhuvaji/bonsai-6adaa6c9472b58d28f07d796
- Repositorio de código y writeup (privado): github.com/SartajBhuvaji/bonsai
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Paper Minitron (Muralidharan et al. 2024): no disponible en la información proporcionada
- Paper de destilación asociado (Sreenivas et al. 2024): no disponible en la información proporcionada
