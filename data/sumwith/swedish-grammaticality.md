# Sumwith/swedish-grammaticality

## Resumen

Swedish grammaticality es un modelo de clasificación de secuencias (scoring de gramaticalidad) para sueco, desarrollado por el usuario Sumwith. Se trata de un fine-tune de AI-Sweden-Models/ModernBERT-base, el encoder ModernBERT preentrenado por AI Sweden, adaptado para emitir un único logit que, tras aplicar sigmoid, produce una puntuación entre 0 y 1 donde los valores altos indican texto más gramatical. El modelo tiene 149.605.633 parámetros y una ventana máxima de 512 tokens.

El problema que resuelve es la evaluación automática de corrección gramatical en sueco, una tarea relevante para sistemas de corrección de textos de estudiantes, filtrado de datos de entrenamiento y evaluación de generadores en lenguas de menor recursos. Se entrenó sobre un subconjunto fijo de 10.000 filas del corpus DaLAJ-GED 2.0, incluyendo 289 variantes combinadas de errores de aprendices.

Su relevancia actual radica en que aplica la arquitectura ModernBERT a una tarea concreta de la lengua sueca con una licencia permisiva (Apache 2.0) y un coste de inferencia bajo: según la model card, procesa unas 251 muestras por minuto en CPU (Intel Core i5-13420H, cuatro hilos), frente a las 124 del baseline del organizador. No obstante, el propio autor advierte que las puntuaciones están pensadas para ranking y que la evidencia sobre distancias numéricas entre puntuaciones es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), cabeza de clasificación de secuencia con un logit |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16 según repo; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | AI-Sweden-Models/ModernBERT-base (revision 0bf738233da3c1bd32bc88cdbeb2c2c01dbac0eb) |
| Tarea | text-classification (scoring de gramaticalidad, salida sigmoide 0-1) |
| Dataset de entrenamiento | Sumwith/swedish-grammaticality-data (10.000 filas de DaLAJ-GED 2.0) |
| Tamano del repositorio | 0.6 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT-base con una cabeza de clasificación de secuencia que emite un único logit. ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), atención lineal alternada y mayor eficiencia en contextos largos, aunque en esta ficha no se dispone del detalle de configuración interna del checkpoint base. La salida debe interpretarse aplicando una única sigmoid sobre el logit.

El fine-tune se realizó sobre una muestra fija de 10.000 filas preparadas de DaLAJ-GED 2.0, incluyendo 289 variantes combinadas de errores de aprendices. Se usó entropía cruzada binaria con logits, semilla 42, una época, batch size 16 y learning rate 2e-5. La regla de desarrollo predefinida seleccionó el checkpoint binario tras empatar ambos fine-tunes en 12/12 tripletes de severidad. No se documenta uso de RLHF ni DPO, algo esperable en un modelo discriminativo de este tamano.

## Capacidades

- Puntuación de gramaticalidad de texto sueco: devuelve un valor entre 0 y 1 tras sigmoid, útil para ranking de frases o pasajes.
- Clasificación binaria implícita: el checkpoint seleccionado es el binario, por lo que puede usarse como detector gramatical/no gramatical con umbral ajustable.
- Procesamiento de pasajes completos: la CLI del autor puntúa pasajes enteros, aunque el truncado se aplica a 512 tokens.
- Evaluación de textos de aprendices: el entrenamiento cubre principalmente frases de aprendices y material instruccional.
- No soporta tool calling, function calling ni razonamiento multi-turno: es un modelo discriminativo, no generativo.
- No tiene capacidades multimodales (visión, audio) ni modo thinking.
- Multilingüismo limitado: solo sueco.

## Casos de uso

- Corrección de textos de estudiantes de sueco: puntuar redacciones o ejercicios para priorizar qué frases requieren revisión humana, usando el score como señal de ranking.
- Filtrado de datos de entrenamiento: descartar frases mal formadas de corpus suecos antes de usarlos para preentrenar o ajustar modelos generativos.
- Evaluación de sistemas de generación en sueco: comparar la gramaticalidad de salidas de distintos modelos o versiones mediante el score agregado sobre un conjunto de prueba.
- Control de calidad en pipelines de traducción: detectar segmentos con baja puntuación gramatical tras la traducción automática al sueco y derivarlos a revisión.
- Herramientas de escritura asistida: integrar el scorer como componente ligero que marque oraciones sospechosas en editores o correctores, dado su bajo coste de inferencia en CPU.
- Investigación en lingüística de aprendices: analizar la distribución de scores sobre corpus de aprendices para estudiar patrones de error por nivel.
- Monitorización de contenido generado: en aplicaciones que producen texto sueco automáticamente, usar el score como filtro previo a la publicación.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto público de 120 ejemplos del organizador (mediana de tres ejecuciones, cuatro hilos, Intel Core i5-13420H, pesos locales):

| Predictor | Spearman | ROC-AUC | Muestras/min |
|---|---:|---:|---:|
| Baseline del organizador (rerun previo) | 0.528 | 0.783 | 124 |
| ModernBERT-base fine-tuneado, límite 512 tokens | 0.723 | 0.889 | 251 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable dado que es un modelo discriminativo específico de una tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 para los pesos (149,6 M de parámetros), con overhead adicional de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna; para lotes grandes, A100, H100 o L4 son adecuadas, aunque el modelo es pequeño y no las requiere.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también funciona en CPU con rendimiento aceptable (251 muestras/min según la model card en un i5-13420H con cuatro hilos).
- Opciones de despliegue: transformers (biblioteca nativa), Text Embeddings Inference (el repo incluye el tag text-embeddings-inference y endpoints_compatible); no se documentan pesos GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: mediana de 251 muestras/min en CPU según la model card, incluyendo arranque de proceso, carga de modelo, inferencia y escritura JSONL. No se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sumwith/swedish-grammaticality | 149,6 M | 512 tokens | Scoring de gramaticalidad en sueco | Apache 2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | no disponible en la información | no disponible en la información | Encoder base para sueco | no disponible en la información | Hugging Face |
| Baseline del organizador (DaLAJ-GED 2.0) | no disponible | no disponible | Scoring de gramaticalidad en sueco | no disponible | Referenciado en la model card |

No se dispone de datos suficientes para comparar con otros scorers de gramaticalidad en sueco ni con modelos multilingües equivalentes; la comparativa se limita a los elementos documentados en la información proporcionada.

## Limitaciones y advertencias

- Puede pasar por alto errores aislados de definitud y subestimar errores en oraciones tardías del pasaje.
- El truncado a 512 tokens implica que el contenido posterior se ignora; en pasajes largos la puntuación puede no reflejar la totalidad del texto.
- Los datos de entrenamiento cubren principalmente frases de aprendices y material instruccional, por lo que el dominio de aplicación es limitado.
- Las puntuaciones están pensadas para ranking; la evidencia sobre la distancia numérica entre scores es limitada, según el propio autor.
- Riesgo de sesgo hacia el registro de aprendices: textos formales, técnicos o literarios pueden recibir puntuaciones no calibradas.
- No se documentan evaluaciones de sesgo demográfico ni de robustez ante dominios fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en producción.
- Es un modelo solo para sueco; no debe usarse con otros idiomas.
- No es un modelo generativo: no corrige texto ni explica errores, solo puntúa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sumwith/swedish-grammaticality
- Dataset de entrenamiento: https://huggingface.co/datasets/Sumwith/swedish-grammaticality-data
- Código y paper: https://github.com/Krishna-Sumwith/swedish-grammaticality
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
