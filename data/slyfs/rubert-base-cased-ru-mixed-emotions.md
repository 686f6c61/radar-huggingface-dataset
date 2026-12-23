# slyfs/rubert-base-cased-ru-mixed-emotions

## Resumen

`rubert-base-cased-ru-mixed-emotions` es un modelo de clasificación de emociones multi-etiqueta en ruso, desarrollado por el usuario `slyfs`, obtenido mediante ajuste fino completo (*full fine-tuning*) de `DeepPavlov/rubert-base-cased`. El modelo predice de forma simultánea cinco emociones (joy, sadness, surprise, fear y anger) sobre textos en ruso, con la clase neutral representada por un vector de ceros en todas las etiquetas.

El ajuste se ha realizado sobre el dataset propio `slyfs/mixed-ru-emotions`, que agrega 103.156 textos procedentes de CEDR, AIST, SemEval-2025, ruGoEmotions y conjuntos traducidos de emotion/MELD. El modelo alcanza un macro F1 de 0,7991 y un micro F1 de 0,8042 en el conjunto de test, con umbrales de decisión calibrados por emoción. Es relevante porque cubre una tarea con pocos modelos públicos específicos para ruso y porque documenta de forma explícita las limitaciones de composición del dataset (desbalance de fuentes y ruido de traducción).

La arquitectura es BERT base (transformer encoder bidireccional) con 177.857.285 parámetros, contexto máximo de entrenamiento de 128 tokens y licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional), modelo base DeepPavlov/rubert-base-cased |
| Parametros totales | 177.857.285 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos safetensors en bf16/fp32; compatible con cuantizacion dinamica via PyTorch) |
| Idiomas soportados | Ruso (ru) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo es un BERT base ruso (`DeepPavlov/rubert-base-cased`) con una cabeza de clasificación multi-etiqueta entrenada con pérdida BCE (binary cross-entropy) y `label_smoothing` de 0,1. El entrenamiento fue completo (`mode: full`), 6 épocas, learning rate 2e-5, batch size 32, `max_length` 128 y precisión bf16. Se aplicó `class_weight` con potencia 0,25 para mitigar el desbalance de clases.

El dataset Mixed-RU-Emotions contiene 103.156 filas divididas en train 72.208 / val 10.316 / test 20.632 (70/10/20, estratificado por emoción dominante). La composición por fuente es AIST ~58% (60.197 filas), ruGoEmotions ~38% (39.103), CEDR ~9% (9.410), SemEval ~5% (5.077) y emotion/MELD traducido ~2,6% (2.683). Los umbrales de decisión se ajustaron por emoción sobre validación: joy 0,4; sadness 0,5; surprise 0,65; fear 0,55; anger 0,65.

## Capacidades

- Clasificación multi-etiqueta de emociones en ruso sobre cinco etiquetas: joy, sadness, surprise, fear y anger.
- Detección de textos neutrales (todas las etiquetas a cero).
- Procesamiento de textos cortos (hasta 128 tokens), adecuado para mensajes de redes sociales, comentarios y reseñas.
- Compatible con el pipeline `text-classification` de Transformers y con `text-embeddings-inference` / endpoints compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- Capacidad multilingüe limitada al ruso.

## Casos de uso

- Moderación de comunidades en ruso: clasificar mensajes de Telegram, VK o foros en busca de contenido con carga emocional negativa (anger, fear) para priorizar revisión humana, aprovechando que el modelo fue entrenado con datos de AIST (Telegram/VK) y ruGoEmotions.
- Análisis de sentimiento a nivel de emoción en redes sociales: procesar lotes de tuits o comentarios en ruso y obtener vectores multi-etiqueta para agregar tendencias emocionales por periodo o tema.
- Atención al cliente: etiquetar automáticamente tickets y conversaciones en ruso con emociones dominantes para enrutar casos de frustración o enfado a agentes especializados.
- Investigación en psicología computacional: disponer de un baseline reproducible con métricas publicadas (macro F1 0,7991) para comparar experimentos sobre corpus rusos.
- Enriquecimiento de datasets: generar etiquetas emocionales auxiliares sobre corpus rusos no anotados antes de entrenar modelos posteriores o sistemas de recomendación de contenido.
- Monitorización de marca: detectar picos de emociones negativas (anger, fear) en menciones públicas en ruso y activar alertas tempranas.
- Filtrado previo en pipelines de moderación: usar el modelo como primera etapa de bajo coste (128 tokens, BERT base) antes de modelos generativos más caros.

## Benchmarks y rendimiento

Resultados en el conjunto de test de Mixed-RU-Emotions (20.632 ejemplos):

| Metrica | Valor |
|---|---|
| Macro F1 | 0,7991 |
| Micro F1 | 0,8042 |
| Weighted F1 | 0,8037 |
| Subset accuracy | 0,8167 |
| Hamming loss | 0,0503 |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en fp32/bf16 para el modelo completo; menos de 0,5 GB con cuantizacion dinamica a int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer sin problemas dado el tamano (177,8 M de parametros).
- Opciones de despliegue: Transformers (PyTorch), Text Embeddings Inference (TEI), endpoints compatibles; tambien es posible exportar a ONNX o cuantizar con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slyfs/rubert-base-cased-ru-mixed-emotions | 177,8 M | 128 tokens | Clasificacion multi-etiqueta de emociones (ru) | CC-BY-4.0 | Hugging Face |
| DeepPavlov/rubert-base-cased | ~178 M | 512 tokens | Modelo base ruso (encoder) | Apache-2.0 (segun modelo base) | Hugging Face |
| Modelos CEDR-only de emociones en ruso | No disponible | No disponible | Clasificacion de emociones (ru) | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Desbalance de fuentes en el dataset: AIST domina (~58%) frente a CEDR (~9%), lo que puede sesgar las predicciones hacia dominios de Telegram/VK.
- Distribucion de clases desplazada respecto a CEDR: anger 12,8% (CEDR 5,5%), surprise 13,4% (CEDR 8,1%), fear 5,6% (CEDR 7,9%), neutral 35,4% (CEDR 40,2%), joy 18,5% (CEDR 20,9%), sadness 14,3% (CEDR 18,9%).
- Multi-etiqueta escaso: solo el 0,49% del train (502 ejemplos) tiene mas de una etiqueta activa, por lo que el modelo puede predecir menos combinaciones multi-etiqueta que un modelo entrenado solo con CEDR.
- Domain shift: analisis t-SNE muestran que CEDR (LJ/Lenta/Twitter) se agrupa separadamente de AIST (Telegram/VK); la generalizacion a todos los dominios no es uniforme.
- Ruido de traduccion: los ejemplos de fear provenientes de emotion/MELD se tradujeron con `Helsinki-NLP/opus-mt-en-ru` (2.362 + 321 ejemplos tras filtrado), con posibles distorsiones semanticas.
- Contexto limitado a 128 tokens: textos mas largos se truncan.
- Solo ruso: no soporta otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; revisar obligaciones de atribucion en produccion.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de falsos positivos/negativos en emociones con umbrales calibrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slyfs/rubert-base-cased-ru-mixed-emotions
- Dataset Mixed-RU-Emotions: https://huggingface.co/datasets/slyfs/mixed-ru-emotions
- Modelo base: https://huggingface.co/DeepPavlov/rubert-base-cased
