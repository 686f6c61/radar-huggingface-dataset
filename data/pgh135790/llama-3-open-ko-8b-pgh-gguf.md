# pgh135790/Llama-3-Open-Ko-8B-pgh-gguf

## Resumen

Llama-3-Open-Ko-8B-pgh-gguf es una conversión a formato GGUF de un modelo de la familia Llama 3 de 8.000 millones de parámetros, publicada por el usuario pgh135790 en Hugging Face. Por el nombre se infiere que se trata de un ajuste fino del modelo Llama-3-Open-Ko-8B, una variante de Llama 3 orientada al coreano, aunque la model card no confirma explícitamente esta correspondencia ni detalla el proceso de ajuste.

El modelo se distribuye exclusivamente como archivo GGUF cuantizado en Q4_K_M, lo que lo hace directamente utilizable con llama.cpp y herramientas compatibles. El autor indica que el ajuste fino y la conversión se realizaron con Unsloth, una librería de entrenamiento optimizada que acelera el fine-tuning de modelos Llama.

La relevancia de esta ficha es limitada: se trata de una publicación sin descargas ni interacciones, sin licencia declarada, sin idiomas especificados y sin benchmarks. Sirve como ejemplo de conversión GGUF de un modelo Llama 3 de 8B para despliegue local, pero no debe considerarse una referencia consolidada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repo | 4,9 GB |
| Archivo incluido | llama-3-8b.Q4_K_M.gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder-only de la familia Llama 3, con 8.030.261.248 parámetros totales según los datos de safetensors asociados al repositorio. No se dispone de información sobre el número de capas, dimensiones ocultas, cabezas de atención ni longitud de contexto nativa, ya que la model card no incluye estos detalles.

El autor indica que el modelo fue ajustado (finetuned) y convertido a GGUF usando Unsloth. No se especifica el dataset de ajuste, el número de tokens de entrenamiento, la composición de los datos, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El nombre del modelo sugiere una adaptación al coreano sobre Llama-3-Open-Ko-8B, pero esta correspondencia no está confirmada en la información disponible.

## Capacidades

- Generación de texto en formato conversacional, heredada de la familia Llama 3.
- Compatibilidad con llama.cpp mediante el flag `--jinja` para el manejo de plantillas de chat.
- Soporte de tool calling y function calling solo en la medida en que lo herede el modelo base; no documentado.
- Capacidades multilingües no confirmadas; el nombre sugiere orientación al coreano, pero no hay verificación.
- Sin capacidades de visión, audio ni modo de razonamiento explícito documentadas.
- No se documenta soporte de agentes ni razonamiento multi-paso específico.

## Casos de uso

- Despliegue local en estaciones de trabajo: el archivo Q4_K_M de aproximadamente 4,9 GB permite ejecutar el modelo en GPU de consumo con 8 GB o más de VRAM usando llama.cpp.
- Prototipado rápido de asistentes conversacionales: la integración con `llama-cli` y la plantilla Jinja facilitan pruebas de chat multi-turno sin infraestructura adicional.
- Experimentación con modelos Llama 3 ajustados: útil para investigadores que quieran evaluar variantes comunitarias de Llama 3 de 8B en tareas específicas.
- Evaluación de pipelines de conversión GGUF con Unsloth: sirve como referencia para reproducir el flujo de fine-tuning y cuantización.
- Generación de texto offline en entornos sin conectividad: al ser un archivo GGUF autocontenido, puede ejecutarse en máquinas aisladas.
- Pruebas de integración con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere uso en servicios de inferencia que aceptan el formato, aunque no se detalla cuáles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para el archivo Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y potencialmente Ollama u otros runners compatibles con GGUF; no se documenta vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-Open-Ko-8B-pgh-gguf | 8.030 M | no disponible | GGUF Q4_K_M | no disponible | Hugging Face |
| Llama 3 8B (Meta) | 8.030 M | 8.192 tokens | safetensors, GGUF | Llama 3 Community License | Hugging Face, Meta |
| Llama 3.1 8B (Meta) | 8.030 M | 131.072 tokens | safetensors, GGUF | Llama 3.1 Community License | Hugging Face, Meta |

La comparativa se limita a la familia Llama 3 por falta de datos verificables sobre el ajuste concreto; no se dispone de información sobre rendimiento comparado.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor o asumir la licencia del modelo base Llama 3.
- Sin benchmarks ni evaluaciones publicadas: el rendimiento real es desconocido.
- Sin idiomas documentados: la orientación al coreano es una inferencia del nombre, no una confirmación.
- Riesgo de alucinación inherente a los modelos Llama 3 de 8B, no mitigado ni documentado.
- Publicación con cero descargas y cero interacciones: no hay evidencia de validación por la comunidad.
- Un único archivo cuantizado (Q4_K_M): no hay opciones de mayor precisión (Q8, FP16) en el repositorio.
- La model card menciona `llama-mtmd-cli` para modelos multimodales, lo que puede ser un residuo de plantilla y no implica capacidades de visión reales.
- Fecha de creación futura (2026-12-07) en los metadatos: posible error de marcado temporal.

## Enlaces

- [Hugging Face: pgh135790/Llama-3-Open-Ko-8B-pgh-gguf](https://huggingface.co/pgh135790/Llama-3-Open-Ko-8B-pgh-gguf)
- [Unsloth (GitHub)](https://github.com/unslothai/unsloth)
- [llama.cpp (GitHub)](https://github.com/ggerganov/llama.cpp)
