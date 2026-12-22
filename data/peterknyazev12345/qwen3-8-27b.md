# Peterknyazev12345/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, distribuido en el repositorio de Hugging Face `Peterknyazev12345/Qwen3.8-27B` bajo licencia Apache 2.0. Según la model card, se trata de un modelo denso de 27B parámetros (27.781.427.952 pesos según los metadatos del Hub) que forma parte de la familia Qwen3.8 y se presenta como una versión compacta y desplegable de la generación más reciente de modelos abiertos de Qwen, con comprensión nativa de imagen y vídeo.

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention) en un layout híbrido de 64 capas, e incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos. El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000, lo que lo sitúa en la categoría de modelos de contexto largo orientados a tareas agénticas de largo horizonte.

Su relevancia radica en que ofrece capacidades de razonamiento controlable (modo thinking activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`), soporte de visión y vídeo, y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio presenta señales de fiabilidad limitada: 1 descarga, 0 likes, fecha de creación en diciembre de 2026 y un autor sin trayectoria verificable, por lo que conviene tratar los datos de la model card con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Vision Encoder: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27B (27.781.427.952 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 55,6 GB) |

Datos arquitectónicos adicionales declarados en la model card: dimensión oculta 5120, 64 capas, token embedding de 248.320 (con padding), LM output de 248.320 (con padding), dimensión intermedia del FFN de 17.408. Gated DeltaNet con 48 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128. Gated Attention con 24 cabezas para Q y 4 para KV, dimensión de cabeza 256, dimensión de RoPE 64.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Gated Attention clásica con RoPE, en una proporción de 3:1 dentro de cada uno de los 16 grupos de capas. Este diseño busca reducir el coste computacional y de memoria del mecanismo de atención en secuencias muy largas, manteniendo la capacidad expresiva de la atención completa en una de cada cuatro capas. La inclusión de un codificador de visión lo convierte en un modelo nativo image-text-to-text, con soporte declarado para imágenes y vídeos de hasta una hora de duración.

Según la model card, el entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, e incluye Multi-Token Prediction (MTP) entrenado con múltiples pasos, técnica que permite predecir varios tokens por paso y se asocia habitualmente a decodificación especulativa y a mejoras de throughput en inferencia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas concretas de RLHF, DPO o RL con verificación. Tampoco se detallan innovaciones adicionales más allá de las mencionadas.

## Capacidades

- Generación de texto y razonamiento en dominios de codificación, trabajo profesional e investigación, según las mejoras declaradas en la model card.
- Comprensión de imagen y vídeo de forma nativa (pipeline `image-text-to-text`), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Control flexible del razonamiento: modo thinking activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Compatibilidad declarada con harnesses y herramientas de desarrollo populares, lo que facilita la integración en stacks existentes.
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible, aunque la model card menciona herramientas integradas en la versión alojada de Qwen Cloud.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío y la model card no las detalla).

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno muy largas con historial completo, incluyendo adjuntos de imagen (capturas, facturas, documentos) gracias a su codificador de visión.
- Generación y revisión de código en producción: su orientación a tareas de codificación y su compatibilidad con harnesses de desarrollo permiten integrarlo en pipelines de CI/CD para revisión de pull requests, generación de tests y resolución de incidencias en terminal.
- Agentes autónomos de larga duración: la planificación autónoma y el manejo de feedback del entorno lo hacen adecuado para tareas multi-paso como migraciones de código, investigación web o automatización de flujos administrativos.
- Análisis de documentación técnica y científica: el soporte de diagramas STEM y documentos permite extraer información estructurada de papers, manuales e informes con figuras.
- Procesamiento de vídeo de larga duración: el soporte declarado de vídeos de hasta una hora habilita resúmenes, búsqueda de eventos y generación de subtítulos sobre material audiovisual extenso.
- Asistente de investigación con razonamiento controlable: el ajuste de `reasoning_effort` permite usar el modelo en modo rápido para consultas simples y en modo profundo para problemas complejos, optimizando coste y latencia.
- Despliegue self-hosted con contexto extensible: para casos que requieran hasta 1.000.000 de tokens (análisis de repositorios completos, corpus legales), el modelo puede desplegarse en infraestructura propia con vLLM o SGLang.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con los modelos Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, con la categoría "Coding" y el benchmark "Terminal Bench 2.1 (Terminus)" como primera fila. Sin embargo, los valores numéricos de esa tabla no están presentes en la información proporcionada (el contenido se corta antes de mostrar las celdas de resultados), por lo que no es posible reproducirlos sin inventar datos.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa basada en el tamaño (27B parámetros, repo de 55,6 GB en safetensors, presumiblemente bf16/fp16), la inferencia en precisión completa requeriría del orden de 54-60 GB de VRAM, incluyendo overhead de KV cache; en cuantización de 8 bits rondaría los 28-32 GB y en 4 bits los 15-18 GB. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar despliegue en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo sería viable con cuantización agresiva.
- Cabe en consumer GPU: no disponible. Con cuantización a 4 bits podría caber en GPUs de 24 GB (RTX 4090, RTX 3090), pero no hay confirmación en la documentación.
- Opciones de despliegue: la model card declara compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card menciona explícitamente los siguientes modelos como comparables, aunque sin valores numéricos disponibles en la información proporcionada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativo / 1.000.000 extensible | Apache 2.0 | Repositorio comunitario con 1 descarga |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | 30B (según nombre) | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al ser un modelo entrenado con datos web a gran escala, es previsible que herede sesgos de esos corpus, pero no hay documentación al respecto.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de tasas de alucinación. En tareas agénticas de largo horizonte, el riesgo de acumulación de errores es relevante.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens y la extensión a 1.000.000 se declara como "extensible", sin detalles sobre degradación de rendimiento en esa extensión. Los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, al tratarse de un repositorio de terceros (`Peterknyazev12345`) que replica la identidad de la familia Qwen, la procedencia real de los pesos no está verificada y la licencia podría no ser aplicable si los pesos no son genuinos.
- Caveats para producción: el repositorio tiene 1 descarga, 0 likes, fechas de creación y actualización en diciembre de 2026, y un autor sin trayectoria verificable. La model card incluye enlaces a un dominio (`qwencloud.com`) que no corresponde a la infraestructura oficial conocida de Qwen. Todo ello sugiere que podría tratarse de una réplica no oficial o de un artefacto no verificado; se recomienda no desplegar en producción sin validación independiente de los pesos y de la procedencia.
- La tabla de benchmarks está incompleta en la información disponible, lo que impide verificar las afirmaciones de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Peterknyazev12345/Qwen3.8-27B
- Enlace a Qwen Cloud mencionado en la model card: https://www.qwencloud.com
- Página del modelo en Qwen Cloud mencionada en la model card: https://www.qwencloud.com/models/qwen3.8-27b
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este repositorio concreto.
