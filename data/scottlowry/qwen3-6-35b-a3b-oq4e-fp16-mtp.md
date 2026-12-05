# scottlowry/Qwen3.6-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen3.6-35B-A3B-oQ4e-fp16-mtp es una cuantización mixta del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario scottlowry. El modelo base pertenece a la familia Qwen y emplea una arquitectura de mezcla de expertos (MoE) con 35.951.822.704 parámetros totales, de los cuales solo una fracción se activa por token (el sufijo A3B sugiere aproximadamente 3.000 millones de parámetros activos, aunque el dato exacto no está confirmado en la información disponible). Esta versión concreta redistribuye la precisión de los pesos para reducir el espacio en disco y en memoria manteniendo una calidad cercana al modelo original.

La relevancia de esta ficha radica en que se trata de una cuantización optimizada para MLX, el framework de Apple para ejecución en silicio propio (chips M-series). El checkpoint ocupa 23,0 GB en el repositorio, con un promedio efectivo de 5,124 bits por peso, lo que lo hace viable en equipos con memoria unificada de 32 GB o superior. Incluye además una cabeza MTP (multi-token prediction), una innovación orientada a acelerar la decodificación especulativa.

La cuantización se realizó con oQ (oMLX v0.7.4.dev1), una herramienta de cuantización de precisión mixta que asigna distintos anchos de bit según la sensibilidad de cada tensor. El resultado es un checkpoint híbrido: el 91,8% de los pesos en 4 bits afines con grupo 64, un 6,5% en 8 bits con grupo 64 y pequeños bloques en FP16 y FP32 (principalmente la torre de visión y componentes críticos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun tag qwen3_5_moe; incluye vision y cabeza MTP |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32; promedio 5,124 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos. El checkpoint cuantizado conserva tres componentes diferenciados: el modelo de lenguaje (34.661B parámetros lógicos, 19,313 GiB), la torre de visión (0.447B, 1.664 GiB en FP32) y una cabeza MTP (0.845B, 0.468 GiB). La presencia de visión y MTP indica que el modelo base es multimodal y soporta predicción multi-token, una técnica que permite proponer varios tokens por paso y validarlos en paralelo para acelerar la generación.

La cuantización de precisión mixta asigna 4 bits con grupo 64 a la gran mayoría de los pesos del lenguaje (33.018B, 91,8%), mientras que reserva 8 bits para 2.328B de parámetros (6,5%) y mantiene en FP32 los 0.447B de la torre de visión. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla la innovación MTP más allá de su existencia como componente separado.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de la familia Qwen3.6, orientado a tareas de lenguaje general.
- Procesamiento de visión: incluye una torre de visión de 0.447B parámetros en FP32, lo que habilita entrada de imágenes.
- Predicción multi-token (MTP): la cabeza dedicada permite decodificación especulativa y generación acelerada.
- Mezcla de expertos: activa solo una fracción de los 35.952B parámetros por token, reduciendo el coste computacional por paso.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el formato MLX y el tamaño de 23,0 GB permiten ejecutar el modelo en equipos con memoria unificada de 32 GB o más, sin GPU dedicada, usando el framework MLX de Apple.
- Prototipado de asistentes multimodales: la torre de visión integrada permite construir demos de descripción de imágenes, OCR o respuesta a preguntas visuales en entornos de desarrollo sobre macOS.
- Decodificación acelerada en producción: la cabeza MTP posibilita decodificación especulativa, útil en aplicaciones interactivas donde la latencia por token es crítica.
- Investigación en cuantización: el checkpoint sirve como referencia para estudiar el impacto de la precisión mixta (4/8/16/32 bits) en la calidad de un MoE de 35B.
- Generación de texto de larga duración: un MoE con 35B totales y ~3B activos ofrece un equilibrio entre calidad y coste, adecuado para resúmenes, redacción técnica y análisis de documentos.
- Evaluación comparativa de frameworks: permite contrastar MLX frente a otras rutas de despliegue (llama.cpp, vLLM) sobre el mismo modelo base.
- Fine-tuning ligero sobre el checkpoint cuantizado: aunque limitado por la cuantización, puede servir para adaptaciones de bajo rango en tareas específicas sobre hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 21,445 GiB de almacenamiento de pesos; se recomienda un mínimo de 32 GB de memoria unificada para dejar margen a la caché KV y al contexto.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está pensado para chips Apple M-series (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max).
- ¿Cabe en GPU consumer? No en el sentido tradicional (NVIDIA/AMD); requiere Apple Silicon con memoria unificada suficiente. En GPUs dedicadas de 24 GB no cabría sin cuantización adicional.
- Opciones de despliegue: MLX (librería nativa del checkpoint), mlx-lm para inferencia, oMLX como herramienta de cuantización. No se garantiza compatibilidad directa con llama.cpp, Ollama, vLLM o TGI, que no soportan el formato MLX de forma nativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ4e-fp16-mtp (este) | 35,95B totales, ~3B activos (sugerido) | no disponible | MLX safetensors | no disponible | Hugging Face, 110 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales | no disponible | safetensors | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | 35,95B totales | no disponible | GGUF, MLX, etc. | segun autor | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; antes de un uso comercial debe verificarse la licencia del modelo base Qwen/Qwen3.6-35B-A3B.
- La cuantización a 4 bits en el 91,8% de los pesos puede degradar la calidad frente al modelo base en tareas sensibles a la precisión numérica (matemáticas, código, razonamiento profundo).
- El checkpoint está atado al ecosistema MLX; no es portable directamente a GPUs NVIDIA/AMD ni a frameworks como vLLM o TGI sin conversión.
- Riesgo de alucinación inherente a los LLM; no se han publicado evaluaciones de fidelidad para esta cuantización concreta.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe uniforme.
- El autor indica que el modelo fue recuantizado el 2026-11-11 con oMLX v0.7.4.dev1; copias anteriores deben descargarse de nuevo.
- Solo 110 descargas y 0 likes: baja validación comunitaria, lo que reduce la confianza en la reproducibilidad de resultados.
- La cabeza MTP y la torre de visión añaden complejidad; su integración con herramientas de terceros puede no estar soportada.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Qwen3.6-35B-A3B-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
