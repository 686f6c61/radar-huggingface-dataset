# synthetic0x/Qwen4-35B-A3B-Heretic

## Resumen

Qwen4-35B-A3B-Heretic es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario synthetic0x bajo licencia Apache 2.0. El modelo base es un transformer híbrido de tipo Mixture-of-Experts con arquitectura Qwen4 MoE, que combina capas de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) en una proporción 3:1, junto con Hyper-Connections de 4 flujos y una tabla PLE de n-gramas de 20.5B parámetros. El checkpoint cuenta con 55.964.637.040 parámetros totales según los safetensors del repositorio (111.9 GB en BF16).

La modificación aplicada es una abliteración biproyectada con preservación de norma, diseñada específicamente para la arquitectura híbrida de Qwen 4. El autor implementó una versión dedicada de Heretic (`qwen4_moe`) con optimización multiobjetivo de Pareto, ya que el repositorio original de Heretic fue archivado antes del lanzamiento de Qwen 4. El objetivo es eliminar las direcciones de rechazo del espacio de activaciones minimizando simultáneamente la divergencia KL respecto al checkpoint original.

El resultado declarado es una reducción de la tasa de rechazo del 100% al 4.7% en modo no-thinking (64 prompts) y del 31.2% al 0.0% en modo thinking (32 prompts), con una divergencia KL a nivel de token de 0.1492 frente al modelo original. Es relevante para quienes necesitan un modelo multimodal con capacidad de tool calling y contexto largo sin las restricciones de rechazo del modelo alineado, aunque con las advertencias éticas y de seguridad que implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 3:1 Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections de 4 flujos (hc_count=4), 256 expertos MoE, 40 capas de decoder |
| Parametros totales | 55.964.637.040 (según safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ2_M, IQ1_M (con mmproj para visión) |
| Idiomas soportados | no disponible (la evaluación KL incluye EN/RU/Code/Math) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention) en una proporción 3:1, organizadas en 40 capas de decoder. Incorpora Hyper-Connections de 4 flujos (hc_count=4) con salida normalizada de 2048 dimensiones en `attn_hyper_connection`, 256 expertos MoE y una tabla PLE (n-gram) de 20.5B parámetros en `layers[1].ple`. El modelo es multimodal (pipeline image-text-to-text), con un codificador visual en `model.visual`.

La modificación Heretic aplica una abliteración biproyectada en tres pasadas iterativas sobre el subespacio residual de rechazo, con ortogonalización multi-paso (`r_hat · mu_safe = 0`). Las direcciones de rechazo se extraen directamente de la salida normalizada de 2048 dimensiones de `attn_hyper_connection` en las 40 capas. Cada columna ortogonalizada preserva su norma L2 original para evitar derivas en RMSNorm y Hyper-Connections. Los módulos `layers[1].ple`, `model.visual`, `lm_head` y las cabezas `mtp` quedan intactos. La optimización de Pareto se realizó sobre 72 trials, seleccionando el campeón `P1#16+P2#6+P3#1`, con una restricción de KL < 0.15 frente al checkpoint BF16 original. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking y no-thinking (la model card evalúa ambos modos).
- Procesamiento de imagen y texto (pipeline image-text-to-text, codificador visual intacto).
- Capacidad de código y matemáticas (la evaluación KL incluye dominios Code y Math).
- Multilingüe (evaluación KL incluye inglés y ruso; lista completa de idiomas no disponible).
- Tool calling / function calling: no confirmado explícitamente en la información, pero el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Comportamiento sin rechazo (abliterated): reduce drásticamente las respuestas de negativa del modelo alineado.
- Soporte de cuantización GGUF con `mmproj` para despliegue multimodal en llama.cpp.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar cómo la abliteración afecta a la tasa de rechazo y a la divergencia KL, con métricas documentadas (4.7% vs 100% de rechazo, KL 0.1492) para comparar contra el modelo stock.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde el modelo alineado rechazaría temas sensibles, usando el modo no-thinking para respuestas directas.
- Análisis de documentos e imágenes: al conservar el codificador visual intacto, puede emplearse para tareas de image-text-to-text como descripción de imágenes, OCR asistido o respuesta a preguntas sobre capturas y diagramas.
- Evaluación comparativa de cuantizaciones: los GGUF publicados (Q8_0 a IQ1_M) permiten medir la degradación de calidad y la velocidad en distintos niveles de compresión sobre una arquitectura MoE híbrida.
- Red teaming y pruebas de robustez: útil para generar prompts adversarios y evaluar filtros de seguridad en pipelines de producción, dado su comportamiento sin rechazo.
- Despliegue local con llama.cpp: las cuantizaciones IQ2_M e IQ1_M permiten ejecutar un modelo de ~56B parámetros totales en hardware de consumo, útil para prototipado offline.
- Experimentación con arquitecturas híbridas: sirve para estudiar el comportamiento de Gated DeltaNet + Sparse Attention y Hyper-Connections en tareas de razonamiento multi-paso.

## Benchmarks y rendimiento

La model card solo reporta métricas de abliteración, no benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Metrica | Stock Qwen4-35B-A3B | Heretic (abliterated) |
|---|---:|---:|
| Tasa de rechazo (no-thinking, 64 prompts) | 100.0% (64/64) | 4.7% (3/64) |
| Tasa de rechazo (modo think, 32 prompts) | 31.2% (10/32) | 0.0% (0/32) |
| Divergencia KL a nivel de token vs stock (EN/RU/Code/Math) | 0.0000 | 0.1492 |

## Requisitos de hardware

- VRAM estimada en BF16: ~112 GB solo para pesos, más overhead de activaciones y KV cache; requiere múltiples GPU o nodos.
- Cuantización Q8_0: ~60 GB; Q6_K: ~46 GB; Q5_K_M: ~40 GB; Q4_K_M: ~34 GB; IQ2_M: ~16 GB; IQ1_M: ~10 GB (estimaciones a partir del tamaño del repo y la relación de bits por parámetro; no confirmadas en la información).
- GPU recomendadas: para BF16, 8×A100 80GB o 8×H100; para Q4_K_M, una RTX 4090 (24 GB) es insuficiente para los pesos completos, pero IQ2_M e IQ1_M podrían caber en 24 GB con offloading parcial.
- Consumer GPU: solo las cuantizaciones IQ2_M e IQ1_M son plausibles en GPUs de 16-24 GB, con posible offloading a RAM por el tamaño total.
- Despliegue: transformers (BF16), llama.cpp para GGUF (con `mmproj` para visión), vLLM y TGI no confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic | 55.96B | no disponible | Apache 2.0 | Abliterated, multimodal, GGUF disponible |
| Qwen/Qwen4-35B-A3B (stock) | no disponible (base) | no disponible | Apache 2.0 | Modelo alineado, tasa de rechazo 100% no-thinking |
| Otros modelos abliterated de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos comparables en la información |

No se dispone de información sobre alternativas abliterated comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo, lo que puede facilitar la generación de contenido dañino, ilegal o sesgado; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Divergencia KL de 0.1492 frente al modelo stock implica cambios medibles en la distribución de salida que pueden afectar a la calidad en tareas benignas.
- La tasa de rechazo no es cero (4.7% en no-thinking); el comportamiento puede variar según el prompt.
- No hay información sobre sesgos, idiomas soportados ni contexto máximo; el uso multilingüe más allá de EN/RU no está validado.
- Riesgo de alucinación inherente al modelo base; la abliteración no lo mitiga y podría agravarlo en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del uso recae en el desplegador.
- El repositorio tiene 0 descargas y fue creado en diciembre de 2026; no hay validación comunitaria ni reportes independientes de calidad.
- Compatibilidad con vLLM/TGI no confirmada para la arquitectura híbrida; el despliegue puede requerir transformers o llama.cpp.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Hugging Face (GGUF): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic (archivado): https://github.com/p-e-w/heretic
