# Outlier-Ai/Outlier-10B-V3.2

## Resumen

Outlier-10B-V3.2 es un checkpoint de investigación publicado por Outlier-Ai bajo licencia Apache 2.0. Se trata de un modelo derivado de Qwen2.5-7B-Instruct mediante técnicas de "overlay" y mezcla de expertos (MoE) dispersa, con pesos de tipo ternario/1-bit orientados a inferencia local en Apple Silicon. El repositorio está marcado explícitamente como *superseded* (sustituido) y *archival*: no es la descarga recomendada ni forma parte de la línea de producto actual del autor.

El modelo conserva la arquitectura base de Qwen2 (transformer decoder-only) y añade capas de expertos superpuestas, lo que eleva el recuento de parámetros hasta los 22.813.220.976 según los safetensors publicados, aunque el modelo base subyacente es de 7B. Esta discrepancia entre el nombre comercial ("10B") y el recuento real de parámetros refleja la naturaleza experimental del artefacto: los pesos incluyen adaptadores y variantes de cuantización que no llegaron a la fase de producto.

Su relevancia actual es fundamentalmente histórica y de reproducibilidad. El autor recomienda encarecidamente acudir a los modelos de la línea v1.8 (Nano 4B, Core 27B, Vision 35B-A3B) para cualquier uso en producción. Los resultados que se mencionan en la model card proceden de experimentos internos y no de las pruebas de release oficiales, por lo que deben tratarse como provisionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con capas MoE superpuestas (overlay) |
| Parámetros totales | 22.813.220.976 (según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria / 1-bit (según tags); variantes MLX 4-bit en la línea sucesora |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct como base y aplica una arquitectura de mezcla de expertos dispersa mediante "overlay": capas de expertos adicionales se superponen sobre el transformer original en lugar de sustituirlo. Los pesos se almacenan en formato ternario/1-bit, una elección orientada a reducir la huella de memoria y habilitar inferencia en dispositivos con recursos limitados, en particular Apple Silicon (tags `apple-silicon`, `mac`, `on-device`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card indica que se trata de un artefacto de investigación que puede contener adaptadores y variantes experimentales que no maduraron hacia el producto final, y que cualquier afirmación técnica de revisiones anteriores debe considerarse provisional. El repositorio requiere `custom_code`, lo que implica que la carga no es posible con un `AutoModel` estándar sin confiar en código remoto.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Soporte multilingüe en 15 idiomas, incluyendo español, chino, francés, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Razonamiento y respuesta a instrucciones propias del modelo base.
- Capacidad de ejecución local en dispositivos (on-device), especialmente en Mac con Apple Silicon, gracias a los pesos ternarios/1-bit.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Reproducción de experimentos: investigadores que necesiten replicar los resultados de la línea temprana de Outlier pueden cargar este checkpoint con la versión adecuada de transformers y el código personalizado incluido en el repositorio.
- Estudio de cuantización ternaria: sirve como referencia para analizar el impacto de pesos de 1 bit y arquitecturas MoE superpuestas sobre un modelo base de 7B, comparando calidad frente al Qwen2.5-7B-Instruct original.
- Inferencia local en Mac para pruebas de concepto: los pesos ternarios permiten ejecutar el modelo en equipos Apple Silicon con memoria unificada, útil para prototipos de asistentes conversacionales sin conexión.
- Docencia y formación: como ejemplo didáctico de arquitecturas MoE dispersas y técnicas de overlay en modelos open source.
- Evaluación comparativa de linajes: permite contrastar la evolución de la familia Outlier frente a los modelos sucesores (Nano 4B, Core 27B) en tareas de generación de texto.
- Archivado histórico: conservación del artefacto para auditoría de versiones y trazabilidad de la línea de investigación del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks verificados en la información disponible. La model card indica explícitamente que las cifras mencionadas en revisiones anteriores proceden de experimentos internos y no de las pruebas de release oficiales, por lo que no se incluyen aquí.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el recuento real de parámetros (22,8B) y el tamaño del repositorio (60,9 GB) sugieren que la inferencia completa requiere hardware de gama alta o almacenamiento en disco con carga parcial.
- GPU recomendadas: no disponible. El modelo está orientado a Apple Silicon (tags `apple-silicon`, `mac`, `on-device`), por lo que se espera su uso principal en Mac con memoria unificada.
- ¿Cabe en GPU de consumo? No confirmado. Los pesos ternarios/1-bit podrían reducir la huella, pero no se documenta el tamaño efectivo en memoria tras la cuantización.
- Opciones de despliegue: transformers con `custom_code` (requiere `trust_remote_code=True`); text-generation-inference (tag `text-generation-inference`); compatible con endpoints (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Outlier-10B-V3.2 | 22,8B (según safetensors) | no disponible | Apache 2.0 | Archivado / superseded |
| Qwen2.5-7B-Instruct (base) | 7B | 32.768 tokens (estándar de la familia) | Apache 2.0 | Activo |
| Outlier Core 27B | 27B (nominal) | no disponible | no disponible | Activo (tier por defecto) |
| Outlier Nano 4B | 4B (nominal) | no disponible | no disponible | Activo (tier de entrada) |

La comparación directa con el modelo base Qwen2.5-7B-Instruct es la más informativa: Outlier-10B-V3.2 añade capas MoE y cuantización ternaria sobre el mismo transformer, a costa de un recuento de parámetros muy superior y de un estado de mantenimiento archivado.

## Limitaciones y advertencias

- Modelo archivado y sustituido: el autor recomienda no usarlo en producción y dirigirse a la línea v1.8.
- Los resultados citados en revisiones previas de la model card son provisionales y no verificados.
- Requiere `custom_code` y `trust_remote_code=True`, lo que implica ejecutar código remoto del autor; riesgo de seguridad en entornos productivos.
- Discrepancia entre el nombre comercial (10B) y el recuento real de parámetros (22,8B), lo que complica la planificación de recursos.
- No se documentan datos de entrenamiento, sesgos, tasas de alucinación ni evaluaciones de seguridad.
- El soporte de tool calling, agentes y modos de razonamiento no está confirmado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin garantías, su idoneidad para producción es cuestionable.
- Los enlaces de la búsqueda web apuntan a outlier.ai (red de expertos para entrenamiento de IA) y a un sitio de apuestas, no relacionados con este modelo; no deben confundirse con la documentación del autor.

## Enlaces

- [Hugging Face: Outlier-Ai/Outlier-10B-V3.2](https://huggingface.co/Outlier-Ai/Outlier-10B-V3.2)
- [Outlier Nano 4B](https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit)
- [Outlier Lite 9B](https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit)
- [Outlier Quick 26B](https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit)
- [Outlier Core 27B](https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit)
- [Outlier Vision 35B-A3B](https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit)
- [DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit)
- [Qwen3-Coder-30B-A3B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit)
- [Sitio del autor](https://outlier.host/)
