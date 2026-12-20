# skudzinau/Mistral-5-Nano-Concise-8bit

## Resumen

Mistral-5-Nano-Concise-8bit es una conversión a MLX del modelo detectivevoke/Mistral-5-Nano-Concise, un fine-tune de NemoChonk-Nano-95B-A7B-Preview (Mistral) orientado a reducir la longitud del razonamiento sin perder precisión. Lo publica el usuario skudzinau y está pensado para ejecutarse con mlx-serve, el servidor MLX nativo para Apple Silicon. El pack ocupa 56,9 GB en disco e incluye texto, visión, tool calling, modo de razonamiento y la cabeza MTP nativa del checkpoint.

Arquitectura MoE de 512 expertos enrutados con top-10, con los expertos conservados en su formato MXFP4 original y el resto del tronco cuantizado a 8 bits afín (grupo 64). El modelo base es un fine-tune DPO on-policy en dos rondas que reduce un 69 % los tokens en HumanEval, un 44 % en GSM8K y un 58 % en llamadas a herramientas, manteniéndose a pocos puntos de la precisión original.

Es relevante porque demuestra una cuantización híbrida que preserva los bytes nativos de los expertos MoE mientras reduce el resto a 8 bits, habilitando inferencia local en Macs de gama alta con soporte de visión y decodificación especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (512 expertos enrutados, top-10) con torre de visión y cabeza MTP |
| Parametros totales | 95B (según nomenclatura del modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 7B (según nomenclatura A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), 8-bit afín grupo 64 (resto), bf16/f32 (router, norms, convs) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX (repo de 56,9 GB) |

## Arquitectura y entrenamiento

El modelo es una variante MoE de Mistral con 512 expertos enrutados y top-10 por token, derivada de NemoChonk-Nano-95B-A7B-Preview. El fine-tune Concise se realizó mediante DPO on-policy en dos rondas sobre el modelo base, con el objetivo de acortar las cadenas de razonamiento manteniendo la precisión. La conversión a MLX conserva los expertos enrutados (incluidos los de la capa MTP) en sus bytes MXFP4 originales sin recuantizar, mientras que las proyecciones restantes, embeddings, LM head, torre de visión y adaptador se cuantizan a 8 bits afín con grupo 64; router, indexer, norms, convoluciones, factores de decaimiento y residuales permanecen en bf16/f32.

La cabeza MTP (multi-token prediction) de profundidad 3 del checkpoint se sirve nativamente, lo que habilita decodificación especulativa. El pipeline es image-text-to-text, con torre de visión y adaptador incluidos en el pack.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort`.
- Comprensión de imágenes (pipeline image-text-to-text con torre de visión).
- Tool calling y function calling, con una reducción del 58 % en tokens de llamadas a herramientas según el modelo fuente.
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa mediante la cabeza MTP nativa de profundidad 3.
- Generación de código y matemáticas con cadenas de razonamiento más concisas (reducciones del 69 % en HumanEval y 44 % en GSM8K en tokens).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de razonamiento local en Mac: el modelo se ejecuta con mlx-serve en Apple Silicon con 96 GB o más de memoria, sirviendo una API compatible con OpenAI y Anthropic en localhost para integrarse en clientes existentes.
- Atención al cliente con imágenes: al soportar image-text-to-text, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos escaneados.
- Agentes con tool calling: la reducción del 58 % en tokens de llamadas a herramientas abarata los bucles agente-herramienta en producción.
- Generación de código asistida: el modo conciso reduce un 69 % los tokens en HumanEval, útil para autocompletado y revisión de código con menor coste por petición.
- Razonamiento matemático en pipelines de análisis: la reducción del 44 % en tokens en GSM8K permite resolver problemas con menos latencia y menos consumo de contexto.
- Decodificación especulativa en servidor: la cabeza MTP nativa acelera la generación en mlx-serve sin necesidad de un modelo draft separado.
- Evaluación de cuantizaciones híbridas: como referencia para estudiar el impacto de preservar expertos MXFP4 con tronco en 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo card cita reducciones de tokens del modelo fuente: 69 % en HumanEval, 44 % en GSM8K y 58 % en llamadas a herramientas, manteniéndose a pocos puntos de la precisión original, pero no se incluyen cifras absolutas de precisión en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: el pack ocupa 56,9 GB en disco; se recomienda un Mac con 96 GB de memoria o más.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada de 96 GB o superior (no se especifican modelos concretos).
- GPU consumer: no disponible; el formato MLX está orientado a Apple Silicon.
- Despliegue: mlx-serve (MLX-Serve.app o CLI `mlx-serve --model ...`), con API compatible OpenAI/Anthropic en `http://localhost:11234`.
- Latencia y throughput: no disponibles.
- Muestreo recomendado: temperature 1.0, top_p 1.0, min_p 0.005; el razonamiento se devuelve en `message.reasoning`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-Concise-8bit (este) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | MLX, 56,9 GB |
| detectivevoke/Mistral-5-Nano-Concise (fuente) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | Hugging Face (mistralai) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modo conciso reduce tokens de razonamiento, lo que puede afectar a tareas que requieren cadenas largas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Licencia: mistral-5-ecosystem-open-weight-license; revisar términos antes de uso comercial. Atribución: 2026 - Mistral.
- Restricción de plataforma: el formato MLX está orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin reconversión.
- Requisito de memoria elevado: 56,9 GB en disco y recomendación de 96 GB de memoria unificada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/skudzinau/Mistral-5-Nano-Concise-8bit
- Modelo fuente: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Resultados del modelo fuente: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise#results
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- mlx-serve: https://mlxserve.com
- GitHub de mlx-serve: https://github.com/ddalcu/mlx-serve
- Descarga MLX-Serve.app: https://github.com/ddalcu/mlx-serve/releases/latest/download/MLX-Serve.dmg
