# Victorr73/ro-sentiment-bert

## Resumen

ro-sentiment-bert es un modelo de clasificación de sentimiento en rumano obtenido mediante fine-tuning de `dumitrescustefan/bert-base-romanian-cased-v1`, un BERT base entrenado específicamente para rumano. Lo desarrolla Victorr73 y resuelve una tarea acotada: clasificar reseñas de productos y películas en rumano como positivas o negativas. Es relevante por su especialización lingüística en un idioma con poca cobertura de recursos de PLN y por superar de forma clara a un baseline clásico de TF-IDF con regresión logística.

El modelo tiene 124.442.882 parámetros (BERT base, 12 capas, dimensión oculta 768) y una ventana de contexto efectiva de 128 tokens, fijada en el entrenamiento. Se distribuye con licencia MIT en formato safetensors, con un tamaño de repositorio de 0,5 GB. Su ámbito es estrictamente monolingüe (rumano) y la tarea es de clasificación binaria, no generativa.

La ficha se basa únicamente en la información publicada en Hugging Face y en la model card del autor; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (12 capas, hidden 768), cabeza de clasificación binaria |
| Parametros totales | 124.442.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan versiones GGUF/ONNX) |
| Idiomas soportados | rumano (ro) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un BERT base estándar (encoder bidireccional) sobre el checkpoint rumano `dumitrescustefan/bert-base-romanian-cased-v1`, con una cabeza de clasificación de dos clases (positivo/negativo). No hay innovaciones arquitectónicas: el valor está en el ajuste fino sobre datos rumanos.

El entrenamiento usó el corpus RoSent de reseñas de productos y películas en rumano, con 8.000 ejemplos de entrenamiento, 2 épocas, learning rate 2e-5, batch size 32, longitud máxima de 128 tokens y una GPU T4. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa (no aplicables a un clasificador). La model card indica que los textos de entrenamiento están en minúsculas y sin diacríticos, lo que condiciona el preprocesado esperado en inferencia.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en rumano.
- Procesamiento de textos cortos y medios de hasta 128 tokens.
- Especialización en reseñas de productos y películas (dominio de entrenamiento).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades generativas, de visión ni de audio.
- Multilingüismo: únicamente rumano; no se documenta transferencia a otras lenguas.

## Casos de uso

- Moderación y análisis de reseñas en e-commerce rumano: clasificar automáticamente opiniones de clientes en positivas o negativas para alimentar paneles de satisfacción; el modelo está entrenado exactamente en ese dominio.
- Monitorización de reputación en tiendas online: procesar en lote reseñas de productos rumanos y agregar la polaridad por producto o categoría.
- Análisis de opinión sobre películas: etiquetar críticas y comentarios de usuarios en plataformas de cine en rumano, con la cautela de que las reseñas largas pueden truncarse a 128 tokens.
- Enrutamiento de tickets de soporte: derivar automáticamente quejas (sentimiento negativo) a colas prioritarias en atención al cliente en rumano.
- Filtrado previo en pipelines de análisis: primera etapa barata (modelo de 124 M de parámetros) que descarte o marque textos antes de un análisis más costoso con modelos generativos.
- Extracción de señal para estudios de mercado: medir la evolución de la polaridad de opiniones sobre una marca a lo largo del tiempo a partir de reseñas recopiladas.
- Clasificación en entornos con recursos limitados: al ser un BERT base, puede ejecutarse en CPU o en GPU de consumo para volúmenes moderados de inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (2.048 reseñas):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| TF-IDF + regresión logística (baseline) | 0,8550 | 0,8525 |
| ro-sentiment-bert (este modelo) | 0,8994 | 0,8978 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- Cabe en GPU de consumo: GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.; también es viable en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: T4, A10, A100 o H100 para procesamiento por lotes a gran escala.
- Opciones de despliegue: `transformers` pipeline, Hugging Face Inference Endpoints, TGI (con soporte de clasificación), ONNX Runtime; no se documentan pesos GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; con batch size 32 y secuencias de 128 tokens en T4 el entrenamiento fue viable, lo que sugiere inferencia de milisegundos por lote, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ro-sentiment-bert | 124,4 M | 128 tokens | Sentimiento binario en rumano | MIT | Hugging Face |
| dumitrescustefan/bert-base-romanian-cased-v1 (base) | ~124 M | 512 tokens | Modelo base rumano (no clasificador) | no disponible en la información | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Sentimiento binario en rumano | no aplica | Implementación propia |

No se dispone de datos de otros clasificadores de sentimiento en rumano comparables en la información proporcionada.

## Limitaciones y advertencias

- La ventana de 128 tokens trunca reseñas largas; la model card señala que la mayoría de errores se producen en críticas de películas donde la opinión aparece al final del texto.
- Dificultad con opiniones mixtas e ironía.
- Los textos de entrenamiento están en minúsculas y sin diacríticos; introducir texto con diacríticos o mayúsculas puede degradar el rendimiento si no se normaliza igual.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos al de reseñas de productos y películas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones del modelo base `dumitrescustefan/bert-base-romanian-cased-v1`, cuya licencia no se detalla en la información proporcionada.
- Modelo con 64 descargas y 0 likes: poca validación externa; no hay evidencia de uso en producción ni evaluaciones independientes.
- Solo rumano; no debe esperarse funcionamiento en otras lenguas.

## Enlaces

- Hugging Face: https://huggingface.co/Victorr73/ro-sentiment-bert
- Modelo base: https://huggingface.co/dumitrescustefan/bert-base-romanian-cased-v1
