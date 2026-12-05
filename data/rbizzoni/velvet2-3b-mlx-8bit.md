# rbizzoni/Velvet2-3B-MLX-8bit

## Resumen

Velvet2-3B-MLX-8bit es una conversión no oficial al formato MLX con cuantización de 8 bits del modelo AlmawaveLabs/Velvet2-3B, desarrollado originalmente por Almawave Labs. La conversión la firma el usuario rbizzoni y está pensada para ejecutar el modelo en Macs con Apple Silicon mediante `mlx-lm` o LM Studio. No se han modificado los pesos más allá de la cuantización: el tokenizer y la plantilla de chat se copian sin cambios del repositorio original.

El modelo base es un transformer de tipo Mistral con 3.887.792.640 parámetros totales, entrenado principalmente en italiano e inglés. Velvet2-3B se posiciona como un modelo conversacional y de generación de texto para el ecosistema italohablante, con soporte de tool calling en el modelo original (aunque no garantizado en esta conversión MLX).

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 4.000 millones de parámetros en hardware de consumo Apple (el autor lo convirtió en un MacBook M4), con un peso de repositorio de 4,1 GB. Es una opción práctica para prototipado local en italiano e inglés sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (según tags del repo) |
| Parametros totales | 3.887.792.640 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX, group size por defecto de mlx-lm) |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | Apache 2.0 (con restricciones de uso adicionales del modelo original) |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Los tags del repositorio indican que se trata de un transformer de la familia Mistral, y el autor de la conversión señala que Velvet2 utiliza su propio tokenizer, heredado de Velvet-14B, y no el tokenizer estándar de Mistral. Esta conversión concreta no introduce cambios en los pesos más allá de la cuantización a 8 bits realizada con `mlx_lm.convert` sobre la revisión `f36ebe942894130d86199d3abe70d0f7a7a4d446` del modelo original en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Para esos detalles hay que remitirse a la model card original de AlmawaveLabs/Velvet2-3B. La innovación técnica de este repositorio es exclusivamente la conversión a MLX para Apple Silicon, no el modelo en sí.

## Capacidades

- Generación de texto conversacional en italiano e inglés.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card incluye preguntas sobre la Constitución italiana).
- Soporte de plantilla de chat con roles system/user/assistant.
- Tool calling: el modelo original incluye plantilla y parser dedicados para vLLM (`tool_chat_template.jinja`, `tool_parser_plugin.py`), pero en esta conversión MLX no se usan, por lo que el tool calling puede no funcionar como se documenta en la card original.
- Capacidades multilingües limitadas a italiano e inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx-lm` o LM Studio en un Apple Silicon para probar flujos conversacionales en italiano sin GPU dedicada, aprovechando el formato MLX de 8 bits y los 4,1 GB de repositorio.
- Asistentes conversacionales en italiano: el modelo está entrenado para italiano e inglés, por lo que encaja en chatbots de atención al usuario en ese idioma ejecutados en local.
- Generación de texto y redacción asistida: tareas de resumen, reescritura o generación de borradores en italiano dentro de herramientas de escritorio en Mac.
- Educación y demostraciones: uso en entornos docentes o demos donde se necesita un LLM local de ~4B parámetros sin infraestructura cloud.
- Procesamiento por lotes en local: scripts con `mlx_lm.generate` para generar respuestas sobre conjuntos de prompts en máquinas Apple, útil para experimentación rápida.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de la cuantización 8-bit frente al BF16 original en tareas en italiano.
- Integración en apps macOS: al cargarse con `mlx-lm` desde Python, puede embeberse en aplicaciones de escritorio para Mac que requieran inferencia offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 4,1 GB en 8-bit; se recomienda al menos 6-8 GB de memoria unificada libre para cargar el modelo y generar con margen.
- Hardware objetivo: Macs con Apple Silicon (el autor lo convirtió en un MacBook M4). No está pensado para GPUs NVIDIA.
- GPU de consumo: no aplica en el sentido tradicional; en Apple Silicon cabe en equipos con 8 GB o más de memoria unificada, con más comodidad en 16 GB o superior.
- Opciones de despliegue: `mlx-lm` (CLI y API Python) y LM Studio con runtime MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Velvet2-3B-MLX-8bit | 3.887.792.640 | no disponible | MLX 8-bit | Apache 2.0 con restricciones adicionales | Conversión no oficial para Apple Silicon |
| AlmawaveLabs/Velvet2-3B | 3.887.792.640 | no disponible | BF16 safetensors | Apache 2.0 con restricciones adicionales | Modelo original, mayor calidad potencial, requiere más memoria |
| Modelos Mistral de ~3-4B | no disponible | no disponible | safetensors, GGUF | Apache 2.0 (según variante) | Alternativa genérica; no se dispone de datos comparativos en esta información |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Almawave; cualquier problema debe contrastarse con el modelo original.
- La cuantización a 8 bits puede reducir ligeramente la calidad de salida frente a los pesos BF16 originales.
- Tool calling probablemente no funcione en `mlx-lm` ni en LM Studio, ya que esas herramientas no usan la plantilla ni el parser dedicados del modelo original.
- Posible falso positivo del tokenizer: `transformers` puede avisar de un patrón regex incorrecto y sugerir `fix_mistral_regex=True`; el autor indica que el tokenizer de Velvet2 no es el de Mistral y no se modificó en la conversión.
- Idiomas limitados a italiano e inglés; no se garantiza un buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan evaluaciones de fidelidad factual.
- Restricciones de uso: además de Apache 2.0, la card original incluye términos de gobernanza y limitaciones para uso comercial e institucional y para el tratamiento de datos sensibles de salud, finanzas o administración pública sin las salvaguardas adecuadas. Esos términos se aplican también a esta conversión.
- No se dispone de información sobre sesgos conocidos ni sobre la longitud de contexto efectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rbizzoni/Velvet2-3B-MLX-8bit
- Modelo original: https://huggingface.co/AlmawaveLabs/Velvet2-3B
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Almawave: https://www.almawave.com/
- AlmawaveLabs en Hugging Face: https://huggingface.co/AlmawaveLabs
