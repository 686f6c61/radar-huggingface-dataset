# vikasghodke/MiniLMv2-goemotions-v2-onnx

## Resumen

MiniLMv2-goemotions-v2-onnx es un modelo de clasificación de texto multietiqueta especializado en la detección de emociones en textos cortos en inglés. Se trata de un destilado de la familia MiniLMv2 (concretamente MiniLMv2-L6-H384, destilado a su vez de RoBERTa-Large) afinado sobre el conjunto de datos go_emotions y exportado a formato ONNX con cuantización int8 para inferencia eficiente en CPU. El autor del repositorio aquí descrito, vikasghodke, publica un espejo sin cambios del modelo original de minuva, mantenido para que las herramientas en navegador de quietchip.com sigan funcionando.

La relevancia del modelo reside en su reducido tamaño (aproximadamente 30 millones de parámetros) combinado con un rendimiento aceptable en la tarea de clasificación emocional, lo que lo hace apto para despliegues ligeros en entornos con recursos limitados o incluso en el navegador mediante ONNX Runtime Web. No es un modelo generativo: no produce texto, sino que asigna puntuaciones de probabilidad a un conjunto predefinido de etiquetas emocionales.

El modelo se distribuye bajo licencia Apache 2.0, soporta únicamente inglés y está pensado para pipelines de clasificación de texto de una sola pasada, no para conversaciones multi-turno ni razonamiento complejo. Su contexto efectivo de trabajo es de 256 tokens, suficiente para frases y párrafos cortos típicos de redes sociales o mensajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2-L6-H384, 6 capas, destilado de RoBERTa-Large) |
| Parametros totales | ~30 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | int8 (modelo ONNX cuantizado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_optimized_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de 6 capas con dimensión oculta de 384 (MiniLMv2-L6-H384), destilado originalmente de RoBERTa-Large. Sobre esta base, se realizó un fine-tuning para clasificación multietiqueta de emociones utilizando el dataset go_emotions, empleando como modelo profesor a tasinhoque/text-classification-goemotions (aproximadamente 355 millones de parámetros). El proceso es por tanto una destilación de conocimiento desde un modelo mayor hacia uno mucho más pequeño, seguida de exportación a ONNX y cuantización a int8.

Los hiperparámetros de entrenamiento documentados son: learning rate de 6e-05, batch size de 64 tanto en entrenamiento como en evaluación, semilla 42, optimizador Adam con betas (0.9, 0.999) y epsilon 1e-08, y scheduler lineal. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de go_emotions en configuración "simplified". No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de texto multietiqueta: asigna una o varias etiquetas emocionales a un texto corto en inglés.
- Detección de emociones del conjunto go_emotions (27 emociones más neutral, según la configuración estándar del dataset).
- Inferencia optimizada en CPU mediante ONNX Runtime (proveedor CPUExecutionProvider) y también en GPU (CUDAExecutionProvider).
- Despliegue ligero en navegador o en servidores de bajos recursos gracias a la cuantización int8.
- Integración con la librería transformers a través de Optimum (ORTModelForSequenceClassification) y con pipelines de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidad multilingüe: no disponible (solo inglés).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento y emoción en redes sociales: el modelo clasifica mensajes cortos (hasta 256 tokens) en emociones como ira, alegría o tristeza, adecuado para monitorización de opinión pública en tiempo real con bajo coste computacional.
- Moderación de comunidades online: permite detectar tono emocional negativo (ira, disgusto) en comentarios para priorizar revisiones humanas, gracias a su inferencia rápida en CPU.
- Enrutamiento de tickets de soporte: clasificar la emoción del cliente en un correo o mensaje entrante para derivarlo al equipo adecuado o activar protocolos de empatía, usando el pipeline de transformers con ORTModelForSequenceClassification.
- Análisis de feedback de producto: procesar reseñas y encuestas abiertas extrayendo la emoción dominante por ítem, integrándolo en dashboards analíticos con lotes de 16 textos (batch_size documentado).
- Investigación en psicología computacional: etiquetar corpus de texto con emociones go_emotions para estudios de conducta o validación de teorías afectivas, aprovechando que el modelo es un destilado ligero y reproducible.
- Herramientas interactivas en navegador: el propio repositorio se mantiene para que las utilidades de quietchip.com funcionen, lo que demuestra su viabilidad para inferencia ONNX en el cliente sin backend.
- Preprocesamiento en pipelines de NLP más grandes: usar las puntuaciones emocionales como features de entrada para modelos posteriores (por ejemplo, sistemas de recomendación sensibles al estado de ánimo).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index), no verificados de forma independiente:

| Modelo | Parámetros | Conjunto | F1 |
|---|---|---|---|
| Profesor: tasinhoque/text-classification-goemotions | 355M | Validación | 0.514252 |
| Estudiante: MiniLMv2-goemotions-v2-onnx | 30M | Validación | 0.4780 |
| Profesor: tasinhoque/text-classification-goemotions | 335M | Test | 0.501937 |
| Estudiante: MiniLMv2-goemotions-v2-onnx | 30M | Test | 0.482 |

El model-index oficial reporta un F1 de 0.482 en el split de test de go_emotions (configuración simplified, tarea multilabel_classification). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, algo lógico dado que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantización int8; el modelo de ~30M de parámetros ocupa aproximadamente 30-60 MB en disco y una fracción similar en memoria.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son más que suficientes, aunque el modelo está optimizado para CPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos móviles o navegador.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider), Optimum con transformers, pipeline de Hugging Face, y servidor FastAPI de referencia en el repositorio fast-nlp-text-emotion.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño y la cuantización int8, se espera latencia de milisegundos por lote en CPU, pero no se aportan cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniLMv2-goemotions-v2-onnx (este) | ~30M | 256 | Clasificación de emociones (go_emotions) | Apache 2.0 | Hugging Face (espejo de minuva) |
| tasinhoque/text-classification-goemotions (profesor) | ~355M | no disponible | Clasificación de emociones (go_emotions) | no disponible | Hugging Face |
| minuva/MiniLMv2-goemotions-v2 (original, sin ONNX) | ~30M | 256 | Clasificación de emociones (go_emotions) | Apache 2.0 | Hugging Face |

El modelo profesor obtiene un F1 ligeramente superior (0.514 en validación, 0.502 en test) a costa de ser más de diez veces mayor. El modelo original de minuva es funcionalmente idéntico a este espejo, pero en formato PyTorch en lugar de ONNX cuantizado. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación aportada.

## Limitaciones y advertencias

- Solo soporta inglés; cualquier texto en otro idioma producirá predicciones poco fiables.
- Ventana de contexto limitada a 256 tokens; textos más largos se truncan, lo que puede perder información emocional relevante.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o con emociones mixtas.
- Sesgos potenciales heredados del dataset go_emotions (predominantemente inglés y de redes sociales), que pueden no representar otros dominios o registros.
- El modelo es un espejo sin cambios del original de minuva; el mantenimiento y la responsabilidad técnica recaen en el autor original.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar la atribución al autor original.
- No apto para producción crítica sin validación adicional: el F1 de 0.482 en test es moderado y los resultados no están verificados de forma independiente.
- No es un modelo generativo ni conversacional; no debe usarse para tareas de razonamiento, código o diálogo.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/vikasghodke/MiniLMv2-goemotions-v2-onnx
- Modelo original ONNX: https://huggingface.co/minuva/MiniLMv2-goemotions-v2-onnx
- Modelo original sin ONNX: https://huggingface.co/minuva/MiniLMv2-goemotions-v2
- Modelo base MiniLMv2-L6-H384: https://huggingface.co/nreimers/MiniLMv2-L6-H384-distilled-from-RoBERTa-Large
- Dataset go_emotions: https://huggingface.co/datasets/go_emotions
- Modelo profesor: https://huggingface.co/tasinhoque/text-classification-goemotions
- Repositorio de despliegue FastAPI: https://github.com/minuva/fast-nlp-text-emotion
- Optimum (ONNX Runtime): https://github.com/huggingface/optimum
