# tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1

## Resumen

Moon-Beam 2 8B-A1B es un modelo de lenguaje de tipo Mixture-of-Experts con bucle (looped MoE) desarrollado por tablinum. La innovación central consiste en que las capas 12 a 19 de la red se ejecutan dos veces por token, de modo que cada token recibe más cómputo secuencial sin incrementar el número de pesos. El modelo continúa la estela de Moon-Beam-8B-A1B (8B totales, ~1B activos, construido sobre inclusionAI/Ling-3.0-tiny) y se publica como research preview con pesos, código de bucle, telemetría de routing y resultados negativos incluidos.

Esta ficha corresponde concretamente al Preview Checkpoint 1 en formato GGUF: el resultado de la etapa 1 del entrenamiento completo de los 8B parámetros con el bucle activo, tras 2.278 pasos (~300M tokens) y con una ventana de contexto de 131K tokens, liberado antes de la etapa de contexto largo. Los archivos GGUF publicados ejecutan el checkpoint en modo de una sola pasada (bucle desactivado) en llama.cpp estándar; el modo con bucle de dos pasadas requiere un runtime nativo específico que se distribuye con el Preview.

La relevancia del modelo reside en su propuesta arquitectónica: atención híbrida con solo 6 de 24 capas de MLA (con caché creciente) y 18 capas de Kimi Delta Attention con estado de tamaño fijo, lo que permite apuntar a contextos de hasta 3M tokens con un consumo de KV cache q4 de unos 8 GB más ~5 GB de pesos Q4, es decir, un objetivo de 3M de contexto en una única GPU de 16 GB. El Checkpoint 1 es, no obstante, un artefacto intermedio de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bucle (looped MoE); capas 12-19 ejecutadas dos veces por token; atención híbrida (6 capas MLA + 18 capas Kimi Delta Attention) |
| Parametros totales | 7.893.392.800 (~8B) |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | 131.072 tokens (131K) en este checkpoint; objetivo de 3M en la etapa de contexto largo (Checkpoint 2) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS (GGUF); mxfp4 mencionado en tags |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 39,9 GB); safetensors en el modelo base |

## Arquitectura y entrenamiento

Moon-Beam 2 es un MoE con bucle: las capas 12 a 19 del network se ejecutan dos veces por token, aportando cómputo secuencial adicional sin añadir parámetros. La atención es híbrida: solo 6 de las 24 capas (más sus dos pasadas en bucle) son MLA con caché creciente, mientras que las 18 restantes son Kimi Delta Attention (KDA) con estado de tamaño fijo, lo que hace viable el objetivo de contexto largo. El modelo base es inclusionAI/Ling-3.0-tiny y hereda la línea de Moon-Beam-8B-A1B.

El Preview Checkpoint 1 corresponde a la etapa 1 del entrenamiento de pesos completos con el bucle activo: 2.278 pasos y aproximadamente 300M tokens, antes de la etapa de contexto largo (YaRN ×24, entrenamiento a 384K con paralelismo de contexto en 4 GPU sobre libros, papers, recuperación multi-aguja y sesiones multi-turno largas). La model card documenta una revisión independiente en tres partes (código, datos, método) que corrigió la medición: tras entrenar también la ruta de una sola pasada, la diferencia de NLL entre bucle activado y desactivado cayó de 0,02-0,036 a 0,001-0,005 nats. Las ablaciones muestran que el adaptador de reentrada aprende a sumar un vector casi constante (norma ≈ 46) a cada token que entra en la segunda pasada, canalizando ~82% de los tokens de la pasada 2 hacia un único experto por capa con bucle, y que bloquear ese experto no tiene coste medible.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y trazas de razonamiento (el modelo se evaluó sobre OpenR1).
- Matemáticas (evaluado sobre FineMath).
- Generación de código (evaluado sobre MBPP, sin ser fuente de entrenamiento).
- Razonamiento multi-paso mediante el bucle de dos pasadas sobre las capas centrales.
- Capacidad multilingüe limitada: evaluado en de/fr/es/zh sin ser fuente de entrenamiento, pero el idioma declarado es solo inglés.
- Contexto largo: 131K tokens en este checkpoint; la arquitectura está diseñada para escalar a 3M.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas looped MoE: el checkpoint permite reproducir las ablaciones de la model card (bucle on/off, adaptador de reentrada, routers de pasada 2) sobre pesos reales de 8B.
- Procesamiento de documentos largos en inglés: con 131K tokens de contexto puede ingerir informes, papers o expedientes completos en una sola pasada, aunque sin garantías de calidad de producción al ser un checkpoint intermedio.
- Evaluación de eficiencia de atención híbrida: útil para medir el ahorro de KV cache de KDA frente a MLA en cargas de contexto largo.
- Generación de código asistida en pipelines de investigación: el modelo muestra mejora del 21,2% en perplejidad sobre MBPP respecto a Moon-Beam 1, lo que lo hace adecuado para experimentos de generación de código, no para producción.
- Fine-tuning y destilación: al ser MIT y de 8B totales con ~1B activos, sirve como base económica para experimentos de ajuste con requisitos de VRAM moderados.
- Estudio de routing en MoE: la telemetría publicada y la concentración de tokens en un único experto en la pasada 2 ofrecen un caso de estudio para investigar colapso de expertos.
- Benchmarking de runtimes: comparar el modo de una pasada en llama.cpp estándar frente al runtime nativo con bucle para medir el coste real del cómputo secuencial extra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona NLL de desarrollo sobre conjuntos limpios (paso 1.611), comparado con Moon-Beam 1:

| Conjunto de desarrollo (filas limpias) | Moon-Beam 1 | Preview, bucle on | Preview, bucle off | Perplejidad vs Moon-Beam 1 (bucle on) |
|---|---:|---:|---:|---:|
| Chat (smoltalk test) | 0,833 | 0,698 | 0,701 | −12,6% |
| Web general (FineWeb-Edu) | 2,422 | 2,293 | 2,298 | −12,1% |
| Matemáticas (FineMath) | 1,463 | 1,337 | 1,340 | −11,9% |
| Trazas de razonamiento (OpenR1) | 0,451 | 0,345 | 0,347 | −10,0% |
| Código (MBPP, no fuente de entrenamiento) | 1,504 | 1,265 | 1,254 | −21,2% |
| Multilingüe de/fr/es/zh (no fuente) | 2,987 | 2,890 | 2,888 | −9,2% |
| Chat humano (no_robots, no fuente) | 1,971 | 1,899 | 1,900 | −6,9% |

Ablaciones de la pasada 2 (cambio en NLL con bucle on; chat / web / razonamiento): eliminar el adaptador de reentrada empeora +0,051 / +0,059 / +0,020 (peor que no hacer bucle); eliminar el embedding de la pasada 2, la reinyección de entrada, los routers separados de la pasada 2 o el experto más cargado de la pasada 2 produce cambios ≤ +0,001.

## Requisitos de hardware

- VRAM estimada: los pesos Q4 rondan los 5 GB; el KV cache q4 a 3M tokens se estima en ~8 GB, lo que da un objetivo de ~13 GB para contexto máximo en una GPU de 16 GB.
- En este checkpoint con 131K de contexto el consumo es muy inferior; una GPU consumer de 16 GB (RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080) debería acomodar las cuantizaciones Q4_K_M e IQ4_XS.
- GPU recomendadas para el modo con bucle nativo y contexto largo: A100 40/80GB, H100, o GPUs de 24 GB (RTX 3090/4090) para contextos intermedios.
- Despliegue: llama.cpp (modo de una sola pasada con estos GGUF), Ollama y endpoints compatibles (tag endpoints_compatible); el modo con bucle requiere el runtime nativo looped llama.cpp que se distribuye con el Preview.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Moon-Beam 2 8B-A1B (este) | ~8B | ~1B | 131K (objetivo 3M) | MIT | Looped MoE, atención híbrida MLA+KDA, checkpoint de investigación |
| Moon-Beam 8B-A1B | ~8B | ~1B | no disponible | no disponible | Predecesor directo; base inclusionAI/Ling-3.0-tiny |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | Modelo base sobre el que se construye Moon-Beam |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (etapa 1), no un modelo final: la evaluación del Checkpoint 2 está en curso y el Release está planificado.
- Los GGUF publicados ejecutan solo el modo de una pasada (bucle desactivado); el beneficio del bucle no está disponible en llama.cpp estándar.
- La ganancia real del bucle en modelado de lenguaje es pequeña una vez medida de forma justa (0,001-0,005 nats de NLL).
- El modelo declara únicamente inglés; el rendimiento multilingüe es limitado y no fue entrenado en esos idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un checkpoint temprano, es esperable un comportamiento inestable en producción.
- Las métricas publicadas son NLL y perplejidad de desarrollo, no accuracy en tareas; no hay MMLU, HumanEval ni GSM8K.
- El objetivo de 3M de contexto no está verificado en este checkpoint y la propia model card indica que no se reclamará hasta medirlo con resultados estilo RULER.
- Licencia MIT: permite uso comercial, pero el estado de preview y la falta de evaluación de seguridad desaconsejan su despliegue en producción.
- El tag mxfp4 y la mención a cuantización no implican que todas las variantes estén disponibles en este repo.

## Enlaces

- Repositorio Hugging Face de este checkpoint: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Modelo base (Research Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research-Preview
- Preview Checkpoint 2 (contexto largo): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-2
- Modelo predecesor Moon-Beam-8B-A1B: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Modelo base original inclusionAI/Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
