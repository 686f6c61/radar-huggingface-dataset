# nicomanet/fda-recall-sorter-embeddinggemma-2

## Resumen

`nicomanet/fda-recall-sorter-embeddinggemma-2` es un clasificador multi-etiqueta de texto especializado en ordenar el campo `Reason for Recall` de los avisos de retirada de alimentos de la FDA estadounidense en siete categorías de peligro o causa: `allergen`, `pathogen`, `contamination`, `mislabeling`, `processing_failure`, `regulatory_violation` y `other`. Lo desarrolla el usuario de Hugging Face `nicomanet` como research preview y se construye mediante fine-tuning del modelo de embeddings `google/embeddinggemma-2` de Google DeepMind, cargado en modo solo texto (`vision_config=None`, `audio_config=None`).

El modelo tiene 271.008.007 parámetros totales (271.002.624 del backbone más una cabeza lineal de 7 salidas) y una arquitectura sencilla: `EmbeddingGemma2Model` con dimensión oculta 768, pooling medio consciente de máscara, `Dropout(0.1)` y una capa `Linear(768, 7)` entrenada con `BCEWithLogitsLoss`. La inferencia aplica un umbral plano de 0,5 a todas las etiquetas, suprime `other` cuando se activa cualquier etiqueta de peligro y recurre a la etiqueta de mayor probabilidad si ninguna supera 0,5.

Es relevante porque demuestra un flujo de destilación desde un modelo docente grande (`kimi-k3.1-pro`) hacia un clasificador de 271 M parámetros ejecutable en CPU, con un Micro F1 de 0,9472 y un Exact Match del 93,0 % sobre 500 eventos de test. No obstante, su propia model card lo declara no apto para decisiones de seguridad alimentaria, determinaciones de cumplimiento ni alertas públicas de retirada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `EmbeddingGemma2Model` (solo texto, hidden_dim 768) + pooling medio consciente de máscara + `Dropout(0.1)` + `Linear(768, 7)` |
| Parametros totales | 271.008.007 (271.002.624 de backbone + 5.383 de cabeza lineal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `max_length=256`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 0,6 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (con sujeción adicional a la Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-2` en configuración solo texto y le añade una cabeza de clasificación multi-etiqueta de 7 salidas. La representación del texto se obtiene mediante pooling medio consciente de máscara sobre la salida del backbone, seguida de dropout 0,1 y una proyección lineal a 7 logits. La pérdida es `BCEWithLogitsLoss`, adecuada para etiquetas no mutuamente excluyentes.

El entrenamiento se realizó sobre `FDARecall_train_v2.csv` (7.582 eventos, sin solapamiento con el test v6), con un split estratificado 90/10 por etiquetas raras: 6.824 eventos de entrenamiento y 758 de validación. Hiperparámetros: AdamW con `lr=3e-5` y `weight_decay=0.01`, scheduler coseno con 10 % de warmup lineal, 6 épocas (mejor checkpoint en la época 4), batch efectivo 32 (16 x 2), `max_length=256`, autocast `bf16` con pesos maestros en FP32 y semilla `20261203`. El entrenamiento se ejecutó en una NVIDIA L4 sobre Modal durante 666,93 segundos de GPU (11,12 minutos). Las etiquetas de entrenamiento fueron generadas por el modelo `kimi-k3.1-pro`, no por anotadores humanos.

## Capacidades

- Clasificación multi-etiqueta de texto en inglés sobre siete categorías de causa de retirada alimentaria.
- Aplicación de umbral plano de 0,5 por etiqueta, con supresión de `other` cuando se activa alguna etiqueta de peligro y fallback a la etiqueta de mayor probabilidad.
- Salida de probabilidades por etiqueta (verificada en el ejemplo de inferencia con valores entre 0,0 y 1,0).
- Ejecución en CPU verificada (el ejemplo de inferencia se registró en Modal CPU).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio (el backbone se carga explícitamente sin `vision_config` ni `audio_config`).
- No es un modelo generativo: no produce texto libre, solo etiquetas y probabilidades.

## Casos de uso

- Triaje de avisos de retirada de la FDA: clasificar automáticamente el campo `Reason for Recall` de nuevos avisos en las siete categorías para priorizar revisiones humanas según el tipo de peligro.
- Enrutamiento de alertas internas: dirigir cada retirada al equipo correspondiente (alérgenos, patógenos, contaminación física, etiquetado) usando las etiquetas predichas como señal de asignación.
- Etiquetado asistido de corpus históricos: procesar grandes volúmenes de avisos ya publicados para construir series temporales por tipo de causa y detectar tendencias.
- Filtrado previo en pipelines de datos: descartar o marcar avisos irrelevantes (`other`) antes de pasarlos a un modelo mayor o a un revisor humano.
- Prototipado de sistemas de vigilancia regulatoria: integrar el clasificador en un servicio ligero (271 M parámetros, ejecutable en CPU) para demos y validación de concepto.
- Investigación académica sobre clasificación multi-etiqueta en dominio regulatorio: servir como línea base reproducible con métricas por etiqueta y umbral fijo documentado.
- Análisis de duplicados y consistencia: combinar las probabilidades por etiqueta con reglas de negocio para detectar avisos con clasificación ambigua que requieran revisión.

## Benchmarks y rendimiento

Evaluación final sobre `FDARecall_test_labeled_v6.csv` (500 eventos, umbral plano 0,5 por etiqueta), comparada con el modelo docente `kimi-k3.1-pro`:

| Etiqueta / metrica | Soporte test (v6) | Precision | Recall | F1 (EmbeddingGemma 2, umbral 0,5) | F1 docente `kimi-k3.1-pro` (v6) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `allergen` | 196 | 0,9799 | 0,9949 | 0,9873 | 0,9949 |
| `pathogen` | 160 | 0,9748 | 0,9688 | 0,9718 | 0,9907 |
| `contamination` | 84 | 0,9011 | 0,9762 | 0,9371 | 0,9882 |
| `mislabeling` | 48 | 0,8810 | 0,7708 | 0,8222 | 0,8989 |
| `processing_failure` | 12 | 0,7273 | 0,6667 | 0,6957 | 0,9565 |
| `regulatory_violation` | 11 | 1,0000 | 0,8182 | 0,9000 | 1,0000 |
| `other` | 10 | 0,7778 | 0,7000 | 0,7368 | 0,8889 |
| Micro F1 | 521 | 0,9481 | 0,9463 | 0,9472 | 0,9817 |
| Macro F1 | — | — | — | 0,8644 | 0,9597 |
| Exact Match | 500 | — | — | 465/500 (93,0 %) | 486/500 (97,2 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,6 GB en safetensors; con pesos en FP32 el modelo ronda 1,1 GB, y en `bf16` aproximadamente 0,55 GB. Añadiendo activaciones para `max_length=256` y batch pequeño, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA L4 (Modal) y verificó la inferencia en CPU.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (por ejemplo GTX 1650, RTX 3050, RTX 4060, RTX 4090) y también en CPU.
- Opciones de despliegue: `transformers` (probado con `torch==2.6.0` y `transformers==5.26.0`, más `safetensors`, `sentencepiece` y `protobuf`); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se indica que la inferencia de ejemplo se ejecutó en CPU de Modal sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | F1 / rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- | --- |
| `nicomanet/fda-recall-sorter-embeddinggemma-2` | 271 M | no disponible (`max_length=256` en entrenamiento) | Clasificacion multi-etiqueta de causas de retirada FDA | Micro F1 0,9472; Macro F1 0,8644; Exact Match 93,0 % | Apache 2.0 + Gemma Prohibited Use Policy | Hugging Face y Kaggle (`mwashington4/fda-recall-sorter-embeddinggemma-2`) |
| `kimi-k3.1-pro` (docente) | no disponible | no disponible | Clasificacion / generacion general | Micro F1 0,9817; Macro F1 0,9597; Exact Match 97,2 % | no disponible | no disponible |
| `google/embeddinggemma-2` (base) | 271 M (backbone) | no disponible | Embeddings de texto | no disponible para esta tarea | Apache 2.0 (segun README) + Gemma Prohibited Use Policy | Hugging Face |

No se dispone de otros clasificadores comparables en la información proporcionada. La comparativa con el docente muestra una brecha de 0,0345 puntos de Micro F1 y 0,0953 de Macro F1, concentrada en las etiquetas raras (`processing_failure`, `other`, `mislabeling`).

## Limitaciones y advertencias

- Las etiquetas de entrenamiento de 7.582 eventos fueron escritas por el modelo `kimi-k3.1-pro`, no por anotadores humanos.
- La clave de test de 500 eventos fue etiquetada por un modelo (`GPT Astra`), revisada por `Claude` y con los casos difíciles resueltos por Marcus; 37 de los 500 eventos siguen marcados como `unsure=true`.
- Varias reglas de etiquetado (`TAG_RULES.md`) se escribieron después de revisar errores del test; las etiquetas de entrenamiento son anteriores a las reglas 8 a 16, por lo que el modelo aprendió reglas previas y no se reentrenó.
- Se eliminaron 73 eventos casi duplicados (211 filas que coincidían con motivos del test tras normalizar mayúsculas, espacios y caracteres de control) para formar `FDARecall_train_v2.csv`.
- Las etiquetas raras tienen muy pocos ejemplos en test (`processing_failure`: 12, `regulatory_violation`: 11, `other`: 10; entre 11 y 13 en la clave v4), por lo que su F1 por etiqueta puede variar notablemente con pocos eventos.
- Es un research preview: no debe usarse para decisiones de seguridad alimentaria, determinaciones de cumplimiento ni alertas públicas de retirada.
- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- Riesgo de alucinación no aplicable en sentido generativo (no produce texto libre), pero sí riesgo de clasificación errónea en casos ambiguos o con vocabulario fuera de distribución.
- La licencia Apache 2.0 va acompañada de la obligación de cumplir la Gemma Prohibited Use Policy de Google.
- El modelo no dispone de datos sobre sesgos demográficos o de dominio más allá de las advertencias de etiquetado anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/fda-recall-sorter-embeddinggemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Kaggle: `mwashington4/fda-recall-sorter-embeddinggemma-2` (referenciado en la model card; sin URL completa en la información disponible)
- Licencia Gemma: https://ai.google.dev/gemma/docs/gemma_4_license
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
