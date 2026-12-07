# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr1e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr1e-05-s42` es un derivado de Llama 2 de 7B publicado por el grupo `unl-reset`, orientado a experimentos de *machine unlearning* sobre el conjunto de datos TOFU (Task of Fictitious Unlearning). Se trata de un checkpoint resultante de un proceso de desaprendizaje (olvido selectivo) aplicado sobre una base Llama 2-7B, con el objetivo de eliminar el conocimiento aprendido sobre un subconjunto concreto de autores ficticios (identificado como `forget01`) sin degradar el resto de capacidades del modelo.

El nombre del checkpoint codifica varios hiperparámetros del experimento: `ihl` (probablemente una variante del método de unlearning), `20ep` (20 épocas de entrenamiento), `vila` (posiblemente la técnica o el dataset auxiliar empleado), `lr1e-05` (tasa de aprendizaje 1e-5) y `s42` (semilla 42). El modelo cuenta con 6.738.415.616 parámetros en formato safetensors y un repositorio de 107,8 GB, lo que sugiere que incluye múltiples checkpoints u optimizadores además de los pesos finales.

Su relevancia es principalmente académica: sirve como artefacto de referencia para investigar la eficacia y los efectos secundarios de técnicas de unlearning en modelos de lenguaje, un área activa por sus implicaciones en privacidad, cumplimiento normativo (derecho al olvido) y seguridad de modelos. No está pensado como modelo de producción, sino como material de evaluación comparativa dentro del ecosistema TOFU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (base Llama 2: 4.096 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 (license:llama2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2-7B: un transformer decoder-only con atención multi-cabeza, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint ha sido sometido a un proceso de *machine unlearning* sobre el dataset TOFU, que contiene 200 autores ficticios con 20 preguntas y respuestas cada uno; el subconjunto `forget01` corresponde a los autores que se pretende que el modelo olvide. Los detalles exactos del algoritmo de unlearning (`ihl`), la composición del dataset de retención y los hiperparámetros completos no están documentados en la model card más allá de los que aparecen en el nombre del checkpoint.

El proceso se ejecutó durante 20 épocas con una tasa de aprendizaje de 1e-5 y semilla 42. No se especifica si se emplearon técnicas de regularización, KL-divergence frente al modelo original, o métodos de gradiente ascendente/descendente. La ausencia de información sobre el dataset de entrenamiento, la función de pérdida y los criterios de selección de checkpoint limita la reproducibilidad del experimento.

## Capacidades

- Generación de texto y razonamiento general heredados de Llama 2-7B, potencialmente alterados por el proceso de unlearning.
- Respuesta a preguntas sobre conocimiento general, presumiblemente preservada para autores no incluidos en `forget01`.
- Capacidad de código y matemáticas básicas, sujeta a la degradación que pueda introducir el unlearning.
- Soporte de tool calling: no disponible de forma nativa (Llama 2 base no incluye formato de function calling).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma específica.
- Capacidades multilingües: no documentadas; Llama 2-7B tiene cobertura limitada fuera del inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de técnicas de unlearning: el checkpoint sirve como referencia para medir la eficacia del olvido sobre `forget01` mediante métricas como *forget quality*, *model utility* y *privacy leakage* definidas en el benchmark TOFU.
- Investigación en privacidad de modelos: permite estudiar si el conocimiento de autores ficticios puede recuperarse mediante ataques de extracción o *membership inference*, comparando con el modelo original.
- Análisis de degradación de capacidades: útil para cuantificar la pérdida de rendimiento en tareas generales (MMLU, GSM8K) tras el proceso de unlearning y calibrar el coste del olvido selectivo.
- Reproducción de experimentos académicos: al estar identificado con semilla y hiperparámetros, facilita la replicación de resultados en papers de unlearning.
- Estudio de sesgos residuales: comparar la distribución de respuestas del modelo olvidado frente a la base para detectar sesgos introducidos por el proceso.
- Base para *red-teaming* de pipelines de unlearning: probar si el modelo filtra información del conjunto `forget01` en escenarios de prompting adversarial, como paso previo a desplegar técnicas similares en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB (6.738 M parámetros × 2 bytes).
- VRAM estimada en int8: aproximadamente 7 GB; en int4: aproximadamente 4 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 sin cuantizar; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16; RTX 4070 Ti (12 GB) o superiores para int8/int4.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en fp16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers + accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr1e-05-s42 | 6.738 M | no disponible (base 4.096) | Llama 2 | Hugging Face | Checkpoint de unlearning sobre TOFU |
| meta-llama/Llama-2-7b-hf | 6.738 M | 4.096 | Llama 2 | Hugging Face | Modelo base sin unlearning |
| locuslab/tofu_llama2-7b (referencia TOFU) | 6.738 M | 4.096 | Llama 2 | Hugging Face | Checkpoints de referencia del benchmark TOFU |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | Llama 2 | Hugging Face | Variante alineada para diálogo |

La comparación con los checkpoints de referencia de TOFU es la más directa, ya que comparten dataset de evaluación y protocolo. No se dispone de métricas publicadas para este checkpoint concreto que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El proceso de unlearning puede no eliminar completamente el conocimiento de `forget01`; son posibles filtraciones ante prompts adversariales.
- Riesgo de degradación de capacidades generales (razonamiento, código, matemáticas) no cuantificado en la model card.
- Riesgo de alucinación inherente a Llama 2-7B, potencialmente agravado por el proceso de modificación de pesos.
- Idiomas soportados no documentados; se espera un rendimiento limitado fuera del inglés.
- Licencia Llama 2: uso comercial permitido con restricciones (límite de 700 millones de usuarios mensuales, obligaciones de atribución y aceptación de la licencia); revisar LICENSE.txt y Notice del repositorio.
- No apto para producción sin evaluación previa: es un artefacto de investigación sin pipeline declarado ni documentación de evaluación.
- El repositorio de 107,8 GB sugiere la presencia de múltiples artefactos (checkpoints intermedios, optimizadores), lo que puede complicar su descarga y uso.
- No se documentan sesgos específicos introducidos por el unlearning ni la composición del dataset de retención.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr1e-05-s42
- Benchmark TOFU (paper): https://arxiv.org/abs/2401.06121
- Repositorio TOFU (locuslab): https://github.com/locuslab/tofu
- Llama 2 (paper): https://arxiv.org/abs/2307.09288
- Licencia Llama 2: https://ai.meta.com/llama/license/
