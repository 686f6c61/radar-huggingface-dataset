# saa938/presonance-amharic-emotion-v1

## Resumen

Presonance Amharic emotion reader es un modelo de clasificación de emociones en amárico desarrollado por el usuario saa938 y publicado en Hugging Face bajo la librería sentence-transformers. Su función es recibir texto en amárico y devolver seis puntuaciones de emoción en el orden de etiquetas definido por el conjunto de datos mteb/EmotionAnalysis. El modelo se entrenó con 592 textos oficiales de entrenamiento y se evaluó sobre 1.772 textos de test, obteniendo una precisión exacta del conjunto de etiquetas del 27,4774 %.

El modelo está orientado a la tarea de clasificación multietiqueta de emociones dentro del ecosistema MTEB y declara entrenamiento específico para la tarea. Su relevancia radica en cubrir un idioma de bajos recursos como el amárico en una tarea afectiva concreta, aunque el rendimiento reportado es modesto y el repositorio no contiene pesos publicados (tamaño del repo: 0,0 GB).

No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | am (amárico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se declara el uso de la librería sentence-transformers y la tarea emotion-classification dentro de MTEB, lo que sugiere un codificador de frases o representaciones textuales, pero no se especifica el backbone, el número de capas ni la dimensión de los embeddings.

El entrenamiento se realizó con 592 textos oficiales de entrenamiento del conjunto mteb/EmotionAnalysis (tarea BRIGHTER / SemEval-2025 Task 11). La model card indica que el modelo utiliza patrones de palabras y caracteres para producir las seis puntuaciones de emoción. Se reporta que ningún texto de entrenamiento normalizado coincidió con los textos de test, lo que descarta fuga de datos por duplicados exactos. El MTEB entry declara entrenamiento específico para la tarea. No se menciona el uso de RLHF, DPO ni otras técnicas de ajuste.

## Capacidades

- Clasificación multietiqueta de emociones en texto en amárico, devolviendo seis puntuaciones en el orden de etiquetas del dataset.
- Procesamiento de texto en amárico exclusivamente (idioma declarado: am).
- Integración con el ecosistema MTEB y sentence-transformers para evaluación y pipelines de embeddings.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se declara capacidad multilingüe más allá del amárico.

## Casos de uso

- Análisis de sentimiento y emociones en redes sociales en amárico: el modelo puede procesar publicaciones y devolver las seis puntuaciones de emoción para monitorizar la reacción pública ante eventos, aunque con la precisión exacta reportada (27,4774 %) debe usarse como señal aproximada y no como clasificador final.
- Moderación de contenido en plataformas con usuarios amparlantes: como filtro preliminar para detectar textos con carga emocional negativa antes de una revisión humana.
- Investigación en procesamiento de lenguaje natural para idiomas de bajos recursos: el modelo sirve como línea base reproducible dentro de MTEB para comparar futuros sistemas en amárico.
- Análisis de encuestas y comentarios de usuarios en amárico: agregación de puntuaciones emocionales por lote para informes exploratorios.
- Etiquetado asistido en anotación de corpus: el modelo puede preetiquetar textos en amárico para que anotadores humanos revisen y corrijan, reduciendo el tiempo inicial de anotación.
- Integración en pipelines de sentence-transformers para extraer representaciones y puntuaciones emocionales en aplicaciones de análisis textual en amárico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exact label-set accuracy (test oficial, 1.772 textos) | 27,4774 % |
| Textos de entrenamiento | 592 |
| Coincidencias normalizadas train-test | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al declararse sentence-transformers, es compatible con el ecosistema de la librería (por ejemplo, pipelines de sentence-transformers), pero no se confirma disponibilidad de pesos en el repositorio (tamaño 0,0 GB).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- Precisión exacta del conjunto de etiquetas baja (27,4774 %), lo que limita su uso como clasificador autónomo en producción.
- El repositorio tiene un tamaño de 0,0 GB, por lo que no se confirma la disponibilidad de pesos descargables; verificar antes de intentar su despliegue.
- Entrenado únicamente con 592 textos, lo que implica un riesgo alto de sobreajuste y baja generalización.
- Idioma limitado al amárico; no se declara soporte para otros idiomas.
- Riesgo de alucinación y de etiquetas incorrectas en textos fuera de la distribución de entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a los autores de BRIGHTER y al autor del modelo.
- No se documentan sesgos específicos, pero el tamaño reducido del corpus de entrenamiento hace probable la presencia de sesgos de dominio y de anotación.
- No se especifica la arquitectura ni el formato de pesos, lo que dificulta la reproducibilidad y la planificación de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/saa938/presonance-amharic-emotion-v1
- Dataset MTEB EmotionAnalysis (pinned): https://huggingface.co/datasets/mteb/EmotionAnalysis/tree/685471a409449f8f8c6337dabac334ecb762d4f0
- Repositorio BRIGHTER / SemEval-2025 Task 11: https://github.com/emotion-analysis-project/SemEval2025-Task11
