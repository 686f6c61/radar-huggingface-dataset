# Shokou1/Twinkling-Qwen4-35B-A3B-PLE

## Resumen

Twinkling-Qwen4-35B-A3B-PLE es un artefacto auxiliar del proyecto Twinkling de Yian Wang, no un modelo completo. Se trata del repositorio que distribuye exclusivamente la tabla de búsqueda (lookup table) de n-gramas que el backbone Twinkling-Qwen4-35B-A3B consulta durante la inferencia. El backbone, publicado por separado, es el que ejecuta el cómputo de la red neuronal; esta tabla solo aporta representaciones de pares y triples de tokens cercanos.

El tensor contenido, `per_layer_token_embd.weight`, suma 20.480.458.752 parámetros y está cuantizado en Q5_0, ocupando 14.080.315.552 bytes. Procede del modelo base Qwen/Qwen4-35B-A3B y es byte-idéntico al tensor incluido en la receta Q4_K_M original. La licencia es Apache 2.0 y el formato es GGUF para llama.cpp.

Su relevancia es operativa: separar la tabla del backbone permite verificar, almacenar y reutilizar ambos ficheros de forma independiente. Sin descargar este repositorio junto al backbone en el mismo directorio, la inferencia con la bandera `--ple` no puede completarse. No debe confundirse con un modelo autónomo ni evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tabla de embeddings n-grama (tensor `per_layer_token_embd.weight`) para backbone Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 (solo el tensor de la tabla) |
| Parametros activos | no disponible (el backbone es MoE segun su nombre A3B, pero este repo no lo detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (tensor); receta global Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene una red neuronal entrenada de forma autónoma, sino una tabla de búsqueda que el backbone Qwen4-35B-A3B consulta para obtener representaciones de pares y triples de tokens cercanos. El backbone realiza el cómputo neuronal; la tabla actúa como memoria de n-gramas consultada por capa (`per_layer_token_embd`). El paper asociado, "Twinkling Runs Four Layers Twice for Selected Tokens and Writes History Once", describe el mecanismo de relectura selectiva de capas y escritura única de historial.

El tensor está cuantizado en Q5_0 y su carga útil es byte-idéntica a la del tensor presente en el modelo Q4_K_M original. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO para esta tabla en la información proporcionada.

## Capacidades

- No es un modelo generativo autónomo: no produce texto por sí mismo.
- Aporta la tabla de n-gramas necesaria para que el backbone Twinkling-Qwen4-35B-A3B ejecute inferencia con la bandera `--ple`.
- Habilita el mecanismo de consulta de representaciones de pares y triples de tokens del proyecto Twinkling.
- Verificable de forma independiente mediante SHA-256 (`dd79a408...a854b6`).
- Reutilizable y almacenable por separado del backbone.
- Compatible con llama.cpp (formato GGUF).
- Capacidades de generación, razonamiento, código, visión, tool calling o multilingüismo: no disponibles en este repositorio (dependen del backbone).

## Casos de uso

- Despliegue del backbone Twinkling-Qwen4-35B-A3B: descargar este repositorio junto al backbone en el mismo directorio para que la inferencia con `--ple` funcione.
- Verificación de integridad en pipelines de CI: comprobar el SHA-256 del tensor antes de empaquetar el modelo en una imagen de contenedor.
- Distribución en espejo: replicar la tabla en un registro interno sin duplicar el backbone, reduciendo el ancho de banda de sincronización.
- Caché compartida: almacenar la tabla una sola vez y reutilizarla entre distintas versiones del backbone que compartan el mismo tensor.
- Auditoría de cuantización: inspeccionar la asignación Q5_0 frente a la receta global Q4_K_M para validar la política de cuantización del proyecto.
- Reproducción de resultados: fijar la versión exacta del tensor (commit `9d9de3c`) para garantizar reproducibilidad en experimentos con el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el tensor ocupa 14,1 GB en disco en Q5_0; en inferencia debe residir en memoria junto al backbone, por lo que el requisito total depende del backbone Twinkling-Qwen4-35B-A3B (no disponible aquí).
- GPU recomendadas: no disponibles para este artefacto aislado; el backbone es el que determina los requisitos.
- GPU de consumo: 14,1 GB de tabla más el backbone excede con toda probabilidad GPUs de 24 GB si el backbone se carga en precisión completa; no disponible confirmación.
- Opciones de despliegue: llama.cpp (formato GGUF, bandera `--ple`); vLLM, Ollama y TGI no documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Twinkling-Qwen4-35B-A3B-PLE (este repo) | 20,48 B (solo tabla) | no disponible | apache-2.0 | GGUF | Artefacto auxiliar, no modelo autónomo |
| Twinkling-Qwen4-35B-A3B (backbone) | no disponible | no disponible | apache-2.0 | GGUF | Modelo principal del proyecto |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | safetensors | Modelo original del que deriva |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a disponibilidad y formato.

## Limitaciones y advertencias

- No es un modelo utilizable de forma independiente: sin el backbone no genera salida alguna.
- El nombre del repositorio sugiere 35B, pero el tensor real suma 20,48 B; no confundir el tamaño de la tabla con el del modelo completo.
- El número de parámetros reportado en safetensors corresponde solo al tensor de la tabla, no al backbone.
- Idiomas soportados no documentados en este repositorio.
- Riesgo de alucinación, sesgos y limitaciones de contexto: no evaluables aquí; dependen del backbone.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el backbone y el modelo base pueden tener condiciones propias que deben verificarse.
- La fecha de creación del repositorio (2026-12-04) y el modelo base Qwen4 deben tratarse con cautela: verificar disponibilidad real antes de integrar en producción.
- Solo 145 descargas y 0 likes: proyecto de nicho, sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B-PLE
- Paper: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B/blob/main/paper/twinkling.pdf
- Backbone y runtime: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B
- Checkpoint original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF combinado (commit fijado): https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B/tree/9d9de3cca801159499ab0c40c6850d39e66b1d10/ggml-org-Q4_K_M
