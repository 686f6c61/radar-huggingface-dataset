# tadiecool29/STL-Stance-FullFT-UnNorm-afriteva_v2_base

## Resumen

STL-Stance-FullFT-UnNorm-afriteva_v2_base es un modelo de clasificación de posturas (stance detection) obtenido mediante ajuste fino completo (full fine-tuning) del modelo base castorini/afriteva_v2_base, un encoder-decoder de la familia T5 especializado en lenguas africanas. Lo desarrolla el usuario tadiecool29 y está orientado específicamente al amhárico, según las etiquetas de la model card.

El modelo resuelve la tarea de determinar la postura (a favor, en contra o neutral) respecto a un tema o afirmación en textos en amhárico. Con 428,85 millones de parámetros y un tamaño de repositorio de 0,9 GB, es un modelo compacto que puede desplegarse en hardware modesto. Su relevancia radica en cubrir una laguna: los sistemas de análisis de opinión y postura suelen estar centrados en inglés y otras lenguas mayoritarias, mientras que el amhárico cuenta con pocos recursos ajustados para esta tarea.

La información publicada es escasa: la model card fue generada automáticamente por el Trainer de Hugging Face y no documenta el conjunto de datos de entrenamiento ni los usos previstos. Los únicos datos de rendimiento disponibles son las métricas de evaluación declaradas por el autor: accuracy de 0,7332 y macro F1 de 0,7427 sobre el conjunto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia T5) |
| Parametros totales | 428.850.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | amhárico (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de castorini/afriteva_v2_base, un T5 adaptado a lenguas africanas, y se somete a un ajuste fino completo (no LoRA ni adaptadores) sobre un dataset no especificado. Los hiperparámetros documentados son: learning rate de 3e-4, batch total de 32 (batch de 8 con acumulación de gradiente de 4), optimizador AdamW fused con betas (0,9; 0,999), scheduler cosine con 300 pasos de warmup, 10 épocas, semilla 42 y label smoothing de 0,1. El entrenamiento se ejecutó con Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

La evolución del entrenamiento muestra una convergencia rápida: la pérdida de validación baja de 2,8253 en la época 1 a 1,8356 en la época 10, mientras que la accuracy sube de 0,3067 a 0,7332 y el macro F1 de 0,1222 a 0,7427. La mejora se estabiliza a partir de la época 6, con fluctuaciones mínimas en las épocas 7 a 10. El sufijo "UnNorm" del nombre sugiere que los datos de entrenamiento no fueron normalizados, aunque la model card no lo confirma. No se documentan innovaciones técnicas adicionales ni el número de tokens de entrenamiento.

## Capacidades

- Clasificación de posturas (stance detection) en textos en amhárico: determina la posición de un texto respecto a un tema o afirmación.
- Generación de texto condicionada (text2text-generation) por su arquitectura T5, aunque el ajuste está orientado a la tarea de clasificación.
- Procesamiento de textos en amhárico, gracias a la base afriteva_v2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas más allá del amhárico.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Análisis de opinión en redes sociales en amhárico: clasificar publicaciones como a favor, en contra o neutrales respecto a temas de actualidad, aprovechando el ajuste específico para stance detection.
- Monitorización de discurso público: procesar lotes de comentarios y noticias en amhárico para medir la polarización en torno a políticas o figuras públicas.
- Investigación en ciencias sociales: etiquetar corpus de amhárico para estudios de opinión con un modelo ligero que puede ejecutarse en una sola GPU.
- Moderación de contenido asistida: priorizar revisiones humanas identificando textos con postura marcada sobre temas sensibles.
- Análisis de campañas de comunicación: evaluar la recepción de mensajes en comunidades amháricoparlantes comparando la postura detectada antes y después de una campaña.
- Prototipado rápido de pipelines de NLP de bajo recurso: al ser un modelo de 0,43 mil millones de parámetros, permite iterar en local sin infraestructura dedicada.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados. Las únicas métricas disponibles son las declaradas por el autor en la model card sobre el conjunto de evaluación:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,8356 |
| Accuracy | 0,7332 |
| Macro F1 | 0,7427 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB (428,85 M de parámetros × 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 0,9 GB; en int8, unos 0,45 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe holgadamente en GPU consumer, incluidas las de gama de entrada.
- Opciones de despliegue: transformers (PyTorch), text-generation-inference (etiqueta endpoints_compatible), y exportación a ONNX o cuantización con herramientas estándar; llama.cpp/Ollama no están documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| STL-Stance-FullFT-UnNorm-afriteva_v2_base | 428,85 M | no disponible | Apache 2.0 | Ajuste específico para stance en amhárico; accuracy 0,7332 |
| castorini/afriteva_v2_base | no disponible | no disponible | no disponible | Modelo base multilingüe africano sin ajuste de stance |
| mT5-base | ~580 M | 512 tokens (típico) | Apache 2.0 | Multilingüe general, sin ajuste específico de stance |
| XLM-RoBERTa-base | ~278 M | 512 tokens | MIT | Encoder multilingüe, requiere ajuste para stance |

La comparación directa con alternativas ajustadas para stance en amhárico no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente "More information needed" en descripción, usos previstos y datos de entrenamiento; no se documenta la composición del dataset ni su procedencia.
- Riesgo de sesgos desconocido: al no documentarse los datos de entrenamiento, no puede evaluarse el sesgo de dominio, género o político.
- Riesgo de alucinación y errores de clasificación en textos ambiguos o de dominio distinto al de entrenamiento.
- El rendimiento declarado (accuracy 0,7332, macro F1 0,7427) procede de un único conjunto de evaluación no descrito; no hay validación externa.
- El soporte lingüístico se limita, según las etiquetas, al amhárico; su comportamiento en otras lenguas no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento.
- El nombre "UnNorm" sugiere datos sin normalizar, lo que puede afectar a la robustez ante variaciones de formato en la entrada.

## Enlaces

- Hugging Face: https://huggingface.co/tadiecool29/STL-Stance-FullFT-UnNorm-afriteva_v2_base
- Modelo base: https://huggingface.co/castorini/afriteva_v2_base
