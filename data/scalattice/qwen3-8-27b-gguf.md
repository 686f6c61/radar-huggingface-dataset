# Scalattice/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-27B, un modelo de lenguaje causal denso de 27 320 697 856 parámetros desarrollado por el equipo Qwen (Alibaba) y publicado bajo licencia Apache 2.0. Esta variante concreta la distribuye el usuario Scalattice en Hugging Face, empleando el pipeline de cuantización dinámica de Unsloth (Dynamic 3.1), que según la model card del autor ofrece entre un 5 % y un 10 % más de precisión media que otras cuantizaciones de referencia en benchmarks como Terminal Bench, DeepSWE o LiveCodeBench.

El modelo destaca por combinar una arquitectura híbrida de atención (Gated DeltaNet con atención lineal y capas de Gated Attention clásica), una ventana de contexto nativa de 262 144 tokens extensible hasta 1 000 000, y capacidades nativas de visión-lenguaje para imágenes y vídeos. Incorpora además control flexible del modo de razonamiento (thinking on/off, ajuste de `reasoning_effort` y retención de contexto de razonamiento con `preserve_thinking`) y entrenamiento con Multi-Token Prediction (MTP).

Es relevante para desarrolladores porque ofrece un equilibrio poco habitual entre tamaño (27B, desplegable en hardware de gama alta de consumo con cuantización agresiva), contexto ultralargo, multimodalidad y licencia permisiva para uso comercial. El repo GGUF ocupa 480,4 GB e incluye múltiples niveles de cuantización, lo que permite elegir el compromiso precisión/memoria según el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con vision encoder; layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27 320 697 856 (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 000 000 |
| Tipos de cuantizacion | GGUF con cuantización dinámica Unsloth Dynamic 3.1 (niveles concretos no detallados en la información disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 480,4 GB con múltiples cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

Qwen3.8-27B es un modelo de lenguaje causal denso con un vision encoder nativo acoplado. La columna vertebral sigue un diseño híbrido poco convencional: 64 capas organizadas en 16 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet (atención lineal con 48 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de una capa de Gated Attention clásica (24 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). La dimensión oculta es 5120, el FFN intermedio es 17 408 y el vocabulario tiene 248 320 entradas (con padding). Esta mezcla de atención lineal y atención completa busca reducir el coste computacional en contextos largos sin sacrificar capacidad de modelado.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento, e incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que habilita decodificación especulativa nativa y mejora el throughput de generación. La model card menciona mejoras específicas en tareas de codificación, trabajo profesional, investigación y tareas agénticas de horizonte largo, con especial énfasis en planificación autónoma y manejo de feedback del entorno. No se detalla en la información proporcionada el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo "thinking" activado por defecto y desactivable por petición.
- Ajuste de profundidad de razonamiento mediante el parámetro `reasoning_effort`, y retención de contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos (visión-lenguaje), incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Generación y razonamiento sobre código, con mejoras declaradas en benchmarks de codificación (LiveCodeBench, DeepSWE).
- Ejecución agéntica: planificación autónoma, manejo de feedback del entorno y finalización fiable de tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares (la model card menciona "downstream compatibility" ampliada).
- Soporte de contexto ultralargo (262K nativos, hasta 1M extendido), adecuado para tareas de horizonte largo.
- Capacidades multilingües: no detalladas en la información disponible.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica del modelo lo hace plausible; no se debe asumir sin verificar.

## Casos de uso

- Análisis de documentos extensos y contratos: con 262 144 tokens de contexto nativo, el modelo puede ingerir informes anuales, expedientes legales o bases de código completas y responder preguntas cruzadas sin fragmentación, manteniendo coherencia entre secciones distantes.
- Revisión de código en producción: su rendimiento declarado en LiveCodeBench y DeepSWE lo hace adecuado para pipelines de CI/CD donde se revisan diffs, se detectan regresiones y se generan parches, con modo thinking desactivable para reducir latencia en tareas simples.
- Agentes autónomos de larga duración: la combinación de planificación mejorada, manejo de feedback del entorno y contexto de hasta 1M tokens permite orquestar tareas de múltiples pasos (investigación web, ejecución de comandos, iteración sobre errores) sin perder el hilo.
- Comprensión de vídeo y documentos técnicos: útil para extraer información de tutoriales en vídeo, clases grabadas o diagramas de arquitectura, generando resúmenes estructurados o respuestas a preguntas específicas sobre el contenido visual.
- Asistente de investigación científica: análisis de papers con figuras y tablas, extracción de resultados, comparación entre estudios y generación de borradores de secciones, aprovechando la comprensión de diagramas STEM.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF (Dynamic 3.1), un equipo con una RTX 4090 o 5090 puede ejecutar el modelo en local con llama.cpp u Ollama, habilitando asistentes privados sin dependencia de la nube.
- Atención al cliente multirretorno: conversaciones multi-turno con historial largo y capacidad de razonamiento controlado, ajustando `reasoning_effort` para equilibrar calidad y coste por consulta.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona que la cuantización Dynamic 3.1 de Unsloth supera en un 5-10 % de precisión media a otras cuantizaciones de referencia en Terminal Bench, DeepSWE y LiveCodeBench, pero no se proporcionan las puntuaciones absolutas del modelo ni de los competidores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo GGUF ocupa 480,4 GB en total, por lo que las cuantizaciones individuales oscilan entre aproximadamente 10 GB (Q4) y 55 GB (Q8) según el nivel elegido, aunque estos valores no se confirman en la información proporcionada.
- GPU recomendadas: para cuantizaciones de 4-5 bits, una RTX 4090 (24 GB) o RTX 5090 (32 GB) puede ser suficiente; para 8 bits o FP16 se recomiendan A100 80 GB, H100 80 GB o múltiples GPU.
- Cabe en GPU de consumo: sí, en cuantizaciones bajas (Q4/Q5) en GPUs con 24 GB o más; en cuantizaciones intermedias se requiere hardware profesional.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la model card menciona Unsloth Desktop (Mac, Windows, Linux) y frameworks con soporte para `reasoning_effort` y `preserve_thinking`. Para el modelo base en safetensors se puede usar vLLM o TGI, aunque no se confirma en la información.
- Latencia y throughput: no disponibles; el uso de MTP (Multi-Token Prediction) sugiere decodificación especulativa que mejora el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (este, GGUF) | 27B denso | 262K nativo, 1M extendido | Texto + imagen + vídeo | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen3.5 / Qwen3.6 (generaciones previas) | No disponible | No disponible | No disponible | Apache 2.0 (según familia Qwen) | Hugging Face |
| Alternativas de 27B densas con visión | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica rigurosa con modelos competidores de la misma categoría. Se recomienda consultar la documentación oficial de Unsloth y de Qwen para obtener comparativas actualizadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como todo modelo entrenado con datos web a gran escala, es probable que herede sesgos de género, culturales y geográficos, pero no se aportan detalles.
- Riesgo de alucinación: inherente a los modelos generativos; la model card no cuantifica tasas de alucinación ni incluye advertencias específicas.
- Limitaciones de contexto o idioma: aunque el contexto es amplio, la model card advierte que en textos ultra-largos (más allá de 262K) puede requerir estrategias de extensión; los idiomas soportados no se detallan, por lo que no se debe asumir cobertura multilingüe completa.
- Repetición y mezcla de idiomas: la model card advierte que aumentar `presence_penalty` por encima de los valores recomendados puede provocar mezcla de idiomas y una ligera degradación del rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar los términos del modelo base Qwen3.8-27B por si hubiera condiciones adicionales no reflejadas en esta ficha.
- Caveat de cuantización: las cuantizaciones GGUF introducen pérdida de precisión; el autor afirma que Dynamic 3.1 supera a otras cuantizaciones, pero no se aportan métricas absolutas que permitan verificar el impacto real en tareas concretas.
- Fecha de creación del repo (2026-11-30): la información disponible no permite verificar la vigencia ni el mantenimiento posterior del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scalattice/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de Unsloth para ejecutar Qwen3.8-27B: https://unsloth.ai/docs/models/qwen3.8
- Documentación de GGUF dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth
- Unsloth Desktop: https://unsloth.ai/docs/new/desktop
- Discord de Unsloth: https://discord.gg/unsloth
