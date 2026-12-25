# shace/urdu-news-classifier

## Resumen
`shace/urdu-news-classifier` es un modelo de clasificación de texto en urdu, obtenido mediante fine-tuning de `FacebookAI/xlm-roberta-base`, que asigna artículos periodísticos a una de cuatro categorías: business, entertainment, science_tech y sports. Lo publica el usuario `shace` en Hugging Face como proyecto de portfolio, no como sistema de producción. El repositorio tiene 278,05 millones de parámetros, 1,1 GB de peso y licencia Apache 2.0.

El problema que resuelve es el etiquetado por secciones de noticias en urdu, un idioma de bajos recursos donde la mayoría de los clasificadores existentes están entrenados para inglés. El modelo acepta hasta 256 tokens, usa una cabeza de clasificación sobre el encoder XLM-RoBERTa y devuelve una de las cuatro etiquetas fijas.

Su interés es doble: por un lado, sirve como referencia metodológica humilde y honesta, porque el propio autor compara el fine-tuning con una línea base TF-IDF + regresión logística y concluye que, con ese presupuesto, ambos están estadísticamente empatados (accuracy 0,977 frente a 0,976 y macro-F1 0,966 frente a 0,965, con un intervalo bootstrap de -0,34 a +0,54 puntos y p de McNemar 0,22). Por otro, ilustra los límites de los transformers multilingües aplicados a urdu cuando el dataset de origen tiene ruido de etiquetado y un desequilibrio fuerte entre clases.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación de secuencia |
| Parámetros totales | 278.046.724 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (el resto se trunca) |
| Tipos de cuantización | No disponible (el repo se publica en safetensors sin cuantizaciones GGUF ni similares) |
| Idiomas soportados | Urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/xlm-roberta-base (fine-tuning) |
| Tarea (pipeline) | text-classification |
| Número y nombres de clases | 4: business, entertainment, science_tech, sports |
| Dataset de entrenamiento | AhmadMustafa/Urdu-Instruct-News-Category-Classification |

## Arquitectura y entrenamiento
El modelo es un XLM-RoBERTa-base de 278 millones de parámetros, un encoder transformer de 12 capas con cabezas de atención multi-cabeza (arquitectura estándar de la familia RoBERTa, con normalización post-LN y vocabulario SentencePiece). Sobre el embedding `[CLS]` se añade una cabeza de clasificación que proyecta a cuatro logits, uno por categoría. El preentrenamiento multilingüe de XLM-RoBERTa en 100 idiomas le da al encoder representaciones razonables para urdu, que luego se adaptan al dominio periodístico en el fine-tuning.

El conjunto de datos procede de `AhmadMustafa/Urdu-Instruct-News-Category-Classification`, derivado originalmente de los artículos de Hussain et al. que se envolvieron en instrucciones y se desempaquetaron para esta tarea. El autor mezcla ambos splits, elimina duplicados y remuestrea estratificadamente 80/10/10 con semilla 42. El preprocesamiento normaliza letras árabes visualmente similares a sus equivalentes en urdu, elimina diacríticos, URLs y HTML, descarta filas mayoritariamente en alfabeto latino y elimina duplicados y filas con etiquetas contradictorias.

Tras la limpieza quedan 44.828 ejemplos de sports, 34.890 de entertainment, 24.130 de business y 7.999 de science_tech. El entrenamiento se hizo hasta 2 épocas con parada temprana por macro-F1 de validación, learning rate 2e-05, batch size 16, warmup del 6 %, weight decay 0,01 y pérdida de entropía cruzada ponderada por frecuencia inversa de clase para compensar el desequilibrio. No se documenta RLHF, DPO ni ningún proceso de alineación posterior, porque es un clasificador discriminativo y no un modelo generativo.

## Capacidades
- Clasificación de texto en urdu en cuatro categorías fijas (business, entertainment, science_tech, sports).
- Etiquetado a nivel de documento con longitud máxima de 256 tokens.
- Manejo razonable de texto procedente de portales de noticias urdu con ruido típico (diacríticos, URLs, restos de HTML), gracias al preprocesamiento aplicado durante el entrenamiento.
- Inferencia vía `transformers` (pipeline de text-classification), Text Embeddings Inference y endpoints compatibles según los tags del Hub.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades multimodales, visión ni audio.
- Capacidad multilingüe limitada en la práctica al urdu: aunque XLM-RoBERTa se preentrenó en 100 idiomas, el fine-tuning solo cubre urdu y el dataset así lo documenta.

## Casos de uso
- Etiquetado de archivadores de noticias en urdu: procesar un feed RSS o un archivo histórico de artículos y añadir la etiqueta de sección a cada pieza antes de indexarlo en un buscador o en una base de datos editorial.
- Filtrado previo de contenidos para un agregador de noticias en urdu: aplicar el clasificador en una primera pasada para agrupar artículos por sección y dejar la categorización fina (subsecciones, temas concretos) a un revisor humano o a un modelo distinto.
- Análisis de tendencias sectoriales según la sección: contar artículos por categoría y día para medir la evolución de la cobertura de deportes, negocios, entretenimiento o ciencia y tecnología en un medio en urdu.
- Construcción de conjuntos de datos etiquetados para otros proyectos de NLP en urdu: usar el modelo como etiquetador débil en un pipeline de aprendizaje débil y revisar manualmente una muestra para iterar.
- Evaluación comparativa de modelos multilingües: como referencia de base para experimentos que midan cuánto aporta el aprendizaje específico del urdu frente a un clasificador clásico (bolsa de palabras) en el mismo dataset.
- Prototipos docentes sobre NLP en idiomas de bajos recursos: el repositorio incluye datos de entrenamiento, script de limpieza y una comparativa honesta frente a TF-IDF, lo que lo hace útil como caso de estudio para asignaturas de aprendizaje automático.

## Benchmarks y rendimiento
El autor reporta una única evaluación en el conjunto de test, con el modelo puntuado una sola vez:

| Modelo | Accuracy | Macro-F1 |
|---|---:|---:|
| TF-IDF + regresión logística (C ajustada en validación) | 0,976 | 0,965 |
| XLM-RoBERTa-base fine-tuned (este modelo) | 0,977 | 0,966 |

F1 por clase del modelo: business 0,980; entertainment 0,971; science_tech 0,920; sports 0,992. El autor documenta que la diferencia frente a la línea base TF-IDF es de +0,11 puntos de macro-F1, con intervalo bootstrap del 95 % de [-0,34, +0,54] puntos y p de McNemar 0,22, por lo que considera el fine-tuning y un buen modelo de bolsa de palabras estadísticamente empatados.

No hay benchmarks de referencia global (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es generativo y esas pruebas no aplican. Tampoco se reportan mediciones de latencia, throughput ni comparaciones contra otros clasificadores de urdu.

## Requisitos de hardware
- Inferencia en FP32/FP16: el modelo tiene 278 millones de parámetros; en FP32 ocupa en torno a 1,1 GB de pesos y en FP16 aproximadamente 0,56 GB, a lo que hay que añadir activaciones y overhead del runtime (del orden de 0,5 a 1 GB adicional en inferencias con lotes pequeños).
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM sirve para lotes pequeños. Para lotes de 32-64 con secuencias de 256 tokens son suficientes una NVIDIA T4, una RTX 3060 de 12 GB, una RTX 4090 o una A100; no requiere memoria de centro de datos.
- Cabe con holgura en GPU consumer: sí, en cualquier tarjeta con 4 GB o más, incluida una RTX 3050 de 8 GB o una GTX 1660. En CPU también es viable para cargas modestas, aunque con mayor latencia.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (el tag aparece en el Hub), endpoints compatibles, y cualquier servidor basado en Hugging Face que acepte modelos de clasificación. Para cuantización a int8/GGUF no hay artefactos publicados en el repositorio.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Como orden de magnitud orientativo para un transformer de 278 millones en GPU consumer, el procesamiento de lotes suele situarse en decenas de milisegundos por docuencia corta, pero conviene medirlo en la plataforma objetivo.

## Comparativa con modelos similares
No se dispone de comparativas documentadas frente a otros clasificadores de noticias en urdu. La única referencia presentada por el autor es su propia línea base:

| Modelo | Arquitectura | Parámetros | Contexto | Accuracy | Macro-F1 | Licencia |
|---|---|---:|---:|---:|---:|---|
| `shace/urdu-news-classifier` | XLM-RoBERTa-base fine-tuned | 278 M | 256 tokens | 0,977 | 0,966 | Apache 2.0 |
| TF-IDF + regresión logística | Bolsa de palabras + modelo lineal | No disponible | No aplica | 0,976 | 0,965 | No disponible |

Frente al encoder multilingüe base `FacebookAI/xlm-roberta-base` sin fine-tune, este modelo añade una cabeza de clasificación de cuatro clases y la especialización en urdu periodístico, pero mantiene el mismo tamaño (278 M) y la misma ventana de 256 tokens. No se han encontrado benchmarks públicos de otros clasificadores de noticias en urdu en la información proporcionada.

## Limitaciones y advertencias
- Uso previsto declarado por el autor: proyecto de portfolio, no un pipeline de producción.
- Rendimiento estadísticamente indistinguible de una línea base TF-IDF + regresión logística en el mismo dataset, según el propio análisis (IC 95 % del macro-F1 solapando el cero, p de McNemar 0,22).
- Ortografía del dataset: la fuente no contiene la letra آ (alef con madda) y el dataset la sustituye por alef simple, de modo que palabras como آغاز e اسلام آباد aparecen como غاز e اسلام اباد. El modelo aprendió esa grafía y puede perder precisión sobre texto correctamente escrito.
- Posible atajo de dateline: los inicios de artículo a menudo pegan la localidad a la primera palabra (por ejemplo کراچیامریکا); el autor no ha probado si el modelo explota ese patrón.
- Clase minoritaria y más débil: science_tech es la categoría con menos ejemplos (7.999 tras la limpieza) y el F1 más bajo (0,920). Se esperan más errores ahí.
- Etiquetado ruidoso: las etiquetas siguen las secciones del medio original, con casos anómalos (iPhone y Twitter archivados en entertainment) y artículos ambiguos entre dos secciones. En una muestra revisada a mano de 20 errores, la mayoría eran de este tipo, lo que fija un techo práctico por debajo del 100 %.
- Cobertura de clases incompleta: no hay clases de salud, política ni sociedad; esos artículos se fuerzan a la categoría más cercana.
- Límite de longitud: entradas de más de 256 tokens se truncan.
- Riesgo de alucinación: no aplica como modelo generativo, pero caben falsos positivos/negativos en la categoría asignada si el texto es ambiguo o se aparta del dominio periodístico.
- Sesgos: posibles sesgos hacia las categorías mayoritarias de origen y hacia la distribución del dataset de entrenamiento, no evaluados por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y con las condiciones del texto; no obstante, el dataset de origen y las secciones del medio fuente tienen sus propias condiciones, no detalladas en el Hub.
- No se documentan pruebas fuera de distribución, evaluación en otros dominios ni evaluación en conjuntos de validación adicionales; los números reportados proceden de un único test puntuado una sola vez.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shace/urdu-news-classifier
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/AhmadMustafa/Urdu-Instruct-News-Category-Classification
