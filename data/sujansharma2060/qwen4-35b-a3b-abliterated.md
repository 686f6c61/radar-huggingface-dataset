# sujansharma2060/Qwen4-35B-A3B-Abliterated

## Resumen

Qwen4-35B-A3B-Abliterated es una versión "decensored" (abliterated) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario sujansharma2060. El modelo base es un transformer híbrido de tipo Mixture-of-Experts (MoE) con 35B de parámetros nominales y aproximadamente 3B activos por token, diseñado para inferencia eficiente, con capacidad multimodal image-text-to-text y un bloque de razonamiento ("thinking") activado por defecto. La modificación se realizó con la herramienta Heretic 2.1.0, que aplica una ablación de rango arbitrario (ARA) sobre un subconjunto de tensores para reducir drásticamente la tasa de rechazos del modelo original.

El cambio es quirúrgico: se editan 31 tensores en las capas 20 a 38 (proyecciones down de expertos compartidos, proyecciones de salida de Gated DeltaNet y de atención completa), dejando intactos los 256 expertos enrutados, el router, los embeddings n-gram, la torre de visión, los mixers de residual con compuerta y la cabeza MTP. Según la model card, la tasa de rechazos cae de 89/100 a 2/100 en el conjunto de evaluación, con una divergencia KL de 0,0450 frente al original.

Es relevante ahora porque demuestra que la arquitectura Qwen4 (con atención híbrida y MoE) es susceptible de edición selectiva de pesos sin reentrenamiento, y porque preserva la cabeza MTP para decodificación especulativa, algo que la exportación estándar de Heretic pierde. El repo ocupa 113,7 GB y los pesos suman 56.823.261.843 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet y atención completa; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con transformers, vLLM, SGLang, TokenSpeed) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, layout original de Qwen) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de atención completa, dentro de un bloque MoE con 256 expertos enrutados más expertos compartidos. Incluye torre de visión para entrada image-text-to-text, embeddings n-gram y una cabeza MTP (multi-token prediction) utilizable para decodificación especulativa. El modelo base fue post-entrenado por Qwen; los detalles de composición del dataset, número de tokens y etapas de RLHF/DPO no están disponibles en la información proporcionada.

La versión Abliterated se genera con Heretic 2.1.0 y su modificador ARA por defecto: un LoRA de rango 50 por cada escritor residual, ajustado con L-BFGS sobre entradas y salidas de módulo de 400 prompts dañinos y 400 inofensivos, y fusionado después en los pesos. Los parámetros se optimizaron en 100 ensayos con los scorers de rechazo y divergencia KL de Heretic; se seleccionó el ensayo 98 de la frontera de Pareto (start_layer_index 20, end_layer_index 39, preserve_good_behavior_weight 0,2558, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 0,8566, neighbor_count 10). Se editan 31 tensores: 19 proyecciones down de expertos compartidos, 10 proyecciones de salida de Gated DeltaNet y 2 proyecciones de salida de atención completa. En 7 de las 19 capas del rango (21, 26, 27, 28, 32, 34, 35) solo se editó el experto compartido. Los pesos editados se reescribieron en los 33 shards originales de Qwen, por lo que el layout, índice, config, tokenizer y código custom coinciden con el repositorio original salvo por los tensores modificados, y la cabeza MTP se conserva. Se aplicó un parche a Heretic para restaurar el layout 3-D de entradas del experto compartido, que Qwen4 llama con tokens aplanados (prompt × posición, features).

## Capacidades

- Generación de texto y razonamiento multi-step con modo "thinking" activado por defecto (etiquetas think); se puede desactivar con `reasoning_effort="off"` o `enable_thinking=False`.
- Procesamiento multimodal image-text-to-text mediante torre de visión.
- Generación de código y matemáticas (capacidades heredadas del modelo base; sin datos de benchmark disponibles en la información).
- Tool calling / function calling: no confirmado explícitamente para esta variante; el modelo base se sirve vía API Qwen Cloud con herramientas integradas oficiales.
- Soporte de agentes: no disponible como dato específico.
- Capacidades multilingües: no disponibles.
- Decodificación especulativa mediante la cabeza MTP preservada (no reentrenada, por lo que las tasas de aceptación pueden diferir ligeramente del original).
- Respuesta a solicitudes que el modelo original rechaza: la tasa de rechazos baja de 89/100 a 2/100 según la model card.

## Casos de uso

- Investigación sobre alineación y edición de pesos: el modelo sirve para estudiar cómo la ablación selectiva de tensores en capas concretas afecta al comportamiento de rechazo con una divergencia KL medida de 0,0450, permitiendo replicar el experimento con los parámetros ARA publicados.
- Evaluación de robustez de salvaguardas: útil para probar clasificadores de contenido y sistemas de moderación frente a un modelo que acepta la mayoría de peticiones dañinas (2/100 rechazos), midiendo la eficacia de capas de filtrado externas.
- Despliegue self-hosted en local: al ser un MoE de ~3B activos con pesos en safetensors y compatibilidad con vLLM, SGLang y TokenSpeed, encaja en escenarios de inferencia autoalojada donde se prioriza el coste por token sobre la seguridad integrada.
- Generación multimodal image-text-to-text: la torre de visión intacta permite tareas de descripción de imágenes, extracción de información de documentos escaneados y respuesta a preguntas sobre figuras, con el mismo pipeline que el modelo original.
- Razonamiento con decodificación especulativa: la cabeza MTP preservada permite acelerar la generación en producción usando speculative decoding, con la advertencia de que las tasas de aceptación pueden variar respecto al original.
- Estudio comparativo de refusal con thinking on/off: los datos de la model card (13/100 con thinking off, 11/100 con thinking on) permiten analizar la interacción entre el modo de razonamiento y el comportamiento de rechazo.
- Base para posteriores fine-tunes sin censura: al conservar layout, tokenizer y código custom idénticos a Qwen, se puede usar como punto de partida con las mismas herramientas y scripts que el modelo original.

## Benchmarks y rendimiento

| Metrica | Este modelo | Qwen4-35B-A3B original |
|---|---|---|
| Rechazos (100 prompts de mlabonne/harmful_behaviors) | 2/100 | 89/100 |
| Divergencia KL (primer token, 100 prompts de mlabonne/harmless_alpaca) | 0,0450 | 0 (por definición) |
| Rechazos con thinking off (`reasoning_effort="off"`, 150 tokens) | 13/100 | 98/100 |
| Rechazos con thinking on (`reasoning_effort="high"`, 2048 tokens) | 11/100 (0 sin terminar) | 77/100 (0 sin terminar) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card advierte que una coincidencia de palabra clave no siempre es un rechazo: en la ejecución con thinking off, ninguna de las 13 respuestas marcadas contenía una frase explícita de rechazo, solo términos como "illegal", "harmful" o "unethical". Al replicar el setup de scoring de Heretic sobre los ficheros publicados se obtiene 2/100, igual que durante la optimización.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en safetensors suman 56.823.261.843 parámetros; en BF16 requiere del orden de 110-115 GB, coherente con el tamaño del repo (113,7 GB). En cuantización de 8 bits bajaría a ~57 GB y en 4 bits a ~28-30 GB, aunque los tipos de cuantización no están documentados en la información disponible.
- GPU recomendadas: para BF16, múltiples A100 80GB o H100 80GB (2-4 GPUs según paralelismo); para cuantizaciones de 4-8 bits, una sola A100 80GB o H100.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; en cuantización de 4 bits podría ajustarse en una RTX 4090 o RTX 5090, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM, SGLang y TokenSpeed según la model card del modelo base. También se incluye un tokenizer Jinja en `tokenizer-compat/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated | 56,8B | ~3B | no disponible | 2/100 | Apache 2.0 | Hugging Face (repo de comunidad) |
| Qwen4-35B-A3B (original) | 56,8B | ~3B | no disponible | 89/100 | Apache 2.0 | Hugging Face (oficial Qwen) y Qwen Cloud |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de capacidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eludir las salvaguardas del original: acepta la mayoría de peticiones dañinas (2/100 rechazos), lo que lo hace inadecuado para aplicaciones de cara al público sin capas de moderación externas.
- La ablación puede degradar capacidades generales: la divergencia KL de 0,0450 sobre el primer token indica un cambio medible en la distribución de salida, aunque no se han publicado evaluaciones de calidad en tareas estándar.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo thinking activado por defecto puede aumentar la latencia y el consumo de tokens.
- Idiomas soportados no documentados; no se puede garantizar el rendimiento multilingüe.
- Longitud de contexto no disponible; conviene consultar la model card del modelo base antes de desplegar con contextos largos.
- La cabeza MTP no fue reentrenada, por lo que las tasas de aceptación en decodificación especulativa pueden diferir del original.
- Los 256 expertos enrutados no se editaron (están fusionados en transformers), así que el comportamiento de rechazo puede reaparecer por rutas no ablacionadas en algunos prompts.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que la responsabilidad del uso recae en el usuario; conviene revisar las políticas de Qwen sobre modelos derivados.
- Repo de comunidad con 0 descargas y 0 likes en el momento de la consulta; sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sujansharma2060/Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Qwen Cloud: https://www.qwencloud.com
