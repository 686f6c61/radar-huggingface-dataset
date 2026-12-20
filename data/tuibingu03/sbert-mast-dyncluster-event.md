# Tuibingu03/sbert-mast-dyncluster-event

## Resumen

`Tuibingu03/sbert-mast-dyncluster-event` es un modelo de embeddings de frases (sentence transformer) en vietnamita, afinado a partir de `bkai-foundation-models/vietnamese-bi-encoder`, orientado a la agrupación (clustering) de eventos en noticias. Lo publica el usuario Tuibingu03 en Hugging Face y su propósito es convertir titulares o frases de noticias en vectores densos que permitan agrupar automáticamente noticias sobre el mismo evento.

El ajuste combina un mecanismo denominado MAST (una función de pérdida contrastiva personalizada `CustomContrastiveLoss_S` con dos ramas GCN, `tau=0.05` y `gamma=2.0`) con un procedimiento de "Dynamic Selective Clustering" que aplica un umbral de similitud coseno de 0,68. El modelo se distribuye en formato `safetensors` con la librería `sentence-transformers`, tiene 134.998.272 parámetros y un repositorio de 2,7 GB.

Su relevancia radica en que aborda una tarea concreta de procesamiento de lenguaje natural en un idioma con menos recursos (vietnamita) como es el seguimiento y agrupación de eventos informativos, con métricas de recuperación y clustering muy altas reportadas por el autor en su model card. La licencia no está especificada, lo que limita su uso comercial sin consulta previa al autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (encoder bi-direccional), librería sentence-transformers |
| Parametros totales | 134.998.272 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bkai-foundation-models/vietnamese-bi-encoder`, un encoder bi-direccional en vietnamita basado en la familia RoBERTa, y se ajusta mediante una pérdida contrastiva personalizada denominada `CustomContrastiveLoss_S` dentro del esquema MAST. Según la model card, MAST incorpora dos ramas GCN (graph convolutional network) y emplea hiperparámetros `tau=0.05` y `gamma=2.0`. El objetivo del ajuste es que las representaciones de frases que describen el mismo evento queden próximas en el espacio vectorial y las de eventos distintos queden separadas.

Sobre esas representaciones se aplica un procedimiento de "Dynamic Selective Clustering" con umbral de similitud coseno `cos_thr=0.68`, que decide dinámicamente qué pares de frases se consideran del mismo grupo. El autor reporta que el mejor checkpoint corresponde al paso 700 de entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (en un modelo de embeddings no sería lo habitual).

## Capacidades

- Generación de embeddings de frases en vietnamita para tareas de similitud semántica.
- Recuperación de información (retrieval) y ranking de candidatos por similitud coseno.
- Clasificación por pares (pairwise): determinar si dos frases describen el mismo evento.
- Agrupación (clustering) de noticias o frases por evento, con umbral dinámico de similitud.
- Integración con la librería `sentence-transformers` y con endpoints compatibles (`endpoints_compatible` en los tags).
- No se reportan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; se trata de un modelo puramente de representación.

## Casos de uso

- Agregador de noticias: agrupar automáticamente titulares y entradas de distintos medios que cubren el mismo evento, usando los embeddings y el umbral coseno de 0,68 para decidir la pertenencia al grupo.
- Seguimiento de eventos en tiempo real: detectar duplicados o actualizaciones de una misma noticia en un flujo continuo y consolidarlos en un único hilo informativo.
- Búsqueda semántica en un archivo de noticias vietnamitas: indexar artículos como vectores y recuperar los más similares a una consulta del usuario.
- Deduplicación de contenidos: eliminar noticias repetidas en una base de datos o en un feed antes de mostrarlas al lector.
- Análisis de temas y tendencias: construir clusters de eventos para estudiar qué temas dominan en un periodo y cómo evolucionan.
- Moderación y filtrado de contenido: agrupar publicaciones similares para revisar conjuntos de mensajes relacionados en lugar de uno a uno.
- Sistemas de recomendación de noticias relacionadas: sugerir al lector artículos sobre el mismo evento a partir de la similitud de sus embeddings.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto de test en el mejor checkpoint (paso 700):

| Grupo | Metrica | Valor |
|---|---|---|
| Retrieval | MAP | 0,9607 |
| Retrieval | MRR | 0,9898 |
| Retrieval | P@1 | 0,9841 |
| Retrieval | R@10 | 0,9712 |
| Pairwise | pair_AP | 0,9365 |
| Pairwise | pair_F1 | 0,8938 |
| Pairwise | cos(same / diff) | 0,737 / 0,040 |
| Clustering | ARI | 0,9041 |
| Clustering | NMI | 0,9853 |
| Clustering | BCubed_F1 | 0,9445 |

No se han publicado en la información disponible comparaciones con otros modelos en la misma tabla de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 135 millones de parámetros; en precisión completa (fp32) ocuparía aproximadamente 540 MB de pesos, y en fp16/bf16 alrededor de 270 MB, más el overhead de activaciones y del tokenizador. No se han publicado mediciones específicas de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16; se puede ejecutar en GPUs de consumo como GTX 1060 6 GB, RTX 2060, RTX 3060 o superiores. Para entrenamiento o fine-tuning se recomienda una GPU con 8 GB o más (RTX 3070/4070, A10, A100).
- Cabe en GPU de consumo: sí, con holgura.
- Opciones de despliegue: `sentence-transformers` (Python), servidores de inferencia compatibles con modelos de embeddings, y exportación a ONNX no publicada pero posible. No se han publicado variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tuibingu03/sbert-mast-dyncluster-event` | 135 M | No disponible | Vietnamita | No disponible | Hugging Face |
| `bkai-foundation-models/vietnamese-bi-encoder` (base) | No disponible en la información | No disponible | Vietnamita | No disponible | Hugging Face |
| Otros sentence transformers multilingües (p. ej. familia `paraphrase-multilingual`) | No disponible en la información | No disponible | Multilingüe | No disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en vietnamita; no se garantiza su comportamiento en otros idiomas.
- La licencia no está especificada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No se detalla la longitud máxima de contexto soportada, lo que impide planificar con precisión el tamaño de las frases o párrafos a codificar.
- Al ser un modelo de embeddings, no genera texto ni razona: no debe usarse para tareas generativas.
- Las métricas reportadas proceden del propio autor y de un conjunto de test no descrito en detalle; conviene validarlas en el dominio concreto de uso antes de llevarlo a producción.
- El umbral de clustering (`cos_thr=0.68`) está calibrado para el conjunto de evaluación del autor y puede requerir ajuste en otros corpus.
- Riesgo de sesgos y de alucinación no aplica de forma directa al no generar texto, pero sí puede heredar sesgos del corpus de entrenamiento del modelo base.
- El repositorio es reciente (creado en diciembre de 2026 según los metadatos) y tiene pocas descargas (77) y ningún "like", lo que indica una adopción todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Tuibingu03/sbert-mast-dyncluster-event
- Modelo base: `bkai-foundation-models/vietnamese-bi-encoder` (referenciado en la model card, sin URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
