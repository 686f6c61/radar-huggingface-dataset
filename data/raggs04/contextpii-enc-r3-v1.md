# Raggs04/contextpii-enc-r3-v1

## Resumen

contextpii-enc-r3-v1 es un encoder de clasificación de tokens (token classification) publicado por el usuario Raggs04 en Hugging Face, afinado a partir de microsoft/deberta-v3-large. Su tarea es etiquetar fragmentos de información personal identificable (PII) en un contexto y, además, marcar su relevancia respecto a una pregunta del usuario mediante cinco etiquetas: `O`, `B-LOW`, `I-LOW`, `B-HIGH` e `I-HIGH`.

El modelo se emplea en tiempo de inferencia dentro de una submission de competición denominada ContextPII. La entrada esperada es un par formado por `[TRACK] question` y el contexto, procesado en ventanas de 512 tokens con un desplazamiento (stride) de 128, según el fichero `contextpii_config.json` incluido en el repositorio.

Es relevante como pieza reutilizable para pipelines de detección de PII con conciencia de relevancia, aunque el repositorio contiene únicamente los pesos afinados: no se publican datos de entrenamiento, código de entrenamiento ni material de evaluación. El repositorio está congelado en su primera revisión y cualquier actualización de pesos se publicará como un repositorio nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (fine-tune de microsoft/deberta-v3-large) |
| Parametros totales | 434.017.285 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con stride de 128 (según `contextpii_config.json`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 1.736.118.156 bytes) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-large (revisión `64a8c8ea`), un encoder transformer con 434 millones de parámetros basado en DeBERTa-v3, y se ha afinado para la tarea de token classification con cinco etiquetas orientadas a PII y relevancia (`O`, `B-LOW`, `I-LOW`, `B-HIGH`, `I-HIGH`). La entrada es un par de secuencias: `[TRACK] question` junto con el contexto, fragmentado en ventanas de 512 tokens con stride de 128 para cubrir contextos más largos que la ventana del encoder.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni sobre innovaciones técnicas adicionales. El repositorio incluye exclusivamente los pesos afinados, la configuración del modelo, la configuración específica de ContextPII y los ficheros del tokenizer; no se publican datos ni código de entrenamiento ni material de evaluación.

## Capacidades

- Etiquetado de tokens para detección de PII con distinción entre fragmentos de relevancia baja (`LOW`) y alta (`HIGH`).
- Procesamiento de pares pregunta-contexto mediante el prefijo `[TRACK]` en la pregunta.
- Manejo de contextos superiores a 512 tokens mediante ventanas deslizantes con stride de 128.
- Salida compatible con el pipeline `token-classification` de la librería transformers.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Redacción de PII en logs y trazas: el modelo permite localizar spans de datos personales en textos de contexto antes de almacenarlos o exportarlos, aplicando después una máscara o seudonimización sobre los fragmentos etiquetados como `LOW` o `HIGH`.
- Filtrado previo en sistemas de recuperación aumentada (RAG): al recibir una pregunta y los documentos recuperados, el etiquetado `HIGH`/`LOW` ayuda a decidir qué fragmentos con datos personales son relevantes para la consulta y deben tratarse con controles adicionales.
- Cumplimiento de protección de datos en pipelines documentales: integrado como paso de preprocesado en un flujo de ingesta, permite marcar automáticamente PII antes de que los documentos entren en un índice o en un almacén compartido.
- Anonimización de datasets de evaluación: el modelo puede etiquetar conversaciones o contextos de benchmark para sustituir identificadores personales antes de publicar el conjunto.
- Moderación y auditoría de contenidos: en plataformas que revisan textos aportados por usuarios, el modelo sirve para señalar fragmentos con datos personales y priorizar su revisión humana.
- Enrutado de consultas sensibles: en un asistente interno, el etiquetado de relevancia `HIGH` sobre PII permite derivar automáticamente ciertas preguntas a un canal seguro o a un humano antes de responder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,7 GB solo de pesos (el fichero `model.safetensors` ocupa 1.736.118.156 bytes), más el overhead de activaciones y del tokenizer al procesar ventanas de 512 tokens.
- VRAM estimada en FP16/BF16: alrededor de 0,9 GB de pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP32 con batch pequeño; A100, H100, L40S o RTX 4090 para lotes grandes y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070 y superiores) usando FP16.
- Opciones de despliegue: transformers con pipeline `token-classification`, servidores de inferencia compatibles con transformers (por ejemplo TGI o endpoints de Hugging Face), y exportación a ONNX; no se documenta soporte específico de llama.cpp u Ollama por tratarse de un encoder.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raggs04/contextpii-enc-r3-v1 | 434.017.285 | Ventanas de 512 tokens, stride 128 | Token classification (PII + relevancia) | MIT | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| microsoft/deberta-v3-large | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Modelo base encoder | MIT | Hugging Face |
| Otros detectores de PII basados en encoders | no disponible | no disponible | Token classification (PII) | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye datos de entrenamiento, código de entrenamiento ni material de evaluación, lo que impide reproducir el proceso o auditar la composición del dataset.
- No se documentan idiomas soportados; la detección de PII en idiomas distintos del usado en el entrenamiento no está garantizada.
- No hay benchmarks publicados, por lo que el rendimiento en precisión y recall sobre PII no puede verificarse a partir de la información disponible.
- Riesgo de alucinación de etiquetas: al ser un modelo de clasificación de tokens, puede marcar como PII fragmentos que no lo son o pasar por alto entidades personales, especialmente en formatos poco frecuentes.
- La ventana de 512 tokens obliga a fragmentar contextos largos con stride 128, lo que puede partir entidades en los límites de ventana y requerir postprocesado para fusionar spans.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las obligaciones derivadas del modelo base microsoft/deberta-v3-large, también MIT.
- El repositorio está congelado en su primera revisión; las mejoras se publicarán en repositorios nuevos, por lo que conviene fijar la revisión concreta en producción.
- Con 0 descargas y 0 likes en el momento de la consulta, se trata de un modelo sin validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Raggs04/contextpii-enc-r3-v1
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
