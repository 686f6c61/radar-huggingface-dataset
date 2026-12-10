# Santi4914/beto-prostata-ner-bs32

## Resumen

beto-prostata-ner-bs32 es un modelo de reconocimiento de entidades nombradas (NER) afinado a partir de `dccuchile/bert-base-spanish-wwm-cased`, el conocido BERT en castellano de BETO entrenado con whole word masking y casing. Lo desarrolla el usuario Santi4914 en el contexto del Taller 2 de la asignatura de Procesamiento de Lenguaje Natural de la Universidad del Valle, y está especializado en extraer entidades sobre un corpus denominado "próstata".

El modelo es un encoder BERT base con 109,28 millones de parámetros y un repositorio de 0,9 GB en formato safetensors. Se entrenó durante 6 épocas con batch size 32, alcanzando su mejor resultado en la última época, con una precisión de 0,9416, un recall de 0,9559 y un F1 de 0,9487 en el conjunto de prueba.

Su relevancia es limitada y muy acotada: se trata de un artefacto académico de dominio restringido, sin model card detallada, sin licencia declarada y sin información sobre el esquema de etiquetas. Resulta útil como referencia de un pipeline NER en castellano sobre un dominio sanitario concreto, pero no está pensado como modelo de propósito general ni como componente de producción sin una validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base, afinado para NER) |
| Parametros totales | 109.276.437 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo base es monolingüe en castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de un BERT base estándar: 12 capas de transformer encoder, atención multi-cabeza y embeddings de tokens con segmento y posición, partiendo de los pesos de `dccuchile/bert-base-spanish-wwm-cased`. Sobre esa base se añade una cabeza de clasificación token a token para NER, que es la que produce las 109,28 millones de parámetros reportados.

El entrenamiento consistió en un fine-tuning supervisado de 6 épocas con batch size 32 sobre el dataset "próstata" del taller, seleccionando la época 6 como mejor modelo. No se documenta el número de tokens de entrenamiento, la composición del dataset, el esquema de etiquetas BIO/BILOU ni si se aplicaron técnicas de regularización o búsqueda de hiperparámetros más allá del batch fijo exigido por el enunciado. Tampoco consta el uso de RLHF, DPO ni ninguna innovación técnica adicional: es un fine-tuning convencional de clasificación de secuencias.

## Capacidades

- Reconocimiento de entidades nombradas token a token sobre texto en castellano del dominio del corpus de próstata.
- Clasificación de secuencias con etiquetas del esquema definido en el taller (esquema no documentado en la model card).
- Procesamiento de documentos con la ventana estándar de BERT (hasta 512 tokens por fragmento).
- Comprensión contextual del castellano gracias al preentrenamiento con whole word masking y casing de BETO.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües no disponibles: el modelo base es monolingüe en castellano.

## Casos de uso

- Extracción de entidades clínicas en informes de próstata: el modelo puede etiquetar términos anatomopatológicos, valores de PSA, grados Gleason y diagnósticos en textos de informes, aprovechando el fine-tuning específico sobre ese dominio.
- Anonimización y pseudonimización de historiales: detectar nombres de pacientes, profesionales o centros en documentos sanitarios para sustituirlos antes de compartir datos, usando las etiquetas de persona y organización que el modelo haya aprendido.
- Enriquecimiento de bases de datos documentales: procesar lotes de informes y poblar campos estructurados (diagnóstico, localización, estadio) a partir de las entidades extraídas, con revisión humana posterior.
- Indexación semántica de corpus sanitarios: extraer entidades para construir índices o filtros de búsqueda sobre una colección de informes de próstata.
- Prototipado académico y docencia: servir como referencia reproducible de un pipeline NER completo en castellano para asignaturas de PLN, dado que documenta métricas de prueba y configuración de entrenamiento.
- Validación de pipelines de etiquetado: comparar el rendimiento de este fine-tuning con otros modelos NER en castellano sobre el mismo corpus para decidir qué arquitectura escalar.
- Preprocesado para tareas posteriores: alimentar un módulo de extracción de relaciones o de resumen que consuma las entidades detectadas como entrada estructurada.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas del conjunto de prueba del taller:

| Metrica | Valor |
|---|---|
| Precision | 0,9416 |
| Recall | 0,9559 |
| F1 | 0,9487 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible, ni comparaciones con otros modelos sobre el mismo corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,28 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos, con un consumo total por debajo de 1,5 GB incluyendo activaciones para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante con 4 GB o más), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, TGI, vLLM (soporte de modelos encoder limitado, conviene verificar), ONNX Runtime y llama.cpp no aplica por ser un encoder BERT. Para CPU, ONNX Runtime o el propio transformers con cuantización dinámica.
- Latencia y throughput estimados: no disponibles; al ser un BERT base, en una GPU moderna se espera un throughput de cientos a miles de secuencias cortas por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-prostata-ner-bs32 | 109,28 M | no disponible (base: 512) | NER dominio próstata | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased | 109,5 M aprox. | 512 | Modelo base castellano | Apache 2.0 (modelo base) | Hugging Face |
| PlanTL-GOB-ES/bsc-roberta-base | 125 M aprox. | 512 | Modelo base castellano | Apache 2.0 | Hugging Face |
| mrm8488/bert-spanish-cased-finetuned-ner | 109,5 M aprox. | 512 | NER general castellano | no disponible | Hugging Face |

La comparación con alternativas de NER específicas del dominio no está disponible: no consta que existan modelos públicos entrenados sobre el mismo corpus de próstata, por lo que la comparación de rendimiento se limita a las métricas propias del autor.

## Limitaciones y advertencias

- El modelo está entrenado sobre un corpus muy específico ("próstata") y probablemente generaliza mal fuera de ese dominio; no debe usarse como NER general en castellano.
- No se documenta el esquema de etiquetas, por lo que el significado de las predicciones requiere inspeccionar el `config.json` o el mapeo `id2label` del repositorio.
- Riesgo de alucinación y de etiquetado erróneo en textos con vocabulario fuera de distribución, especialmente en nombres propios y abreviaturas clínicas.
- El modelo base BETO puede presentar sesgos de género, geográficos y culturales propios de los corpus web con los que fue preentrenado; no se han evaluado sesgos específicos en este fine-tuning.
- Sin licencia declarada: no hay autorización explícita para uso comercial, por lo que en producción conviene contactar con el autor o asumir los términos del modelo base (Apache 2.0 en BETO).
- Sin información sobre el dataset de entrenamiento: no se puede auditar la procedencia de los datos ni verificar que no contenga información personal identificable.
- Las métricas publicadas (F1 0,9487) corresponden a un único conjunto de prueba del taller y no han sido replicadas de forma independiente.
- El repositorio tiene 21 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- La ventana de contexto efectiva es la de BERT (512 tokens); documentos más largos requieren fragmentación con solapamiento y post-procesado de entidades.
- No se han publicado requisitos de hardware ni instrucciones de uso más allá del nombre del modelo base y la configuración de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santi4914/beto-prostata-ner-bs32
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio BETO (GitHub): https://github.com/dccuchile/beto
