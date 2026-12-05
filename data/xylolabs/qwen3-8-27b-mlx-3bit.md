# Xylolabs/Qwen3.8-27B-MLX-3bit

## Resumen

Qwen3.8-27B-MLX-3bit es una conversión cuantizada a 3 bits del modelo Qwen/Qwen3.8-27B de Alibaba Qwen, publicada por Xylolabs para su uso con la librería MLX de Apple en hardware Apple Silicon. El modelo base es un transformer denso de 27 mil millones de parámetros (26.895.993.856 parámetros reales según safetensors) de tipo vision-language nativo, con control flexible de modo thinking y orientado a tareas agénticas de largo horizonte, codificación y trabajo profesional. Esta versión MLX es solo texto: omite la torre de visión y la capa MTP del modelo original.

La relevancia de esta ficha concreta está en la cuantización: se trata de un build calibrado a 3,99 bits por peso (por debajo de 4,5 bpw) que ocupa 13,401 GB en disco, pensado para Macs con memoria unificada limitada (24 GB). Según la model card, conserva el 85,7% de la calidad del BF16 de referencia en una prueba de 7 preguntas (6/7 aciertos) y reduce a la mitad la divergencia KL sobre WikiText-2 frente al 3-bit estándar de `mlx-lm`. Es, por tanto, una opción de compromiso para inferencia local en Apple Silicon cuando la memoria es el factor limitante.

El modelo se distribuye bajo licencia Apache 2.0 y requiere `mlx-lm==0.32.2`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8, fundamento arquitectónico de Qwen3.5); incluye capas de atención lineal (`linear_attn`) y atención estándar (`self_attn`) |
| Parametros totales | 26.895.993.856 (26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K en esta build de 3 bits según la guía de hardware del autor (hasta 256K en la build de 8 bits con 64-512 GB) |
| Tipos de cuantizacion | 3-bit afín con `group_size=64` y escalas/sesgos en float16; clases de tensor mixtas: 8-bit (`embed_tokens`, `lm_head`), 6-bit (`self_attn.v_proj` en 16 capas, `linear_attn.in_proj_a`/`in_proj_b` en 48 capas), 3-bit (resto de proyecciones); normas en float16, `A_log` en bfloat16; 3,99 bpw efectivos |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el modelo base Qwen es multilingüe, pero no se especifica lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; no incluye GGUF en este repo (existe un repo GGUF separado del mismo autor) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso construido sobre la base arquitectónica de Qwen3.5, con una combinación de capas de atención estándar (`self_attn`) y capas de atención lineal (`linear_attn`), según se deduce de la tabla de clases de tensor de la cuantización (16 capas con `v_proj` y 48 capas con `in_proj_a`/`in_proj_b`). El modelo original es vision-language nativo (entiende imágenes y vídeos) e incluye una capa MTP (multi-token prediction), además de control flexible de modo thinking. Esta conversión MLX omite tanto la torre de visión como la capa MTP, por lo que el artefacto es estrictamente de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La model card del build cuantizado sí detalla el proceso de cuantización: conversión de pesos a MLX y cuantización mediante OBS con Hessiano completo (full-Hessian OBS) y reconstrucción por bloques, con escalas y sesgos en float16 y `group_size=64`. La asignación de precisión es por clase de tensor (8-bit para embeddings y cabeza de salida, 6-bit para proyecciones sensibles de atención, 3-bit para el resto), lo que explica que el tamaño final (13,4 GB) quede por debajo de los 4,5 bits por peso pese a mantener partes en mayor precisión.

## Capacidades

- Generación de texto conversacional y de uso general, con modo thinking activado por defecto (se puede desactivar con `enable_thinking: false` en la configuración de plantilla de chat).
- Razonamiento multi-paso y tareas agénticas de largo horizonte, planificación autónoma y manejo de retroalimentación del entorno (capacidades heredadas del modelo base Qwen3.8).
- Codificación y trabajo profesional, según las mejoras declaradas por Qwen para la familia Qwen3.8.
- Capacidades multilingües del modelo base (lista concreta de idiomas no disponible).
- En el modelo base: visión y comprensión de imágenes y vídeos; en esta build MLX: no disponible (torre de visión omitida).
- En el modelo base: predicción multi-token (MTP); en esta build MLX: no disponible (capa MTP omitida).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada para esta build, aunque el modelo base se orienta a ejecución agéntica.

## Casos de uso

- Asistente conversacional local en Mac: uso con `mlx_lm.chat` en equipos Apple Silicon de 24 GB de memoria unificada, aprovechando el modo thinking para respuestas razonadas y el contexto de 32K para conversaciones multi-turno.
- Generación de código en local para desarrolladores con Mac: el modelo base destaca en codificación y esta build de 13,4 GB permite ejecutarlo sin GPU dedicada, integrándolo en flujos de trabajo de edición y revisión de código.
- Prototipado de agentes de razonamiento multi-paso: el modelo base está orientado a tareas agénticas de largo horizonte y planificación autónoma; esta build permite probar esos flujos en hardware de consumo Apple.
- Procesamiento de documentos de texto largos: con 32K de contexto se pueden resumir o extraer información de documentos extensos en local, sin enviar datos a la nube.
- Evaluación y experimentación con cuantización: útil para investigadores que quieran medir el impacto de un esquema mixto 3/6/8-bit con OBS de Hessiano completo frente a cuantizaciones estándar, usando los datos de KL y top-1 publicados.
- Despliegue en entornos con restricciones de memoria: cuando el presupuesto de memoria unificada es de 24 GB y no cabe una build de 4 bits (15,1 GB), esta build de 13,4 GB es la única opción viable de la familia para ese hardware.
- Inferencia de texto sin visión: aplicaciones puramente textuales que no necesitan la torre de visión y se benefician de un artefacto más pequeño.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la fidelidad frente a la referencia BF16 en GPU completa (KL y top-1 sobre WikiText-2, chat y conjunto held-out), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% | 7/7 |
| Xylolabs MLX 6-bit | 21,856 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% | 7/7 |
| Xylolabs MLX 4-bit | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% | 7/7 |
| Xylolabs MLX 3-bit (esta build) | 13,401 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% | 6/7 |
| Xylolabs Q4_K_M (GGUF ref) | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% | 7/7 |

Según el autor, esta build alcanza el 85,7% del BF16 en la prueba de 7 preguntas (falla el ítem de acertijo entre hermanos) y reduce a la mitad la KL de WikiText-2 frente al 3-bit estándar de `mlx-lm`. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 13,401 GB de pesos; en Mac con memoria unificada se recomienda un equipo de 24 GB para esta build de 3 bits, con contexto de 32K según la guía del autor.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 24 GB o más; la guía del autor cita Mac Studio M5 Max para las builds mayores, pero esta build está pensada para Macs de 24 GB.
- ¿Cabe en GPU de consumo? No aplica a GPU NVIDIA: el formato es MLX, exclusivo de Apple Silicon. No se indica compatibilidad con GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto MLX; existe un repo GGUF separado del mismo autor para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa (top-1 medio) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Qwen3.8-27B MLX 3-bit (esta ficha) | 26,9 B | 32K | 88,1-88,9% vs BF16 | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs Qwen3.8-27B MLX 4-bit | 26,9 B | 64K-147K | 92,1-93,9% vs BF16 | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs Qwen3.8-27B MLX 6-bit | 26,9 B | 64K-128K | 97,3-97,8% vs BF16 | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs Qwen3.8-27B GGUF Q4_K_M | 26,9 B | no disponible | 95,8-96,5% vs BF16 | Apache 2.0 | GGUF, multiplataforma |

La comparativa relevante es interna a la familia de cuantizaciones del mismo modelo base: esta build de 3 bits sacrifica aproximadamente 4-5 puntos de top-1 frente a la de 4 bits a cambio de 1,7 GB menos de memoria y un contexto menor (32K frente a 64K-147K). Frente a modelos de otros autores no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la KL sobre WikiText-2 (0,071) es unas 3 veces mayor que la de la build de 4 bits y unas 185 veces mayor que la de 8 bits; el top-1 cae al 88,1-88,9% del BF16.
- Falla al menos un ítem de la prueba de calidad del autor (6/7 frente a 7/7 de las builds superiores), concretamente un acertijo entre hermanos, lo que sugiere pérdida de precisión en razonamiento lógico fino.
- Solo texto: la torre de visión y la capa MTP están omitidas, por lo que no puede procesar imágenes ni vídeos pese a que el modelo base es vision-language.
- Contexto limitado a 32K en esta build, frente a 64K-256K de las builds superiores.
- Exclusivo de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a otros entornos sin conversión.
- Idiomas soportados no documentados en la model card; el comportamiento multilingüe no está verificado para esta cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento de esta cuantización en producción; la model card la describe explícitamente como "for memory-limited use".
- Repositorio sin tracción (0 descargas, 0 likes) y publicado recientemente; no hay validación independiente de los números de calidad reportados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Build GGUF Q4_K_M: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página del servicio Qwen Cloud para Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
- BENCHMARKS.md y accuracy-by-size.csv: incluidos en el repositorio del modelo
