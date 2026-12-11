# RedHatAI/Qwen4-35B-A3B-MXFP4xFP8

## Resumen

Qwen4-35B-A3B-MXFP4xFP8 es una versión cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por RedHatAI el 10 de diciembre de 2026. Se trata de un transformer MoE (mixture of experts) con capacidad de entrada de texto e imagen y salida de texto, pensado para servir en producción con una huella de memoria notablemente reducida respecto al original en BF16. La cuantización combina pesos MXFP4 en el backbone del lenguaje y en los expertos enrutados del módulo MTP, con activaciones FP8 dinámicas por grupo, mientras el resto de parámetros permanece en BF16.

El checkpoint ocupa 63,1 GB frente a los 113,7 GB del snapshot BF16 de origen, lo que supone una reducción del 44,5% en disco. Según la model card, la recuperación media de precisión en tres benchmarks (GPQA Diamond, MMLU y SWE-bench Verified) es del 99,91%, con un rendimiento prácticamente idéntico al modelo base. Está optimizado para vLLM e incluye receta de despliegue con decodificación especulativa MTP y caché KV en NVFP4.

Es relevante ahora porque permite desplegar un modelo multimodal de gran tamaño con licencia Apache 2.0 en infraestructura más modesta, manteniendo capacidades de razonamiento, conocimiento y código muy cercanas al original. El pipeline declarado es image-text-to-text y la librería es transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal) |
| Parámetros totales | 56.823.261.843 (~56,8 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (pesos) + FP8 dinámico (activaciones); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con arquitectura Qwen4MoeForConditionalGeneration, que procesa entradas de texto e imagen y genera texto. La versión cuantizada mantiene la estructura del original, pero aplica GPTQ con iMatrix sobre el backbone del lenguaje y un QuantizationModifier sobre los expertos enrutados del módulo MTP (multi-token prediction) en una única llamada oneshot de LLM Compressor. Los pesos elegibles del backbone y los expertos enrutados MTP se almacenan en MXFP4 con inputs FP8 dinámicos por grupo; el resto de proyecciones MTP y demás parámetros permanecen en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable de esta versión es la receta de cuantización combinada (GPTQ + iMatrix + MXFP4 + FP8 dinámico) y el soporte de decodificación especulativa mediante MTP con tres tokens especulativos, además de la integración con vLLM para servir con caché KV en NVFP4.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante etiquetas think y parser de razonamiento en vLLM.
- Procesamiento de imágenes como entrada (pipeline image-text-to-text), con salida de texto.
- Generación de código y resolución de tareas de ingeniería de software, evaluado en SWE-bench Verified.
- Conocimiento general y respuesta a preguntas de dominio amplio, evaluado en MMLU.
- Razonamiento científico y de nivel experto, evaluado en GPQA Diamond.
- Soporte de tool calling y function calling, con parser de herramientas qwen4 en vLLM.
- Capacidades de agente y razonamiento multi-paso, con decodificación especulativa MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia en ingeniería de software: el modelo resuelve tareas de SWE-bench Verified con un 75,8% de acierto, por lo que puede integrarse en pipelines de revisión y parcheo de código con contexto de repositorio.
- Agentes autónomos con tool calling: el soporte de function calling y el parser qwen4 en vLLM permiten construir agentes que invocan APIs y ejecutan pasos encadenados.
- Razonamiento científico y análisis técnico: con un 82,83% en GPQA Diamond, es adecuado para responder preguntas de nivel experto en dominios científicos.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados y generar respuestas textuales.
- Atención al cliente automatizada: la ventana de contexto (no disponible en la ficha) y el modo de razonamiento permiten gestionar conversaciones multi-turno con historial extenso.
- Despliegue en infraestructura con memoria limitada: la reducción del 44,5% en disco frente a BF16 facilita servir el modelo en nodos con menos VRAM, usando vLLM con caché KV en NVFP4.
- Evaluación y benchmarking interno: al conservar el 99,91% de recuperación media, sirve como sustituto del modelo BF16 en entornos de test con menor coste de almacenamiento.

## Benchmarks y rendimiento

| Categoría | Benchmark | Qwen4-35B-A3B (BF16) | MXFP4xFP8 | Recuperación |
|---|---|---|---|---|
| Razonamiento | GPQA Diamond (0-shot, 198 preguntas) | 83,84% | 82,83% | 98,80% |
| Conocimiento | MMLU (5-shot CoT, 14.015 preguntas) | 90,47% | 90,11% | 99,60% |
| Código | SWE-bench Verified (500 casos) | 374/500 (74,8%) | 379/500 (75,8%) | 101,34% |

La media no ponderada de las tres ratios de recuperación es del 99,91%. En cuanto al uso de tokens generados, la media en GPQA pasa de 6.171,4 a 6.003,5 y en SWE-bench de 40.351,8 a 37.623,9; el P95 se mantiene en 32.768,0 para GPQA y sube ligeramente a 83.655,0 en SWE-bench. La model card incluye además un gráfico cualitativo de throughput frente a latencia media (SPEED-Bench) para concurrencias de 1 a 64, sin valores numéricos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 63,1 GB en disco; con overhead de activaciones y caché KV, se recomienda al menos 80 GB de VRAM para servir en una sola GPU.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para despliegue en una sola tarjeta; configuraciones multi-GPU con tensor parallelism para mayor concurrencia.
- Cabe en GPU consumer: no de forma holgada; una RTX 4090 (24 GB) no es suficiente para el checkpoint completo sin cuantización adicional u offloading.
- Opciones de despliegue: vLLM con los flags de la receta Qwen4 (trust-remote-code, prefix caching, kv-cache-dtype nvfp4, attention-config.indexer_kv_dtype fp8, tool-call-parser qwen4, reasoning-parser qwen4, speculative-config con método mtp y 3 tokens especulativos). También es compatible con transformers y compressed-tensors.
- Latencia y throughput: la model card incluye un gráfico cualitativo de throughput frente a latencia para concurrencias de 1 a 64, pero no se proporcionan cifras numéricas concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RedHatAI/Qwen4-35B-A3B-MXFP4xFP8 | ~56,8 mil millones | no disponible | apache-2.0 | safetensors (MXFP4/FP8) | Cuantizado, 63,1 GB, recuperación 99,91% |
| Qwen/Qwen4-35B-A3B (BF16) | ~56,8 mil millones | no disponible | apache-2.0 | safetensors (BF16) | Modelo base, 113,7 GB |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización MXFP4/FP8 introduce una pérdida de precisión pequeña pero medible: la recuperación media es del 99,91%, con GPQA Diamond al 98,80%.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamaño; no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe homogéneo.
- Longitud de contexto: no disponible, lo que limita la planificación de cargas con historiales largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de las dependencias (vLLM, llm-compressor, compressed-tensors).
- Requiere trust-remote-code y flags específicos de vLLM; el despliegue con otras herramientas puede no reproducir el rendimiento reportado.
- El uso de decodificación especulativa MTP y caché KV en NVFP4 son ajustes de serving que deben validarse en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-MXFP4xFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de serving vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
