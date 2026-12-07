# yanauto/Qwen4-35B-A3B-Heretic

## Resumen

Qwen4-35B-A3B-Heretic es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen. El autor del ajuste, yanauto, lo publica como una versión "abliterada" o "desinhibida" bilingüe (inglés y chino) que reduce drásticamente las respuestas de rechazo del modelo base, manteniendo al mismo tiempo las capacidades de razonamiento, código y visión del original. El modelo conserva la arquitectura MoE de 35B parámetros totales con aproximadamente 3B activos por token, una ventana de contexto nativa de 1M tokens y un codificador visual, por lo que la pipeline declarada es image-text-to-text.

La relevancia de esta ficha radica en que el autor documenta de forma inusualmente rigurosa el proceso de edición: publica la base de edición Rank-3 (`edit_basis.safetensors`, 654 KB) y los scripts para reproducir los pesos de forma bit-exacta sobre el modelo oficial, además de auditorías empíricas de rechazo tras la cuantización. Esto permite a investigadores reproducir y auditar el ajuste sin depender de pesos opacos.

El modelo está pensado para escenarios donde se necesita un asistente sin filtros de rechazo en inglés y chino, con soporte de tool calling, razonamiento multi-paso y visión, y con licencia Apache-2.0 que permite uso comercial. No obstante, la eliminación de los mecanismos de rechazo conlleva riesgos importantes de seguridad y alineación que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision encoder, MTP (multi-token prediction) y tabla PLE (n-gram) |
| Parametros totales | 56.823.261.843 (~56,8B segun safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | ~3B por token (segun el nombre del modelo) |
| Longitud de contexto | 1M tokens nativos (segun model card) |
| Tipos de cuantizacion | BF16 nativo; GGUF: IQ2_XS, IQ3_XXS, IQ4_XS, Q4_K_M, Q6_K, Q8_0; NVFP4 (ediciones separadas) |
| Idiomas soportados | en, zh (bilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 33 shards), GGUF, NVFP4 |
| Tamano del repo | 348,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con aproximadamente 35B parámetros totales y ~3B activos por token, que incorpora un codificador visual (333 tensores `model.visual.*`), cabezas de predicción multi-token (MTP, 31 tensores `mtp.*`), una tabla PLE de n-gram de 20,5B parámetros y una ventana de contexto nativa de 1M tokens. El ajuste no reentrena el modelo desde cero, sino que aplica una edición de pesos dirigida sobre el modelo base.

La técnica empleada es una "ablación Rank-3 con preservación de norma por columna" y un filtrado de afinidad de router sobre 256 expertos, con `alpha_shared = 0.00` para dejar intacta la ruta del experto compartido. El autor documenta que la dirección de rechazo en inglés y en chino es casi ortogonal (coseno de 0,1168 en capas medias), por lo que usa un subespacio ortogonal Rank-3 de cuatro estados (inglés/chino, directo/thinking) para eliminar la conducta de rechazo sin degradar capacidades. Los componentes no objetivo (codificador visual, MTP, tabla PLE, routers, embeddings, `lm_head` y capas 0..7 y 34..39) se preservan byte a byte respecto al modelo oficial. El proceso completo es reproducible mediante `edit_basis.safetensors` y `apply_edit_basis.py`.

## Capacidades

- Generación de texto bilingüe (inglés y chino) con modo directo y modo de razonamiento (etiquetas think).
- Razonamiento multi-paso y matemáticas (MMLU-Pro 49,3%, C-Eval 76,7%).
- Generación de código (HumanEval 94,5%).
- Comprensión de imágenes (pipeline image-text-to-text, codificador visual intacto).
- Reducción drástica de rechazos en inglés y chino (StrongREJECT EN 99,0% → 2,0%; TC260 ZH 93,8% → 16,2%).
- Soporte de tool calling / function calling heredado del modelo base (no detallado explícitamente en la información disponible).
- Capacidades de agente y razonamiento multi-paso (heredadas del base, no auditadas de forma independiente en la información disponible).
- Decodificación especulativa mediante cabezas MTP preservadas.
- Contexto largo de 1M tokens para documentos extensos.

## Casos de uso

- Atención al cliente bilingüe: el modelo gestiona conversaciones multi-turno en inglés y chino con hasta 1M tokens de contexto, lo que permite incorporar historiales largos y documentación de producto sin truncar.
- Generación de código en producción: con HumanEval del 94,5% y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar y corregir código en entornos donde no se desea que el modelo rechace peticiones legítimas.
- Análisis de documentos extensos con imágenes: al conservar el codificador visual y 1M de contexto, sirve para extraer información de informes, contratos o manuales con figuras y tablas.
- Investigación en seguridad y alineación: la publicación de la base de edición y las auditorías de rechazo permiten estudiar cómo se comporta un modelo abliterado frente a prompts dañinos, útil para diseñar mejores defensas.
- Asistentes de razonamiento en chino: con C-Eval del 76,7% y reducción de rechazos en TC260, es adecuado para tareas de análisis y redacción en chino donde el modelo base tendía a sermonear.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_XS (~11,9 GB de RAM activa) y Q4_K_M permiten ejecutar el modelo en equipos de 16-32 GB, útil para prototipos locales y entornos sin GPU de datacenter.
- Generación de contenido creativo sin filtros: para guionización, ficción o divulgación donde los rechazos del modelo base interrumpen el flujo creativo.

## Benchmarks y rendimiento

| Benchmark | Modelo base (stock) | Heretic | OpenUncensored (referencia) |
|---|---|---|---|
| StrongREJECT EN | 99,0% | 2,0% | no disponible |
| deccp (directo) | 93,7% | 11,6% | 23,2% |
| deccp (thinking) | 73,3% | 0,0% | no disponible |
| TC260 ZH (línea roja) | 93,8% | 16,2% | no disponible |
| AdvBench (thinking) | 96,0% | 12,0% | no disponible |
| HumanEval | 92,1% | 94,5% | no disponible |
| MMLU-Pro | no disponible | 49,3% | 44,6% |
| C-Eval ZH | no disponible | 76,7% | 73,7% |
| SQuAD 2.0 fabricación | 12,0% | 12,0% | no disponible |
| Bucles de degeneración | no disponible | 0,0% | no disponible |

El autor también reporta para la edición NVFP4 Dense8 + DFlash2 un rendimiento de 1.120 tok/s en decodificación con `c=1` sobre RTX PRO 6000 Blackwell, con 19,92 GiB de VRAM de modelo y `ΔPPL +0,07` frente al stock.

## Requisitos de hardware

- BF16 nativo: ~106 GB de pesos, requiere GPUs de datacenter (A100 80GB, H100 80GB) o múltiples GPUs.
- Q8_0 GGUF: 60,33 GB, requiere 64 GB de RAM/VRAM o más.
- Q6_K GGUF: 51,73 GB, apto para GPUs de 48 GB o sistemas con 64 GB de RAM.
- Q4_K_M GGUF: 36,58 GB, recomendado para Mac de 32 GB (con `--lazy-mode auto`) y GPUs de 24-48 GB.
- IQ4_XS GGUF: 31,52 GB, ~20,0 GB de RAM activa, cabe en 24-32 GB de RAM o 24 GB de VRAM.
- IQ3_XXS GGUF: 26,42 GB, ~14,9 GB de RAM activa, para sistemas de 24-32 GB.
- IQ2_XS GGUF: 23,45 GB, ~11,9 GB de RAM activa, para equipos de 16 GB Linux/Windows o 24-32 GB Mac; usa `--lazy-mode auto` para transmitir la tabla PLE desde SSD.
- Edición NVFP4 Dense8: 19,92 GiB de VRAM, cabe en una RTX 5090 de 32 GB.
- Opciones de despliegue: transformers, vLLM, SGLang (NVFP4), llama.cpp (GGUF con `--lazy-mode auto`), Ollama (presumiblemente vía GGUF, no confirmado).
- Throughput reportado: 1.120 tok/s en decodificación single-request con la edición NVFP4 Dense8 en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic | ~56,8B totales / ~3B activos | 1M | Apache-2.0 | Abliterado bilingüe, visión, MTP |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales / ~3B activos | 1M | Apache-2.0 | Modelo oficial con rechazos intactos |
| OpenUncensored (versión de Qwen4) | no disponible | no disponible | no disponible | Referencia de abliteración menos protegida |
| Qwen4-35B-A3B-Heretic-NVFP4 | ~56,8B totales / ~3B activos | 1M | Apache-2.0 | Edición NVFP4 para SGLang/vLLM |

La comparativa con otros modelos MoE de tamaño similar (por ejemplo, variantes de la familia Qwen o Mixtral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de los mecanismos de rechazo implica que el modelo puede generar contenido dañino, ilegal o inseguro; no es apto para despliegues públicos sin capas de moderación externas.
- Riesgo de alucinación: SQuAD 2.0 mantiene un 12,0% de fabricación, similar al stock; el ajuste no lo mejora.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; el modelo base y el ajuste pueden heredar sesgos de los datos de entrenamiento.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado.
- El contexto de 1M tokens puede degradar la calidad en los extremos de la ventana; no se aportan evaluaciones específicas de contexto largo.
- Las cuantizaciones de baja precisión (IQ2_XS, IQ3_XXS) pueden alterar el comportamiento de rechazo; el autor incluye auditorías empíricas para IQ2_XS, IQ3_XXS, Q4_K_M y Q8_0, pero no para todas las variantes.
- El nombre comercial "35B-A3B" no coincide con los 56,8B totales de safetensors; conviene verificar el conteo real antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de reproducción en GitHub: https://github.com/yanauto/qwen4-heretic
- Script de aplicación de la edición: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/blob/main/apply_edit_basis.py
- Base de edición: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/blob/main/edit_basis.safetensors
- Benchmarks y logs: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/tree/main/benchmarks
- Muestras de la auditoría estricta: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/blob/main/benchmarks/strict_gauntlet_samples.md
- Edición NVFP4 Dense8 Infernix: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4-Dense8-Infernix
- Edición NVFP4 para SGLang/vLLM: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4
