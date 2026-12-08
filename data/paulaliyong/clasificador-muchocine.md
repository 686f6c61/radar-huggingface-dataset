# paulaliyong/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto obtenido mediante fine-tuning de mrm8488/electricidad-base-discriminator, un transformer de tipo Electra entrenado originalmente en castellano. Lo publica el usuario paulaliyong en Hugging Face y su propósito, a juzgar por el nombre, es clasificar textos relacionados con la cartelera de cine (la web MuchoCine), aunque la model card no documenta explícitamente la tarea ni las etiquetas de salida.

El modelo tiene 109.854.725 parámetros y se distribuye en formato safetensors a través de la librería transformers, con un repositorio de 1,3 GB. Está etiquetado como text-classification y es compatible con los endpoints de inferencia de Hugging Face. Su relevancia es limitada: se trata de un fine-tuning pequeño, con 49 descargas y ningún "like", sin licencia declarada ni idiomas especificados, y con una model card generada automáticamente por el Trainer que deja sin completar las secciones de descripción, usos previstos y datos de entrenamiento.

La información disponible permite reconstruir el procedimiento de entrenamiento (3 épocas, batch de 64, learning rate 5e-5, optimizador AdamW fused) y el rendimiento declarado en validación (accuracy de 0,9965 y loss de 0,0204), pero no la naturaleza exacta del dataset ni el esquema de clases. Cualquier evaluación seria de este modelo requiere inspeccionar el repositorio y el tokenizer para determinar las etiquetas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Electra suele usar 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponibles (el modelo base es de castellano, pero no se declara formalmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mrm8488/electricidad-base-discriminator, un Electra base en castellano. Electra es una arquitectura de transformer encoder entrenada con un objetivo de detección de tokens reemplazados (replaced token detection), en la que un generador pequeño corrompe tokens y un discriminador aprende a identificar cuáles son originales. El checkpoint base conserva la torre del discriminador, que es la que se reutiliza aquí como encoder para clasificación con una cabeza sobre el token [CLS].

El entrenamiento se realizó con el Trainer de transformers (versión 5.26.0, PyTorch 2.11.0+cu128, Datasets 5.2.0, Tokenizers 0.23.3) durante 3 épocas, con batch de 64, learning rate 5e-5, scheduler lineal, semilla 42 y AdamW fused con betas (0,9; 0,999) y epsilon 1e-8. El dataset de entrenamiento aparece como "None" en la model card, por lo que no se conoce su composición ni su tamaño; el número de pasos registrados (1962 al final de la época 3) sugiere un conjunto de entrenamiento de aproximadamente 41.800 ejemplos si el batch efectivo fue de 64, pero este cálculo es una inferencia y no un dato confirmado. No se documenta RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, con una cabeza de clasificación sobre el encoder Electra.
- Dominio probable: cine y cartelera, a juzgar por el nombre del modelo; las clases concretas no están documentadas.
- No soporta generación de texto, razonamiento libre, código ni matemáticas: es un encoder discriminativo, no un modelo generativo.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingües: no declaradas; el modelo base es de castellano, pero el fine-tuning no especifica idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de reseñas de cine: el modelo puede asignar una etiqueta a críticas o comentarios de películas, aprovechando el fine-tuning sobre un corpus presumiblemente de MuchoCine; es adecuado por su bajo coste de inferencia (110 M de parámetros) y su accuracy declarada en validación.
- Moderación de comentarios en foros de cine: clasificar comentarios como válidos o no válidos en un foro, con un modelo pequeño que cabe en CPU y responde en milisegundos.
- Etiquetado de sentimiento o género cinematográfico: si las clases del fine-tuning corresponden a sentimiento o género, se puede usar para enriquecer catálogos de películas; requiere verificar primero el esquema de etiquetas en el repositorio.
- Filtrado previo en pipelines de recomendación: usar la probabilidad de la clase como señal auxiliar para ordenar o filtrar reseñas antes de pasarlas a un modelo mayor.
- Análisis de opiniones de usuarios en una web de cartelera: procesar en lote miles de comentarios con un throughput alto gracias al tamaño reducido del modelo.
- Prototipado rápido de clasificadores en castellano: servir como línea base para comparar con otros fine-tunings de Electra o BETO en tareas de clasificación de texto en español.

## Benchmarks y rendimiento

La model card declara resultados en el conjunto de evaluación, aunque el model-index oficial está vacío. Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Loss de validacion | 0,0204 |
| Accuracy de validacion | 0,9965 |
| Loss de validacion (epoca 1) | 0,0877 |
| Accuracy de validacion (epoca 1) | 0,9779 |
| Loss de validacion (epoca 2) | 0,0372 |
| Accuracy de validacion (epoca 2) | 0,9933 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. La accuracy de 0,9965 debe interpretarse con cautela: sin conocer el dataset ni el reparto train/validation, puede reflejar un problema sencillo o un posible solapamiento entre conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (110 M de parámetros × 4 bytes), más activaciones y overhead; en la práctica, menos de 2 GB.
- VRAM estimada en fp16: alrededor de 0,22 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencias de milisegundos por muestra. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con pipeline de text-classification, TGI (Text Generation Inference no aplica; para clasificación se puede usar el endpoint de Hugging Face), ONNX Runtime, o exportación a TorchScript. llama.cpp y Ollama no aplican porque el modelo no es generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en batch en CPU y sub-milisegundo por muestra en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,9 M | no disponible | Clasificacion de texto (cine) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 (tipico en Electra) | Modelo base Electra en castellano | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 | Modelo base BERT en castellano | no disponible | Hugging Face |

La comparación directa con alternativas de la misma tarea no es posible porque no se conocen las clases ni el dataset de este fine-tuning. Frente a los modelos base, la diferencia es que aquí hay una cabeza de clasificación entrenada, mientras que los otros requieren fine-tuning adicional.

## Limitaciones y advertencias

- La model card está generada automáticamente e incompleta: no documenta la tarea, las etiquetas, el dataset ni los usos previstos.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; hay que contactar con el autor antes de usarlo en producción.
- No se declaran idiomas soportados; aunque el modelo base es de castellano, el fine-tuning podría estar sesgado hacia el registro de las reseñas de MuchoCine.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- La accuracy de 0,9965 en validación no es extrapolable a otros dominios ni a otros conjuntos de datos; sin conocer el dataset, no se puede descartar sobreajuste o fuga de datos.
- Sesgos conocidos: no documentados; al entrenarse sobre reseñas de cine, puede heredar sesgos de género, nacionalidad o gustos del corpus original.
- Limitación de contexto: si el modelo base usa 512 tokens, los textos más largos se truncan; no se confirma en la información disponible.
- El repositorio tiene 49 descargas y ningún "like", lo que indica escasa validación por parte de la comunidad.
- Para producción, conviene verificar el tokenizer, el esquema de etiquetas y el rendimiento en un conjunto propio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulaliyong/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
