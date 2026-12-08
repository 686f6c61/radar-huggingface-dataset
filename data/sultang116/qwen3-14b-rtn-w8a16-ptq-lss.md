# Sultang116/Qwen3-14B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-14B-RTN-W8A16-PTQ-LSS es una versión cuantizada del modelo Qwen3-14B de Alibaba Qwen, publicada por el usuario Sultang116. Se trata de un checkpoint de investigación generado mediante cuantización de solo pesos (weight-only) con el método RTN (round-to-nearest, sin calibración) a 8 bits, manteniendo las activaciones en bfloat16 (W8A16). El objetivo declarado no es ofrecer un modelo de propósito general optimizado, sino servir como artefacto de estudio para medir cómo la cuantización post-entrenamiento afecta al comportamiento de modelos usados en simulación social (predicción de respuestas a encuestas y de efectos de tratamiento).

El modelo hereda la arquitectura y capacidades de Qwen3-14B, un transformer denso de aproximadamente 14.770 millones de parámetros con ventana de contexto de 32.768 tokens y modo de razonamiento. La cuantización se realizó con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, con grupo de 128 y simetría, excluyendo la capa `lm_head` que se mantiene en bfloat16. El resultado es un checkpoint de 16,5 GB que carga en vLLM 0.25.0 con el kernel Marlin.

Su relevancia es acotada: es un checkpoint de investigación con cero descargas y sin evaluación fuera del estudio para el que fue creado. Resulta útil para quien quiera reproducir el análisis de degradación por cuantización o comparar recetas RTN/GPTQ/AWQ a 8 y 4 bits sobre una base Qwen3-14B, pero no está pensado ni validado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-14B |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-14B) |
| Tipos de cuantizacion | W8A16: pesos int8 group-wise (grupo 128, simetrico, observer memoryless_minmax), activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen3-14B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen3-14B es un transformer denso decoder-only de la familia Qwen3, con aproximadamente 14.770 millones de parámetros y contexto nativo de 32.768 tokens. Esta ficha no dispone de detalles sobre la composición del dataset de preentrenamiento, el número de tokens ni las etapas de alineación (RLHF/DPO) del modelo original; esa información corresponde a la model card de Qwen/Qwen3-14B y no se ha incluido en la documentación proporcionada.

La intervención realizada sobre el checkpoint es exclusivamente de cuantización post-entrenamiento (PTQ). Se aplicó RTN, es decir, redondeo al entero más cercano sin calibración ni datos de ajuste, con cuantización por grupos de 128 elementos, simétrica, y observer `memoryless_minmax`. Solo se cuantizan los pesos; las activaciones permanecen en bfloat16, y la capa `lm_head` se excluye de la cuantización. El empaquetado usa el formato `pack-quantized` de compressed-tensors. No hay reentrenamiento, destilación ni ajuste fino posterior; el checkpoint se verificó para cargar y generar con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-14B base, incluido el modo de razonamiento con etiquetas think.
- Generación de código y matemáticas: capacidades del modelo original, aunque no evaluadas específicamente en esta versión cuantizada.
- Soporte multilingüe: presumiblemente el de Qwen3-14B, si bien la model card de esta versión no documenta idiomas.
- Tool calling / function calling: no documentado en esta model card; depende del soporte del modelo base.
- Razonamiento multi-paso y uso como agente: no evaluado en esta versión.
- Capacidades especiales: no se documentan visión ni audio; es un modelo de texto.
- Uso previsto declarado: exclusivamente investigación sobre el efecto de la cuantización en simulaciones sociales.

## Casos de uso

- Estudio de degradación por cuantización: comparar este checkpoint RTN W8A16 con el Qwen3-14B en bfloat16 y con variantes GPTQ/AWQ a 8 y 4 bits para medir la pérdida de calidad en tareas de simulación social. Es el uso para el que fue creado.
- Predicción de respuestas a encuestas: replicar experimentos donde el modelo simula encuestados y medir cómo la cuantización altera la distribución de respuestas frente al modelo completo.
- Predicción de efectos de tratamiento: usar el modelo como componente de un pipeline de simulación contrafactual y cuantificar el sesgo introducido por el redondeo RTN.
- Reproducción de recetas de cuantización: servir de referencia para validar pipelines con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0 sobre modelos Qwen3.
- Despliegue de bajo coste en vLLM: al reducir el peso a 16,5 GB con kernel Marlin, permite servir un Qwen3-14B con menor huella de memoria que la versión bf16 en entornos de experimentación.
- Benchmarking de kernels: comparar el rendimiento del kernel Marlin W8A16 frente a alternativas en vLLM 0.25.0 para cargas de inferencia de 14B.

## Benchmarks y rendimiento

La única métrica publicada es la perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens, criterio de los papers de GPTQ/AWQ):

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Este modelo (RTN W8A16) | 8,667 | +0,28% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 16,5 GB en disco; en inferencia conviene reservar al menos 18-20 GB para pesos y overhead, más espacio para caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 24 GB o más para una sola instancia.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) para contexto moderado; con 32.768 tokens de contexto la caché KV puede exigir más memoria y conviene reducir la longitud o usar tensor parallelism.
- Despliegue: vLLM 0.25.0 es la opción validada (kernel Marlin). No se documenta soporte para llama.cpp, Ollama ni TGI en esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-14B-RTN-W8A16-PTQ-LSS | 14,77B | 32.768 | safetensors int8 W8A16 | Apache-2.0 | PPL 8,667 en WikiText-2 |
| Qwen/Qwen3-14B (bf16) | 14,77B | 32.768 | safetensors bf16 | Apache-2.0 | PPL 8,643; modelo de referencia |
| Variantes GPTQ/AWQ de Qwen3-14B | 14,77B | 32.768 | safetensors int4/int8 | Apache-2.0 | No comparadas en la información disponible |

No se dispone de datos de benchmarks de tareas para establecer comparaciones de rendimiento con alternativas; la única comparación documentada es la perplejidad frente al modelo base.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo declara explícitamente no ajustado ni evaluado para usos distintos de la simulación social.
- Sin evaluación de tareas: no hay benchmarks de MMLU, código, matemáticas ni tool calling para esta versión cuantizada.
- Degradación por cuantización: aunque el incremento de perplejidad es bajo (+0,28%), RTN sin calibración puede degradar tareas sensibles más de lo que refleja la perplejidad.
- Riesgo de alucinación: heredado del modelo base y no cuantificado en esta versión.
- Idiomas: no documentados en esta model card; conviene verificar el comportamiento multilingüe frente al Qwen3-14B original.
- Licencia: Apache-2.0, con las mismas condiciones que el modelo base; el uso comercial está permitido bajo esa licencia, pero el autor no garantiza idoneidad para producción.
- Reproducibilidad: se proporcionan hashes SHA-256 y un fingerprint de checkpoint (`ckpt_sha`), lo que facilita verificar la integridad de los pesos.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
