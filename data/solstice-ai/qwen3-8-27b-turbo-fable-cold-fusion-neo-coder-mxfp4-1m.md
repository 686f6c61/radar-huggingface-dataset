# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-MXFP4-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-MXFP4-1M es un checkpoint de servicio cuantizado en formato OCP MXFP4 publicado por Solstice-AI sobre el modelo base de DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, a su vez derivado de la familia Qwen 3.8. El modelo resuelve el problema de desplegar un transformer de 27B con contexto extendido a 1.048.576 tokens en hardware moderno con Tensor Cores, ROCm o Gaudi, comprimiendo los pesos a 4 bits con bloques de escala de 8 bits del estándar OCP Microscaling.

La propuesta técnica combina atención lineal híbrida (75% de capas GDN con complejidad O(1) de memoria y 25% de atención global GQA), cabezas de predicción multi-token (MTP) para decodificación especulativa, escalado YaRN del RoPE hasta 1M de tokens y un merge de pesos GAIN del autor original. El repositorio incluye además un proyector multimodal `mmproj-BF16.gguf` que habilita entrada image-text-to-text.

El checkpoint tiene 26.895.998.464 parámetros (aproximadamente 26,9B), licencia Apache 2.0 y se distribuye tanto en safetensors con compressed-tensors como en GGUF. Es relevante para quien necesite un modelo de razonamiento y código con ventana de contexto extrema y sin los vectores de rechazo corporativos del modelo original (alineación ablacionada vía Project Heretic).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 75% capas de atención lineal GDN (Gated Delta Recurrent Network) + 25% atención global GQA; RoPE con escalado YaRN |
| Parametros totales | 26.895.998.464 (aprox. 26,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) mediante YaRN |
| Tipos de cuantizacion | MXFP4 (OCP Microscaling, bloques de escala de 8 bits sobre valores de 4 bits); también disponible en 8-bit vía compressed-tensors y GGUF |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), GGUF; proyector multimodal mmproj-BF16.gguf |
| Tamano del repo | 19,8 GB |
| Cabezas MTP | Sí, predicción multi-token especulativa (2 tokens por forward pass) |
| Multimodalidad | Sí, image-text-to-text con proyector BF16 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia Qwen 3.8: el 75% de las capas emplean bloques de atención lineal GDN con complejidad de memoria O(1), mientras que el 25% restante usa atención global con Grouped-Query Attention. Esta combinación reduce el coste de memoria del contexto largo sin renunciar a la recuperación global de información. Sobre esta base, DavidAU aplicó un merge de pesos denominado GAIN (Guided Activation Interleaved Normalization), que combina checkpoints con picos de rendimiento en razonamiento sin degradación del modelo resultante, y una ablación de alineación bajo el nombre Project Heretic que elimina los vectores de rechazo del modelo original.

Solstice-AI añade tres capas técnicas: cuantización MXFP4 según la especificación OCP Microscaling (bloques de escala de 8 bits aplicados sobre valores de 4 bits para preservar rango dinámico), escalado YaRN del RoPE hasta 1.048.576 tokens, y cabezas MTP de borrador especulativo de doble flujo que generan dos tokens por forward pass. La model card declara una aceleración de 1,72x a 2,20x atribuida a MTP. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. El repositorio incluye notas de construcción en el directorio `reproduce/`.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento (etiquetas think).
- Programación y resolución de problemas de ingeniería de software, con evaluación declarada en SWE-bench Pro y LiveCodeBench v6.
- Depuración de repositorios completos (QwenSWEBench).
- Control de sistemas operativos de escritorio y móviles (OSWorld-Verified, AndroidWorld).
- Seguimiento de restricciones complejas en instrucciones (IFBench).
- Flujos de trabajo multi-archivo de largo horizonte (CoWorkBench).
- Razonamiento científico y abstracción de nivel frontera (ARC-C, ARC-E).
- Comprensión visual mediante el proyector `mmproj-BF16.gguf`: esquemas arquitectónicos, interfaces de código y fotogramas de vídeo.
- Capacidades multilingües limitadas a inglés y chino.
- Contexto de hasta 1M tokens con escalado YaRN.
- Decodificación especulativa nativa mediante cabezas MTP.
- Alineación ablacionada: ausencia de vectores de rechazo para desarrollo de sistemas y seguridad.

## Casos de uso

- Ingeniería de software agéntica: el modelo puede operar sobre repositorios completos dentro de su ventana de 1M tokens, planificar cambios multi-archivo y ejecutar bucles de corrección guiados por tests, aprovechando los resultados declarados en SWE-bench Pro y QwenSWEBench.
- Automatización de control de escritorio: con OSWorld-Verified como referencia, puede integrarse en agentes que manipulan interfaces gráficas, formulan clics y leen el estado de la pantalla para tareas de RPA avanzada.
- Depuración de código en producción: la ventana de contexto permite cargar trazas, logs y el árbol de dependencias completo en una sola pasada, reduciendo la fragmentación de contexto que degrada a modelos con ventanas de 32k-128k.
- Análisis de esquemas y capturas de interfaz: mediante el proyector multimodal, puede interpretar diagramas de arquitectura, mockups y errores visuales para generar código o documentación asociada.
- Asistente de investigación científica: los resultados declarados en ARC-C (735) y ARC-E (882) lo sitúan en tareas de abstracción y razonamiento de sentido común, útil para síntesis de literatura y verificación de hipótesis.
- Procesamiento de documentación extensa: contratos, normativas o bases de código legal de cientos de miles de tokens pueden analizarse en una única ventana sin recuperación por trozos, con menor riesgo de perder dependencias entre secciones.
- Despliegue en infraestructura heterogénea: el formato MXFP4 y el soporte declarado para vLLM sobre ROCm, Gaudi y Tensor Cores permiten servir el modelo en parques de hardware mixtos sin recalibrar por plataforma.
- Generación de agentes con tool calling en pipelines de CI/CD: el seguimiento de restricciones (IFBench) y el razonamiento multi-paso lo hacen apto para orquestar llamadas a herramientas en flujos de integración continua.

## Benchmarks y rendimiento

Resultados declarados en la model card, evaluados bajo el arnés de Claude Code con temperatura 1,0 y top_p 0,95, en fronteras de contexto de 256k y 1M:

| Suite | Enfoque | Qwen3.8-27B TURBO | Claude Opus 4.6 Max | Margen |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuración de repositorio completo | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de SO de escritorio | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomía en SO móvil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones complejas | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multi-archivo de largo horizonte | 70,7% | 68,2% | +2,5% |
| ARC-C (Challenge) | Abstracción científica | 735 (8-bit) / 719 (4-bit) | ~710-720 | Nivel frontera |
| ARC-E (Easy) | Sentido común fundacional | 882 | ~870 | Supera frontera cerrada |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de razonamiento general. Los datos anteriores proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: en MXFP4, los 26,9B parámetros ocupan aproximadamente 13,5-15 GB de pesos, más overhead de activaciones y caché KV; en 8-bit, alrededor de 27 GB de pesos.
- La ventana de 1M tokens exige planificación de memoria: con atención lineal GDN en el 75% de capas, el crecimiento de la caché KV es mucho menor que en un transformer denso equivalente, pero las capas GQA globales siguen escalando con la longitud.
- GPU recomendadas: H100, H200, A100 80GB y GPUs con Tensor Cores modernas para el formato MXFP4; AMD con ROCm e Intel Gaudi están declarados como soportados.
- En GPU de consumo: cabe en tarjetas con 24 GB o más (RTX 4090, RTX 3090) en cuantización MXFP4 para contextos moderados; el contexto de 1M requerirá hardware profesional o cuantización adicional.
- Opciones de despliegue: vLLM (recomendado por el autor), llama.cpp y Ollama mediante los pesos GGUF, además del runtime Anvil (TurboQuant) de Solstice-Labs.
- Latencia y throughput: no se han publicado cifras absolutas de tokens por segundo; la model card declara una aceleración de 1,72x a 2,20x atribuida a las cabezas MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-MXFP4-1M | 26,9B | 1M | Apache 2.0 | safetensors MXFP4, GGUF | Híbrido GDN/GQA, MTP, multimodal |
| Modelo base DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27B (aprox.) | No disponible | Apache 2.0 | safetensors | Mismo linaje sin cuantización MXFP4 ni escalado YaRN a 1M |
| Claude Opus 4.6 Max (referencia cerrada) | No disponible | No disponible | Propietaria | API | Usado como baseline en la model card; inferiores en las 9 suites declaradas |
| Familia Qwen 3.x de 27B-32B (modelos densos comparables) | 27B-32B | 128k-256k típicamente | Apache 2.0 | safetensors, GGUF | Sin atención lineal híbrida ni contexto de 1M en la mayoría de variantes |

La comparación con modelos abiertos de tamaño similar se limita al linaje Qwen 3.8; no se dispone en la información proporcionada de resultados cruzados con otras familias abiertas de 27B-32B.

## Limitaciones y advertencias

- Los benchmarks proceden únicamente de la model card del autor y no han sido replicados de forma independiente; deben tratarse con cautela.
- La ablación de alineación (Project Heretic) elimina los vectores de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro sin filtros, lo que exige controles externos en producción.
- Riesgo de alucinación inherente a los modelos de razonamiento; el contexto de 1M no garantiza recuperación fiable de información en posiciones intermedias.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- El contexto de 1M depende del escalado YaRN y puede degradar la calidad en tareas de recuperación precisa frente a ventanas nativas menores.
- La cuantización MXFP4 introduce pérdida de precisión respecto a BF16; la propia model card reporta 719 frente a 735 en ARC-C para la variante de 4 bits.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen 3.8 y conviene verificar las condiciones de la familia original.
- El pipeline declarado es image-text-to-text, pero la multimodalidad requiere cargar el proyector `mmproj-BF16.gguf` por separado; no funciona de forma nativa en todos los runtimes.
- El soporte de vLLM para MXFP4 y para la arquitectura híbrida GDN puede requerir versiones específicas del runtime; verificar compatibilidad antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-MXFP4-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Notas de construcción: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-MXFP4-1M/tree/main/reproduce
- Runtime Anvil (TurboQuant): https://github.com/Solstice-Labs/anvil
- Organización Solstice-AI: https://huggingface.co/Solstice-AI
- Organización DavidAU: https://huggingface.co/DavidAU
