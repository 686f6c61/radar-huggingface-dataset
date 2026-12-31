# RonTon17/shieldnet-phobert-03-mtl-1phase-full-s42

## Resumen

ShieldNet-PhoBERT-03-MTL (variante `M1_1phase_full`, semilla 42) es un modelo de clasificacion de texto multilingue orientado a seguridad de dominios, desarrollado por el usuario RonTon17. Se construye sobre el encoder vietnamita `vinai/phobert-base-v2` y se ajusta mediante aprendizaje multitarea (MTL) para resolver dos tareas simultaneas sobre segmentos de contenido web: deteccion binaria de contenido infractor (screening) y categorizacion en 7 clases (politica, noticias, adultos, apuestas, gaming, finanzas y otros).

El modelo tiene 136.385.033 parametros y trabaja con una longitud maxima de contenido de 256 tokens. Se entreno durante 10 epocas sobre 59.844 segmentos de 5.381 dominios y se evaluo en un conjunto de test domain-disjoint de 9.317 segmentos procedentes de 1.157 dominios no vistos. Su relevancia practica reside en que combina una primera etapa de filtrado binario (F1 macro 0,8997 en test, tasa de falsos positivos del 1,71 %) con una segunda etapa de categorizacion fina (F1 macro 0,7037), todo en un unico encoder ligero desplegable en una sola GPU.

El idioma soportado es exclusivamente vietnamita (`vi`), y el repositorio publica los pesos en formato safetensors con un tamano de 0,5 GB. No se dispone de informacion sobre licencia ni sobre la tuberia de inferencia declarada en el Hub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo RoBERTa (PhoBERT-base-v2) con cabeceras multitarea |
| Parametros totales | 136.385.033 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de contenido en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `vinai/phobert-base-v2`, un encoder RoBERTa preentrenado especificamente para vietnamita. Sobre este backbone se anaden dos cabeceras de clasificacion supervisadas de forma conjunta: una tarea binaria de screening a nivel de segmento y una tarea de clasificacion en 7 clases (C0 a C6) a nivel de segmento. El entrenamiento se realizo en una sola fase (`1phase_full`) con ponderacion igualada de tareas (`w1=1.0`, `w2=1.0`), sin incertidumbre ponderada ni learning rates diferenciados.

La configuracion de entrenamiento usa un batch size de 64 con acumulacion de gradiente 2 (batch efectivo de 256), learning rate de 2e-05, 10 epocas y sin congelacion de capas (`freeze_epochs=0`). El split es estrictamente domain-disjoint: 59.844 filas de entrenamiento (5.381 dominios), 10.926 de validacion (1.152 dominios reales) y 9.317 de test (1.157 dominios reales). El mejor checkpoint se selecciono por F1 macro de validacion (0,839122 en la epoca 2) mediante `load_best_model_at_end`. El tiempo total de entrenamiento fue de 14.380,2 segundos (unas 4 horas). No se indica si hubo RLHF, DPO ni datos sinteticos; la model card senala que el test no contiene datos sinteticos.

## Capacidades

- Clasificacion binaria de segmentos de contenido web en dos clases (infractor / no infractor), con precision y recall sobre la clase infractora reportados.
- Categorizacion multiclase en 7 categorias: C0 (violencia politica), C1 (noticias), C2 (adultos), C3 (apuestas), C4 (gaming), C5 (finanzas) y C6 (otros).
- Agregacion a nivel de dominio mediante `max`, `top2_mean` o `mean` sobre las puntuaciones de los segmentos de un mismo dominio.
- Extraccion de embeddings del encoder PhoBERT para tareas auxiliares de similitud o clasificacion.
- Inferencia en vietnamita exclusivamente; no hay soporte declarado para otros idiomas.
- No se declara tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Filtrado previo de dominios sospechosos a gran escala: clasificar cada segmento de texto en binario y agregar por dominio con `max` (PR-AUC 0,9519 en test) para priorizar inspeccion manual, reduciendo el volumen a revisar con una tasa de falsos positivos del 1,71 % a nivel de segmento.
- Moderacion de contenido en plataformas vietnamitas: aplicar la tarea binaria para bloquear segmentos infractores y la tarea multiclase para etiquetar el motivo (juego, apuestas, adultos, etc.) antes de enviar a revision humana.
- Monitorizacion de registros de dominios o feeds de noticias: ejecutar inferencia por lotes sobre titulares y descripciones en vietnamita para detectar categorias de riesgo regulatorio.
- Clasificacion de anuncios y paginas de afiliacion: usar la salida C3 (apuestas) y C5 (finanzas) para filtrar anuncios que infringen politicas de plataforma.
- Analisis de seguridad de marca: agregar las puntuaciones por dominio para detectar clusters de dominios con contenido infractor coordinado.
- Enriquecimiento de datasets de ciberseguridad: generar etiquetas automaticas multiclase sobre corpus vietnamitas para construir datasets de entrenamiento posteriores.

## Benchmarks y rendimiento

Resultados sobre el conjunto de **validación** (10.926 segmentos, 1.152 dominios) con el mejor checkpoint:

| Tarea | Accuracy | Macro F1 | Weighted F1 | PR-AUC |
|---|---:|---:|---:|---:|
| Task 1 binaria (segmento) | 0,9865 | 0,9493 | no disponible | 0,9504 |
| Task 2 7 clases (segmento) | 0,9658 | 0,7290 | 0,9656 | no disponible |

Resultados sobre el conjunto de **test domain-disjoint** (9.317 segmentos, 1.157 dominios no vistos):

| Tarea | Accuracy | Macro F1 | Weighted F1 | PR-AUC |
|---|---:|---:|---:|---:|
| Task 1 binaria (segmento) | 0,9716 | 0,8997 | no disponible | 0,9166 |
| Task 2 7 clases (segmento) | 0,9497 | 0,7037 | 0,9485 | no disponible |

F1 por clase en test (Task 2):

| C0 | C1 | C2 | C3 | C4 | C5 | C6 |
|---:|---:|---:|---:|---:|---:|---:|
| 0,0000 | 0,5171 | 0,7097 | 0,9236 | 0,8688 | 0,9350 | 0,9716 |

Rendimiento agregado a nivel de dominio en test (Task 1):

| Agregacion | PR-AUC | Precisión | Recall | F1 | Macro F1 |
|---|---:|---:|---:|---:|---:|
| `max` | 0,9519 | 0,7381 | 0,9538 | 0,8322 | 0,9037 |
| `top2_mean` | 0,9417 | 0,7823 | 0,8846 | 0,8303 | 0,9036 |
| `mean` | 0,9100 | 0,8596 | 0,7538 | 0,8033 | 0,8900 |

El modelo reporta una tasa de falsos positivos a nivel de segmento del 0,78 % en validación y del 1,71 % en test. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Al ser un encoder tipo BERT-base con 136,4 millones de parametros, la inferencia en FP32 ocupa aproximadamente 0,55 GB de pesos; en FP16/BF16 ronda los 0,28 GB, y en cuantizacion de 8 bits por debajo de 0,15 GB (estimaciones derivadas del tamano, no reportadas por el autor).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria compartida para lotes pequenos.
- Para entrenamiento o lotes grandes se recomienda una A100, H100 o L40S, aunque una RTX 4090 es suficiente con el batch efectivo de 256 indicado en la configuracion.
- Opciones de despliegue: `transformers` con PyTorch, `onnxruntime`, `optimum`, `Text Embeddings Inference` o `vLLM` (este ultimo con soporte limitado porque no es un modelo generativo). `llama.cpp` y `Ollama` no aplican por tratarse de un encoder de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de benchmarks ni de comparaciones con modelos similares en la informacion proporcionada. Como referencia estructural, los modelos comparables serian otros encoders vietnamitas basados en PhoBERT (`vinai/phobert-base-v2`, `vinai/phobert-large`) o RoBERTa multilingual, pero no hay datos de rendimiento del presente modelo frente a ellos. Se recomienda tratar cualquier comparacion como no verificada hasta disponer de resultados en el mismo conjunto de test.

## Limitaciones y advertencias

- La licencia del modelo no esta declarada; para uso comercial o redistribucion es obligatorio contactar con el autor o revisar el repositorio, ya que el modelo base PhoBERT tiene sus propias condiciones (derivadas de la licencia de PhoBERT).
- El modelo solo trabaja en vietnamita; no debe aplicarse a otros idiomas sin validacion previa.
- La clase C0 (violencia politica) obtiene F1 de 0,0000 en test porque solo existe un numero minimo de ejemplos (11 segmentos en test); no es fiable para detectar esa categoria.
- La clase C1 (noticias) tiene un F1 de 0,5171, sensiblemente inferior al resto de categorias, por lo que se recomienda umbral especifico o post-procesado.
- El modelo no genera texto ni razonamiento; es un clasificador de segmentos y no sustituye a un sistema de moderacion completo.
- El contexto de 256 tokens implica truncar textos largos; la clasificacion se realiza por segmento y requiere agregacion a nivel de dominio para decidir sobre un dominio completo.
- La evaluacion domain-disjoint reduce el rendimiento en test respecto a validacion; algunas categorias se degradan notablemente fuera de dominio.
- Existe riesgo de sesgo por la composicion del dataset de entrenamiento, que no ha sido documentada en detalle en la model card.
- Sesgos de alucinacion no aplican del mismo modo que en modelos generativos, pero si existe riesgo de falsos positivos/negativos en la tarea de screening, con una FPR del 1,71 % en test a nivel de segmento.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en produccion fuera del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RonTon17/shieldnet-phobert-03-mtl-1phase-full-s42
- Modelo base PhoBERT: https://huggingface.co/vinai/phobert-base-v2
- Paper de PhoBERT: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible
- Demo: no disponible
