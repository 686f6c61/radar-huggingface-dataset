# noodcon/UnSinic-1B

## Resumen

UnSinic-1B es un ajuste fino mediante LoRA del modelo openbmb/MiniCPM5-1B, desarrollado por el usuario noodcon. El objetivo declarado es "desinicizar" el comportamiento del modelo base, es decir, alinear sus respuestas con lo que el autor denomina "valores occidentales", entrenando sobre el dataset propio noodcon/Western-values durante 3 épocas. La inspiración metodológica citada es NousResearch/Arete-27B.

Se trata de un modelo de 1.080.632.832 parámetros (aproximadamente 1,08 mil millones), orientado a generación de texto conversacional y publicado bajo licencia Apache 2.0. El repositorio ocupa 0,7 GB e incluye pesos en formato GGUF, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

Su relevancia es acotada pero específica: sirve como ejemplo de ajuste de alineación sobre un modelo pequeño de origen chino, y como caso de estudio de cómo un SFT breve con un dataset ideológico puede modificar el comportamiento de un modelo de 1B. No obstante, la documentación publicada es mínima y no incluye datos de evaluación, por lo que cualquier uso en producción debe considerar esa ausencia de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B; detalles no disponibles) |
| Parámetros totales | 1.080.632.832 (~1,08 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo incluye pesos en este formato); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tamaño del repo 0,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B, un transformer de aproximadamente 1,08 mil millones de parámetros. Sobre esa base, el autor aplicó un ajuste fino con LoRA durante 3 épocas sobre el dataset noodcon/Western-values. No se especifican en la model card el rango del LoRA, la tasa de aprendizaje, el tamaño efectivo del batch ni el número de tokens de entrenamiento. Tampoco se detalla la composición del dataset más allá de su nombre y de la etiqueta "western-values".

No se documenta el uso de RLHF, DPO ni ninguna otra etapa de alineación posterior al SFT. La innovación declarada es puramente de alineación conductual: redirigir las respuestas del modelo base hacia un conjunto de valores definido por el autor. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia en la documentación disponible.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base MiniCPM5-1B.
- Ajuste de alineación orientado a "valores occidentales" según el dataset de entrenamiento del autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma de la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Parámetros de muestreo recomendados por el autor: temperature 0.7 (por encima de 0.4), top_p 0.95, top_k 40 y repetition penalty 1.02.

## Casos de uso

- Experimentación en alineación de modelos pequeños: el modelo sirve para estudiar cómo un SFT breve con LoRA sobre un dataset ideológico concreto modifica las respuestas de un transformer de 1B, comparando con el modelo base.
- Despliegue en entornos con recursos muy limitados: con 0,7 GB de pesos en GGUF, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generación de texto sencillas.
- Prototipado rápido de chatbots en inglés: permite validar flujos conversacionales antes de invertir en modelos mayores, gracias a su reducido coste de inferencia.
- Generación de texto en pipelines locales y offline: al caber en memoria de dispositivos modestos, es apto para aplicaciones de escritorio o embebidas que requieran privacidad de datos.
- Evaluación comparativa de sesgos: útil como caso de estudio para medir cómo cambia la orientación de las respuestas respecto al modelo base en encuestas o preguntas de valores.
- Docencia y demostraciones: su tamaño permite ilustrar en clase el proceso completo de ajuste LoRA y cuantización GGUF sin necesidad de hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB con los pesos GGUF incluidos; en cuantizaciones de 4 bits cabría en torno a 0,6-0,7 GB, y en fp16 alrededor de 2,2 GB (estimación basada en el número de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2 GB de VRAM, e incluso en modo CPU.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI requerirían convertir los pesos a safetensors, no incluidos en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UnSinic-1B | ~1,08 B | no disponible | Apache 2.0 | Hugging Face (GGUF) | Ajuste LoRA ideológico sobre MiniCPM5-1B |
| openbmb/MiniCPM5-1B | ~1,08 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sin ajuste de alineación |
| NousResearch/Arete-27B | ~27 B | no disponible | no disponible en esta ficha | Hugging Face | Referencia metodológica citada por el autor; escala muy superior |

La comparación con modelos de la misma categoría (1B) se limita al modelo base, ya que no se dispone de datos de rendimiento del ajuste. Cualquier comparación cuantitativa requeriría benchmarks que no se han publicado.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste LoRA preserve las capacidades del modelo base ni de que mejore métricas objetivas.
- Riesgo de degradación por sobreajuste: 3 épocas de SFT sobre un dataset ideológico concreto pueden reducir la diversidad y calidad de las respuestas en tareas generales.
- Sesgo deliberado: el modelo está entrenado explícitamente para adoptar una orientación de valores concreta, lo que lo hace inadecuado para aplicaciones que requieran neutralidad.
- Riesgo de alucinación: inherente a los modelos de 1B y no evaluado en esta ficha.
- Idiomas: solo inglés según la model card; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Contexto: longitud no documentada, lo que impide planificar aplicaciones con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar las obligaciones de atribución.
- Documentación mínima: sin información sobre hiperparámetros de entrenamiento, composición del dataset ni evaluación, la reproducibilidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noodcon/UnSinic-1B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/noodcon/Western-values
- Referencia metodológica citada: NousResearch/Arete-27B (https://huggingface.co/NousResearch/Arete-27B)
