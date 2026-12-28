# PGRG/Ling-3.0-tiny-FinQA-Alpha0.3-step150

## Resumen

Ling-3.0-tiny-FinQA-Alpha0.3-step150 es un ajuste fino (fine-tuning) del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face el 25 de diciembre de 2026. Se trata de un checkpoint intermedio de un proceso de entrenamiento orientado a tareas financieras de pregunta-respuesta, concretamente evaluado sobre FinQA, con datos de entrenamiento denominados MMOPD Finance. El ajuste consiste en una mezcla de direcciones Adam de prompt y respuesta con un peso de prompt de 0,3, tras 150 pasos de entrenamiento con tasa de aprendizaje 1e-6 y semilla 42.

El modelo conserva la arquitectura del base, etiquetada como `bailing_hybrid` en los metadatos del Hub, con 7.893.392.800 parámetros totales segun los metadatos de pesos completos. El repositorio ocupa 15,8 GB e incluye pesos en safetensors organizados en cuatro shards estándar, además de archivos `rank_shards/` originales. La licencia declarada es MIT.

Su relevancia es limitada pero acotada: se trata de un checkpoint experimental de solo 150 pasos, con 50 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse una instantánea de investigación más que un modelo listo para producción. Resulta útil para quienes quieran reproducir o continuar el ajuste sobre FinQA o comparar el efecto de la mezcla de direcciones Adam con peso 0,3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (según tag del Hub; detalles internos no disponibles) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 con 59 tensores FP32 preservados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuatro shards estándar en la raíz y archivos `rank_shards/rank-{0..3}.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base inclusionAI/Ling-3.0-tiny, identificado en los metadatos del Hub con el tag `bailing_hybrid`. No se proporciona en la información disponible el detalle interno de capas, mecanismo de atención ni composición exacta del híbrido. El modelo tiene 7.893.392.800 parámetros de pesos completos según los metadatos del Hub.

El entrenamiento de este checkpoint se realizó sobre el modelo base con los siguientes hiperparámetros declarados en la model card: 150 pasos en esta etapa, tasa de aprendizaje 1e-6 y semilla 42. La técnica aplicada se describe como mezcla de direcciones Adam de prompt y respuesta con peso de prompt 0,3 (prompt weight 0.3). Los datos de entrenamiento corresponden a MMOPD Finance, con evaluación sobre FinQA. No se indica el número total de tokens ni la composición detallada del dataset. La precisión de inferencia es BF16, con 59 tensores FP32 preservados. Los pesos están destinados a inferencia y se publican digests SHA256 en `checksums.json`.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` del Hub.
- Ajuste específico para tareas de pregunta-respuesta sobre datos financieros (FinQA).
- Hereda las capacidades del modelo base inclusionAI/Ling-3.0-tiny, si bien no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento (thinking): no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Evaluación de investigación sobre FinQA: el checkpoint permite medir el efecto de 150 pasos de ajuste con mezcla de direcciones Adam (peso de prompt 0,3) frente al modelo base en la tarea de razonamiento numérico sobre informes financieros.
- Reproducción de experimentos de ajuste: al publicarse la semilla (42), la tasa de aprendizaje (1e-6) y los datos (MMOPD Finance), se puede replicar el entrenamiento y comparar resultados con otros checkpoints intermedios.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, sirve como inicialización para continuar el entrenamiento con más pasos o con datos adicionales.
- Prototipado de asistentes de análisis financiero: en entornos de investigación, puede usarse para generar respuestas a preguntas sobre estados financieros, siempre con validación humana.
- Verificación de integridad de pesos: los digests SHA256 en `checksums.json` permiten auditar la carga de pesos en pipelines internos de investigación.
- Comparación de estrategias de ajuste: útil para contrastar la técnica de mezcla de direcciones Adam con peso 0,3 frente a ajuste estándar sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona FinQA como tarea de evaluación de los datos de entrenamiento, pero no reporta métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,8 GB solo para pesos (7.893.392.800 parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 24 GB para una ejecución cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen limitado.
- En GPU de consumo: posible en RTX 4090 o RTX 3090 en BF16 con contexto corto; en tarjetas de 16 GB requeriría cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: la carga documentada usa Transformers con `trust_remote_code=True` y la revisión fijada del base (9a98e35fe1c9ee255f78dd64771c7ae15a799481) más `safetensors.torch.load_file` sobre los `rank_shards`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-FinQA-Alpha0.3-step150 | 7.893.392.800 | no disponible | sin métricas publicadas | MIT | Hugging Face (50 descargas, 0 likes) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de ~8B para QA financiero | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que este checkpoint deriva mediante ajuste fino. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de solo 150 pasos: no es un modelo final y su calidad puede ser inestable.
- Solo 50 descargas y 0 likes: sin validación comunitaria ni reportes de uso en producción.
- No se reportan métricas de FinQA ni de otros benchmarks, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación inherente a modelos de generación de texto, especialmente en dominios financieros donde los datos numéricos deben verificarse.
- Idiomas soportados no declarados: no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos financieros extensos.
- Requiere `trust_remote_code=True` y la revisión fijada del modelo base para cargar la configuración y el tokenizador; la model card recomienda revisar la implementación oficial antes de habilitar código remoto.
- Los pesos están pensados solo para inferencia; no se recomienda reanudar entrenamiento sin revisar el formato de shards.
- Licencia MIT: permite uso comercial, pero la ausencia de benchmarks y de validación hace desaconsejable su uso en producción sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-FinQA-Alpha0.3-step150
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión fijada del base: 9a98e35fe1c9ee255f78dd64771c7ae15a799481
