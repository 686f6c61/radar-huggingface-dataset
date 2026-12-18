# staccs/Qwen3-32B-lecore-19g-mlx

## Resumen

`staccs/Qwen3-32B-lecore-19g-mlx` es una cuantización en formato MLX del modelo Qwen3-32B, publicada por el usuario `staccs` como "open bake" experimental. El modelo base es Qwen/Qwen3-32B, un transformer denso de 32.000 millones de parámetros desarrollado por Alibaba Qwen, con licencia Apache 2.0. Esta variante redistribuye los pesos cuantizados para ejecutarse en Apple Silicon mediante la librería `mlx-lm`.

La model card describe un proceso de asignación de bits por tensor basado en la medición de daño KL sobre una mezcla de calibración (WikiText-2, código Python y sondas estructuradas). Sin embargo, el propio autor reconoce que el presupuesto de tamaño final acabó manteniendo todos los tensores lineales en 4 bits (grupo 64), por lo que en la práctica el export es una cuantización uniforme de 4 bits con embeddings a 4 bits y `lm_head` a 6 bits, no una mezcla de precisión variable como sugiere el nombre "lecore-19g".

Su relevancia es limitada: se trata de un experimento de cuantización con 148 descargas y 0 likes, con un estado declarado como "bake status: OPEN" y sin manifiesto de circuitos completo. Es útil como referencia para quienes investigan cuantización MLX en Apple Silicon, pero presenta una regresión documentada en GSM8K que lo hace poco recomendable para tareas de razonamiento matemático few-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B base) |
| Parámetros totales | 32.000 millones (modelo base Qwen3-32B; el recuento del repo no está verificado) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | MLX 3-bit affine (etiqueta del repo); en la práctica uniforme 4-bit grupo 64, embeddings 4-bit, lm_head 6-bit |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 18,62 GB de pesos, 21,7 GB de repo |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer denso de 32.000 millones de parámetros. Esta variante no ha sido reentrenada: es una cuantización post-entrenamiento del checkpoint original, convertida con `mlx_lm.convert` y un `quant_predicate` por capa.

El proceso de cuantización descrito en la model card mide el daño de cuantizar cada tensor lineal de forma aislada a 2, 3 y 4 bits mediante KL entre distribuciones de siguiente token, usando una mezcla de calibración de 3.066 tokens de WikiText-2 train, 1.022 tokens de código Python y sondas estructuradas de leCore. La asignación es voraz: parte de 4 bits en todo y aplica degradaciones mientras el tamaño predicho quepa en el presupuesto. El histograma de bits resultante es `{'2': 0, '3': 0, '4': 448, '8': 0, '16': 0}`, lo que confirma que no hubo degradaciones: todos los tensores lineales quedaron a 4 bits. El propio autor advierte que la línea base justa es MLX 4-bit estándar, no 3-bit.

La model card menciona además un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, y un estado de circuitos "pending bake". No hay información sobre datos de entrenamiento del modelo base, RLHF/DPO ni innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: el modelo base Qwen3-32B los soporta, pero esta cuantización muestra una regresión severa en GSM8K (ver benchmarks).
- Generación de código: la perplejidad en código Python se mantiene cercana a bf16 (3,94 frente a 3,50).
- Modo "thinking" del modelo base (etiquetas think), según se deduce de la nota sobre el estilo de razonamiento largo en GSM8K.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés declarado.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está pensado para ejecutarse con `mlx-lm` en Macs con Apple Silicon; su tamaño de 19,35 GB totales permite cargarlo en equipos con 24 GB o 36 GB de memoria unificada.
- Experimentación en cuantización MLX: sirve como caso de estudio reproducible para investigar asignación de bits por tensor, ya que la model card documenta el método y los resultados medidos.
- Generación de texto en inglés de uso general: conversación y redacción en inglés con calidad cercana a bf16 en perplejidad de contexto corto (11,48 frente a 9,73 en WikiText-2).
- Asistencia de código Python: la perplejidad en código (3,94 frente a 3,50 de bf16) sugiere que puede usarse para autocompletado o generación de código en inglés, aunque no se han medido benchmarks específicos de código.
- Base para comparativas de cuantización: permite contrastar MLX 4-bit frente a bf16 y frente a MLX 3-bit estándar en tareas de perplejidad.
- Evaluación de regresiones por cuantización: útil para estudiar por qué la cuantización de las capas MLP degrada el razonamiento matemático few-shot, como documenta el diagnóstico del autor.
- No se recomienda para matemáticas few-shot en producción: el propio autor indica que para eso se usen cuantizaciones estándar o un presupuesto mayor.

## Benchmarks y rendimiento

Perplejidad medida sobre los pesos enviados (decuantizados a bf16 en GPU, secuencia 512):

| Modelo | Tamaño (GB, pesos) | bpw | WikiText-2 ppl (32.704 tok) | Python-code ppl (8.176 tok) |
|---|---|---|---|---|
| bf16 referencia | – | 16 | 9,7287 | 3,5031 |
| Este repo (leCore Unicron mix) | 18,62 | 4,547 | 11,4757 | 3,9427 |
| MLX 3-bit estándar, grupo 64 | 14,33 | 3,500 | 39,0780 | 7,4644 |

Benchmarks con lm-eval-harness 0.4.9 sobre los pesos enviados decuantizados a bf16:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 85,3% | 27,0% | 34,0% |
| MLX 3-bit affine estándar, grupo 64 (simulado) | 80,9% | 83,0% | 78,0% |

Diagnóstico de la regresión en GSM8K (primeros 20 problemas):

| Configuración | strict | flexible |
|---|---|---|
| bf16 | 70% | 80% |
| Este export | 25% | 30% |
| Este export con MLP en bf16 | 75% | 75% |
| Este export con embeddings en bf16 | 25% | 25% |
| Este export con lm_head en bf16 | 20% | 15% |

El autor concluye que la deriva proviene de los pesos MLP a 4 bits y que el modelo razona correctamente pero en estilo "thinking" largo, superando el límite de 320 tokens antes de escribir la respuesta. Los benchmarks son subconjuntos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K), con un ruido de muestreo estimado de ±2–4 puntos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,35 GB totales según la model card (17,35 GB de pesos en la tabla de cuantización; 18,62 GB de pesos en la tabla de perplejidad).
- Compatibilidad declarada por el autor: cabe en 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: Apple Silicon con `mlx-lm` (único backend funcional según la model card). TensorFold para ROCm, MLX y MPS está "coming", con PRs abiertos y sin tokens generados desde ningún checkpoint.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con al menos 24 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen3-32B lecore MLX) | 32B (base) | No disponible | MMLU 85,3%; GSM8K 27,0% strict | Apache 2.0 | Hugging Face, 148 descargas |
| Qwen/Qwen3-32B (bf16) | 32B | No disponible | GSM8K 70% strict (20 problemas) | Apache 2.0 | Hugging Face |
| Qwen3-32B MLX 3-bit estándar (grupo 64) | 32B (base) | No disponible | MMLU 80,9%; GSM8K 83,0% strict (simulado) | Apache 2.0 | Conversión estándar MLX |

La comparativa se limita al propio ecosistema Qwen3-32B porque la información proporcionada no incluye otros modelos comparables. Frente a bf16, este export pierde 45 puntos en GSM8K strict en el subconjunto de 20 problemas; frente a MLX 3-bit estándar, gana 4,4 puntos en MMLU pero pierde 56 puntos en GSM8K strict, lo que refleja que el presupuesto de bits se gastó en mantener perplejidad baja a costa del razonamiento matemático.

## Limitaciones y advertencias

- Regresión severa en GSM8K: 27,0% strict frente a 70% de bf16 y 83,0% de MLX 3-bit estándar. El autor lo atribuye a los pesos MLP a 4 bits.
- Estado experimental: "bake status: OPEN", sin manifiesto de circuitos, con un archivo `model-qwencoin-circuits.safetensors` sin cobertura. No es un modelo listo para producción.
- El nombre "lecore-19g" y la etiqueta "3-bit" no reflejan la cuantización real, que es uniforme 4-bit (grupo 64) con embeddings 4-bit y lm_head 6-bit.
- Idiomas: solo inglés declarado; no hay información sobre capacidades multilingües.
- Contexto: no se especifica la longitud de contexto soportada en la información disponible.
- Sesgos y alucinaciones: no hay información específica en la model card; aplican los del modelo base Qwen3-32B.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y la regresión en matemáticas desaconsejan su uso en producción sin evaluación propia.
- Solo funciona en Apple Silicon con `mlx-lm`; los backends ROCm, MLX y MPS de TensorFold están en PRs abiertos sin validación.
- La model card incluye enlaces promocionales a un servicio de radio en streaming (fullstacc.fun) sin relación técnica con el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (sin relación técnica): https://fullstacc.fun
