# SourceHat-Labs/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una conversión cuantizada del checkpoint post-entrenado Qwen4-35B-A3B, publicada por SourceHat-Labs. Se trata de una cuantización EXL3 calibrada de 4 bits por peso (bpw) destinada al motor de inferencia ExLlamaV3, que reduce el peso del modelo original para que pueda ejecutarse en hardware con 32 GiB de memoria. La conversión no introduce entrenamiento adicional ni modifica el comportamiento del modelo base: únicamente altera la precisión de determinados tensores.

El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4, con 32.742.714.003 parámetros totales almacenados en safetensors y una configuración nativa de contexto de 1.048.576 tokens. La release mantiene sin cambios la configuración de RoPE y el contexto nativo, y conserva en precisión original los tensores no expertos (atención, cabeza de salida), la tabla Engram en BF16, y los pesos de visión y MTP.

La relevancia de esta ficha reside en que permite desplegar un MoE de gran tamaño con contexto de un millón de tokens en una GPU de 32 GiB, a costa de una pérdida de calidad no cuantificada por el autor. Es una opción orientada a desarrolladores que ya trabajan con ExLlamaV3 y necesitan maximizar la longitud de contexto por VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia Qwen4 |
| Parametros totales | 32.742.714.003 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuración nativa); release orientada a 262.144 tokens por petición de texto |
| Tipos de cuantizacion | EXL3, 4.0 bpw en expertos enrutados (4.039 bpw almacenados); resto de tensores de texto en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 archivos, 65.501.756.584 bytes) para ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts. La conversión EXL3 afecta únicamente a los expertos enrutados: los 256 expertos de cada una de las 40 capas objetivo se almacenan a 4.0 bpw antes de escalas (4.039 bpw almacenados). El resto de tensores de texto —atención, cabeza de salida y demás pesos no expertos— conserva la precisión del checkpoint original. La tabla Engram se mantiene en BF16 y puede leerse desde NVMe bajo demanda mediante un loader compatible. Los pesos de visión y MTP también se conservan en precisión original.

No se aplicó entrenamiento adicional ni edición de comportamiento durante la conversión. La calibración EXL3 se realizó sobre el checkpoint post-entrenado original (commit 849378c8db0d4537b7c6731738147378729d8920). La configuración nativa de 1.048.576 tokens y el RoPE no se modificaron. El autor no documenta el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; esa información correspondería a la model card upstream de Qwen, no incluida en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Razonamiento de múltiples pasos y agentes, heredado del modelo base Qwen4 (no verificado en esta release).
- Procesamiento de visión: los pesos de visión se conservan en precisión original, por lo que el modelo base es multimodal; la release no documenta el pipeline de visión.
- Soporte de contexto largo: hasta 262.144 tokens en una sola petición de texto según la configuración de la release, con contexto nativo de 1.048.576 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en esta release; depende del modelo base.
- Modo thinking: no documentado en esta release.

## Casos de uso

- Análisis de repositorios completos: con 262.144 tokens por petición, el modelo puede ingerir bases de código medianas o documentación técnica extensa en una sola pasada, útil para auditorías de seguridad o generación de resúmenes arquitectónicos.
- Procesamiento de contratos y expedientes legales: la ventana de contexto permite cargar múltiples documentos relacionados y realizar preguntas cruzadas sin trocear el material, reduciendo pérdidas de contexto entre fragmentos.
- Asistentes de investigación sobre corpus científicos: ingesta de decenas de papers en una única petición para extracción de metodologías, comparación de resultados y detección de contradicciones.
- Despliegue en una única GPU de 32 GiB: la cuantización a 4 bpw permite servir un MoE de 32.700 millones de parámetros en hardware de gama profesional (A100 40 GB, L40S, RTX 6000 Ada) sin necesidad de paralelismo de tensor.
- Generación de código en pipelines internos: integrable en flujos de CI/CD para revisión de parches o generación de tests, siempre que se valide el soporte de tool calling del modelo base.
- Chat de atención al cliente con historial largo: conversaciones multi-turno con memoria de contexto amplia, adecuado para soporte técnico donde el historial completo debe permanecer accesible.
- Extracción de información de documentos multimodales: al conservar los pesos de visión en precisión original, el modelo base puede procesar imágenes y texto combinados, útil para digitalización de formularios o facturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el ajuste de memoria, la longitud de contexto y la calidad no fueron evaluados para esta release.

## Requisitos de hardware

- VRAM estimada: la release está diseñada para encajar en 32 GiB, con 262.144 tokens totales en una petición de texto y caché Q8 entera.
- GPU recomendadas: A100 40 GB, L40S 48 GB, RTX 6000 Ada 48 GB, RTX 5090 32 GB (si ExLlamaV3 la soporta).
- GPU de consumo: cabe en GPUs con 32 GiB o más; en tarjetas de 24 GiB (RTX 4090, 3090) no encajaría a esta cuantización sin reducir contexto o usar streaming desde NVMe.
- Almacenamiento: 65,5 GB de pesos en safetensors; se recomienda SSD NVMe para el streaming de la tabla Engram.
- Opciones de despliegue: exclusivamente ExLlamaV3 (librería declarada); no compatible con vLLM, llama.cpp, Ollama ni TGI en el formato publicado.
- Latencia y throughput: no disponibles; el autor no los ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.0bpw (esta ficha) | 32,7 B | 262.144 por petición (1.048.576 nativo) | EXL3 4 bpw | Apache 2.0 | ExLlamaV3 |
| Qwen4-35B-A3B (original) | 32,7 B | 1.048.576 | BF16 | Apache 2.0 | Transformers, vLLM, TGI |
| Qwen4-35B-A3B-EXL3-5.0bpw (hermano) | 32,7 B | 262.144 por petición | EXL3 5 bpw | Apache 2.0 | ExLlamaV3 |

La comparativa con otros MoE de tamaño similar (por ejemplo, variantes de la familia Mixtral o DeepSeek) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La calidad tras la cuantización a 4 bpw no ha sido evaluada por el autor; puede degradarse respecto al checkpoint BF16, especialmente en tareas de razonamiento matemático o código.
- El ajuste de memoria y la longitud de contexto real alcanzable no han sido benchmarkeados; los 262.144 tokens son un objetivo de diseño, no una cifra verificada.
- Dependencia exclusiva de ExLlamaV3: no hay pesos GGUF ni compatibilidad con otros motores, lo que limita el despliegue en stacks estándar.
- La tabla Engram en BF16 requiere un loader con streaming desde NVMe; sin él, el modelo no cargará correctamente.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos: no documentados en la información disponible; heredados del modelo base Qwen4.
- Idiomas soportados: no disponibles; verificar en la model card upstream antes de uso multilingüe en producción.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original de Qwen4-35B-A3B por condiciones adicionales de atribución.
- El repositorio tiene solo 214 descargas y 1 like, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream fijado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Release hermana 5.0 bpw: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-5.0bpw
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-4.0bpw/blob/main/LICENSE
