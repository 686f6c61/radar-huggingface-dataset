# osherk/Qwen3.8-27B

## Resumen
Qwen3.8-27B es un modelo de lenguaje causal denso de 27.781.427.952 parámetros publicado en el Hub de Hugging Face bajo el identificador `osherk/Qwen3.8-27B` con licencia Apache 2.0. La model card lo presenta como un modelo de la familia Qwen construido sobre la base arquitectónica de Qwen3.5, con mejoras en programación, trabajo profesional, investigación y tareas agénticas de horizonte largo. Es un modelo nativo de visión y lenguaje (`image-text-to-text`) que comprende imágenes y vídeos.

El modelo emplea una arquitectura híbrida con bloques intercalados de Gated DeltaNet (atención lineal) y Gated Attention, más una cabeza de predicción multi-token (MTP) entrenada con varios pasos. La longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.000.000, y el formato de pesos es safetensors para la librería transformers.

Su relevancia radica en que es un modelo denso de 27B que combina visión nativa, ventana de contexto muy larga y control flexible del modo de razonamiento (etiquetas think activadas por defecto, desactivables por petición, con `reasoning_effort` y `preserve_thinking`). El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto de reciente creación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con encoder de visión; layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); MTP multi-paso |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible (no se documentan esquemas en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también se citan ficheros de configuración para Transformers; tamaño del repo 55,6 GB) |

## Arquitectura y entrenamiento
El modelo es un Causal Language Model con encoder de visión incorporado. La dimensión oculta es 5120, con 64 capas y un layout de bloques repetido 16 veces: tres bloques (Gated DeltaNet → FFN) seguidos de un bloque (Gated Attention → FFN). La Gated DeltaNet opera como atención lineal con 48 cabezas para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention usa 24 cabezas para Q y 4 para KV, dimensión de cabeza 256 y RoPE de dimensión 64. La FFN tiene dimensión intermedia 17.408. El embedding de tokens y la salida LM tienen 248.320 entradas (con padding). El MTP se entrenó con múltiples pasos.

El proceso de entrenamiento cubre pre-entrenamiento y post-entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO. Las innovaciones técnicas destacables son la combinación de atención lineal (Gated DeltaNet) con atención clásica (Gated Attention) para sostener contexto muy largo, la predicción multi-token y el control flexible del razonamiento mediante las etiquetas think, el parámetro `reasoning_effort` y `preserve_thinking`. Se indica además compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Capacidades
- Generación de texto en modo conversacional, con encabezado de pipeline `image-text-to-text`.
- Comprensión de imágenes y vídeos: la model card cita diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Programación y trabajo profesional, con mejoras declaradas sobre la generación anterior.
- Planificación autónoma y manejo de retroalimentación del entorno para tareas agénticas end-to-end.
- Control flexible del razonamiento: etiquetas think activadas por defecto, desactivables por petición; ajuste de profundidad con `reasoning_effort`; retención del razonamiento histórico con `preserve_thinking`.
- Compatibilidad con arneses y herramientas de desarrollo populares.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub no está informado).
- Tool calling y function calling: no documentado explícitamente en la información disponible.

## Casos de uso
- Análisis de documentos técnicos con imágenes: el modelo recibe diagramas STEM o páginas escaneadas junto al texto y extrae contenido estructurado; su encoder de visión nativo evita pipeline OCR separado.
- Revisión de vídeos de larga duración: con contexto de 262.144 tokens y soporte de vídeo de hasta una hora, permite resumir sesiones grabadas y localizar segmentos concretos citando marcas temporales.
- Asistencia de programación en terminal sobre tareas agénticas: la model card cita Terminal Bench 2.1 (Terminus), por lo que el caso de uso directo es ejecutar bucles de edición de código con retroalimentación del entorno.
- Atención al cliente con hilos largos: la ventana nativa de 262.144 tokens permite mantener conversaciones multi-turno extensas con historial completo sin truncar.
- Investigación asistida con razonamiento configurable: el modo think por defecto más `reasoning_effort` permite subir la profundidad para síntesis de literatura y bajarla para consultas rápidas.
- Despliegue en inferencia de servidor: la model card declara compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, lo que encaja en servicios de inferencia gestionados por el propio equipo.
- Procesamiento por lotes de material mixto: combinando imagen y texto en un único modelo denso de 27B se simplifica la arquitectura frente a un stack VLM + LLM separado.

## Benchmarks y rendimiento
La model card incluye una tabla de resultados que compara Qwen3.8-27B con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max en una sección de "Coding", con la fila "Agentic terminal coding / Terminal Bench 2.1 (Terminus)". Sin embargo, los valores numéricos de esa fila no constan en el extracto disponible de la información proporcionada, por lo que no se reproducen.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible en el extracto | No disponible | No disponible | No disponible | No disponible |

No hay más datos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información proporcionada. La categoría "Text Performance" aparece anunciada en la model card, pero su contenido queda fuera del extracto recibido.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como dato publicado. Como referencia aritmética sobre el dato del Hub, el repositorio pesa 55,6 GB en safetensors, lo que corresponde a pesos en precisión de 16 bits; una carga completa sin cuantizar exige del orden de esa cifra de VRAM, aunque este cálculo no está confirmado por el autor.
- GPU recomendadas: no disponible. La model card solo declara compatibilidad de software (Transformers, vLLM, SGLang, TokenSpeed), no perfiles de GPU.
- Encaje en GPU de consumo: no disponible. No se documenta ningún esquema de cuantización, por lo que no se puede afirmar que quepa en GPUs de consumo.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed. También se ofrece un servicio gestionado (Qwen Cloud) con 1M de contexto por defecto y herramientas integradas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B |
|---|---|---|---|---|
| Parámetros | 27,8B (denso) | No disponible | No disponible | 30B (según el nombre) |
| Contexto | 262.144 nativos, hasta 1.000.000 | No disponible | No disponible | No disponible |
| Visión | Nativa (imagen y vídeo) | No disponible | No disponible | No disponible |
| Licencia | Apache 2.0 | No disponible | No disponible | No disponible |
| Disponibilidad | Hub de Hugging Face y Qwen Cloud (próximamente) | No disponible | No disponible | No disponible |

La model card menciona Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max como referencias de comparación en su tabla de benchmarks, pero no aporta sus especificaciones ni valores numéricos en el extracto disponible. No se dispone de datos suficientes para una comparativa técnica detallada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no documentado en la model card; ha de asumirse la cautela estándar en tareas de larga duración con contexto de 262.144 tokens.
- Idiomas: el Hub no informa de los idiomas soportados, por lo que la cobertura multilingüe no puede confirmarse.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución de acuerdo con los términos del propio texto de la licencia.
- Cuantización: sin esquemas de cuantización documentados ni ficheros GGUF declarados, la preparación para GGUF tendría que hacerse por cuenta del usuario.
- Madurez del artefacto: el repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta; no hay evidencia de uso en producción ni de validación externa.
- Compatibilidad declarada solo para el modo de 262.144 tokens; la extensión a 1.000.000 se cita como capacidad, pero el servicio gestionado ofrece ese 1M "por defecto", lo que sugiere que en local requiere configuración adicional.
- El campo `preserve_thinking` incrementa los tokens de contexto consumidos por historial de razonamiento, lo que reduce la ventana efectiva útil.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/osherk/Qwen3.8-27B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Paper, repositorio de código, blog o demo oficiales: no disponible en la información proporcionada.
