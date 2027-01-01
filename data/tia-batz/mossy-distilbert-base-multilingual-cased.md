# tia-batz/mossy-distilbert-base-multilingual-cased

## Resumen
mossy-distilbert-base-multilingual-cased es un fork del modelo distilbert/distilbert-base-multilingual-cased, publicado por el usuario tia-batz en Hugging Face. Se trata de un modelo de lenguaje de tipo encoder (DistilBERT) orientado a tareas de comprensión y representación de texto, no a generación libre. El modelo base es un DistilBERT multilingüe preentrenado, destilado a partir de BERT-base-multilingual-cased.

El problema que resuelve es el de disponer de una versión ligera y multilingüe de BERT para tareas como clasificación de textos, extracción de características y fine-tuning en entornos con recursos limitados, manteniendo la licencia Apache 2.0 y compatibilidad con los formatos de pesos más habituales (PyTorch, TensorFlow, ONNX y safetensors). Es relevante ahora porque ofrece una alternativa de bajo coste computacional para pipelines de NLP multilingüe, con 135 millones de parámetros y una arquitectura ampliamente soportada por bibliotecas de inferencia y despliegue.

Este modelo concreto es un fork sin modificaciones documentadas respecto al modelo base, publicado el 1 de enero de 2027. No se han publicado resultados de benchmarks ni datos de entrenamiento específicos en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parámetros totales | 135.445.755 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (multilingüe según el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, ONNX |

## Arquitectura y entrenamiento
La arquitectura es DistilBERT, un transformer encoder obtenido mediante destilación de conocimiento del modelo BERT-base-multilingual-cased. DistilBERT reduce el número de capas del modelo original (de 12 a 6 en el base estándar), lo que da lugar a un modelo de aproximadamente 135 millones de parámetros, adecuado para tareas de comprensión y representación de texto.

El entrenamiento del modelo base incluye destilación sobre un corpus multilingüe, presumiblemente con datos de Wikipedia y otros textos multilingües. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni la aplicación de técnicas de RLHF o DPO (todas ellas "no disponible" para este fork). Este fork concreto no documenta cambios en la arquitectura ni en el proceso de entrenamiento respecto al modelo base.

## Capacidades
- Generación de embeddings y representaciones de texto para tareas downstream.
- Clasificación de textos (sentimiento, temas, spam, etc.) mediante fine-tuning.
- Reconocimiento de entidades nombradas y etiquetado de secuencias.
- Respuesta a preguntas extractiva.
- Clasificación de secuencias y modelado de lenguaje enmascarado (masked LM).
- Soporte multilingüe heredado del modelo base.
- No es un modelo generativo; no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades especiales (visión, audio, modo de pensamiento): no disponibles.

## Casos de uso
- Clasificación de correos y documentos multilingües: fine-tuning sobre un corpus propio para etiquetar correos por categoría o urgencia; el tamaño del modelo y su soporte multilingüe lo hacen adecuado para entornos de bajo coste.
- Análisis de sentimiento en opiniones de cliente en varios idiomas: se puede usar como encoder y entrenar una cabeza de clasificación, aprovechando la representación contextual del texto.
- Extracción de entidades en documentos legales o administrativos: etiquetado de secuencias (NER) sobre textos en castellano y otros idiomas, con inferencia en CPU o GPU modestas.
- Búsqueda semántica y sistemas de recuperación: generar embeddings de frases y documentos para un índice vectorial; DistilBERT es ligero y rápido para indexar grandes volúmenes.
- Moderación de contenido: clasificación binaria o multiclase de comentarios para filtrar contenido inapropiado, con despliegue en contenedores ligeros.
- Respuesta a preguntas extractiva sobre bases documentales: identificar el fragmento de texto que responde a una pregunta, combinado con un motor de recuperación.
- Enrutamiento de intenciones en chatbots: clasificar la intención de la consulta del usuario antes de derivar a un sistema de generación o a una base de conocimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en FP32, aproximadamente 540 MB por copia de pesos (135 M × 4 bytes), más activaciones y overhead; en FP16, unos 270 MB; en INT8, alrededor de 135 MB.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM es suficiente; por ejemplo, T4, GTX 1650, RTX 3060, RTX 4090. El modelo también es apto para A100 y H100, aunque resulta sobredimensionado para esas GPUs.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, etc.).
- Opciones de despliegue: transformers (PyTorch/TensorFlow), ONNX Runtime, vLLM no aplica directamente por ser encoder, llama.cpp/GGUF no disponible, Ollama no disponible, TGI no disponible para este tipo de modelo.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 135 M de parámetros, la inferencia por lote es rápida en GPU y viable en CPU para volúmenes moderados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tia-batz/mossy-distilbert-base-multilingual-cased | 135,4 M | no disponible | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-multilingual-cased | 135,0 M | normalmente 512 tokens | Apache 2.0 | Hugging Face |
| bert-base-multilingual-cased | 179,0 M | normalmente 512 tokens | Apache 2.0 | Hugging Face |
| xlm-roberta-base | 278,0 M | normalmente 512 tokens | MIT | Hugging Face |

Nota: los valores de contexto de los modelos comparables no están confirmados en la información disponible y se indican como referencia habitual; el contexto de este fork no está documentado.

## Limitaciones y advertencias
- Sesgos conocidos: al heredar el entrenamiento del modelo base, puede reproducir sesgos sociales y culturales presentes en los datos multilingües de entrenamiento.
- Riesgo de alucinación: bajo en tareas de clasificación y extracción; no es un modelo generativo, por lo que la alucinación se manifiesta como clasificaciones o etiquetas incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo base suele limitarse a 512 tokens. Los idiomas soportados no están listados explícitamente.
- Restricciones de licencia: apta para uso comercial bajo Apache 2.0, sin cláusulas de uso restringido conocidas.
- Caveats para producción: es un fork sin documentación de modificaciones; el pipeline no está definido, las descargas e interacciones son nulas y no hay benchmarks publicados. En producción conviene validar el comportamiento frente al modelo base original y usar el modelo base oficial si se necesita trazabilidad y mantenimiento.
- Al ser un modelo encoder, no debe emplearse para generación de texto ni para tareas conversacionales.

## Enlaces
- Hugging Face: https://huggingface.co/tia-batz/mossy-distilbert-base-multilingual-cased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
