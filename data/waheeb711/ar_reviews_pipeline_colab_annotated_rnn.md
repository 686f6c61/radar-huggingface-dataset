# waheeb711/ar_reviews_pipeline_colab_annotated_RNN

## Resumen

`waheeb711/ar_reviews_pipeline_colab_annotated_RNN` es un paquete de código y pesos publicado por el usuario waheeb711 el 23 de diciembre de 2026 para el análisis de sentimiento en revisiones en árabe. El repositorio no contiene un modelo entrenado desde cero: agrupa el ajuste fino de un transformer, scripts de entrenamiento alternativos, un servidor FastAPI con interfaz web bilingüe y una interfaz Gradio lista para Colab. El modelo base es `CAMeL-Lab/bert-base-arabic-camelbert-mix`, un BERT de 12 capas con unos 110 millones de parámetros y 0,2 GB de pesos en safetensors.

La tarea declarada es la clasificación de revisiones árabes en tres clases (`Positive`, `Mixed`, `Negative`), aunque el único checkpoint publicado está ajustado únicamente sobre la clase `Positive`. Esa contradicción entre la tarea declarada y el artefacto real es el dato más importante para cualquier evaluador: la métrica de accuracy de 1,0 procede de un conjunto de prueba con una sola clase, por lo que no mide la capacidad de clasificación tricategórica. El pipeline incluye, además, un clasificador léxico de reserva (`lexicon-fallback`) que permite arrancar la API sin modelo cargado.

Su relevancia es limitada y de carácter didáctico o experimental: sirve como plantilla reproducible de extremo a extremo (normalización de texto árabe, entrenamiento, servicio y demo) más que como modelo listo para producción. La licencia MIT y el bajo requisito de recursos lo hacen accesible en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BertForSequenceClassification) de 12 capas, con ruta alternativa Embedding + BiLSTM |
| Parametros totales | Aproximadamente 110 millones (camelbert-mix, bert-base multilingual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima configurada en el entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Arabe (ar); el texto en ingles no se clasifica de forma fiable |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo principal es un ajuste fino de `CAMeL-Lab/bert-base-arabic-camelbert-mix`, un encoder transformer de 12 capas con unos 110 millones de parámetros, configurado como `BertForSequenceClassification`. El ajuste se realizó con longitud máxima de 256 tokens, tasa de aprendizaje 2e-5, tamaño de lote 16 (32 en validación), 3 épocas, `weight_decay=0.01`, precisión mixta `fp16` y selección del mejor checkpoint por `f1_macro`. Existe un script alternativo `train_rnn_classifier.py` que implementa un clasificador Embedding + BiLSTM bidireccional entrenado durante 8 épocas con lote 64.

Los datos de partida son `ar_reviews_100k.tsv`, con 99.999 registros válidos repartidos a partes iguales entre las tres clases (33.333 por clase). El preprocesado (`preprocess_arabic.py`) aplica normalización Unicode NFKC, eliminación de diacríticos y elongación, unificación de alef/ya y hamzas, reducción de la elongación expresiva (de tres o más letras a dos), normalización de espacios antes de puntuación y sustitución de URLs y correos por `<URL>` y `<EMAIL>`, conservando el texto original en `text_original`. La partición es estratificada 80/10/10 con semilla 42. No hay información sobre RLHF, DPO ni ajuste por preferencias. El único checkpoint publicado se entrenó sobre la clase `Positive` exclusivamente, lo que invalida su uso para inferencia tricategórica.

## Capacidades

- Clasificación de texto en árabe para una única etiqueta (`Positive` en el checkpoint publicado); la tarea tricategórica está definida en el código pero no entrenada.
- Preprocesado específico de árabe: normalización de hamzas, alef/ya, diacríticos, elongación y anonimización de URLs y correos.
- Ruta alternativa de clasificación mediante Embedding + BiLSTM.
- Servicio HTTP con FastAPI y endpoints `GET /`, `GET /health` y `POST /predict`.
- Interfaz web bilingüe árabe/inglés y demo Gradio pensada para Google Colab.
- Analizador léxico de reserva con manejo de negación, énfasis y contraste (`لكن`) cuando no hay checkpoint cargado.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un clasificador de secuencia puro.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación rápida de reseñas de producto en árabe de forma experimental: con el checkpoint ajustado sobre `Positive`, solo es viable como detector positivo/no positivo y requiere revisar la salida con umbral manual.
- Plantilla reproducible de pipeline NLP: el repositorio documenta normalización, entrenamiento con `Trainer`, evaluación y despliegue con FastAPI, lo que sirve como base para proyectos de analítica de opiniones en árabe.
- Prototipado de API de análisis de sentimiento: `POST /predict` devuelve `text_original`, `text_clean`, etiqueta, etiqueta en árabe, confianza y distribución de puntuaciones, útil para integrar en demos y validar la interfaz antes de entrenar el modelo completo.
- Demo interactiva para talleres o docencia: la interfaz Gradio lista para Colab permite mostrar el ciclo completo desde la limpieza de texto hasta la inferencia sin infraestructura propia.
- Análisis de reseñas de hoteles y servicios en árabe estándar y dialectos frecuentes, siempre que se ejecute primero el entrenamiento tricategórico con `train_arabic_classifier.py` sobre `ar_reviews_clean.tsv`.
- Filtrado previo de grandes volúmenes de opiniones en árabe: el modelo de 110 millones de parámetros puede procesar lotes en una GPU de consumo para priorizar las reseñas que requieran revisión humana.
- Investigación sobre robustez dialectal: el conjunto equilibrado de 100.000 registros permite medir la variación de precisión entre dialectos y dominios.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` del repositorio:

| Modelo | Tarea | Conjunto | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| waheeb711/ar-reviews-camelbert (Positive-only fine-tune) | text-classification | waheeb711/ar-reviews-100k-clean | Accuracy (single-class Positive test split, 1591 rows) | 1,0 | No |

Según la model card, el informe de clasificación asociado reporta precision, recall y F1 de 1,0 para `Positive` y una matriz de confusión `[[1591]]`. Todos esos valores corresponden a un conjunto de prueba de una sola clase, por lo que no representan el rendimiento en la clasificación de tres clases. No hay resultados publicados para `Mixed`, `Negative`, `f1_macro` ni para la ruta BiLSTM. La model card indica explícitamente que no se ha ejecutado todavía el entrenamiento tricategórico sobre `ar_reviews_clean.tsv`.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en FP32 para 110 millones de parámetros y unos 0,25 GB en FP16; el repo de pesos ocupa 0,2 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia; para el entrenamiento documentado con `fp16` y lotes de 16 se recomienda una GPU con 8 GB o más.
- Caben en GPU de consumo: RTX 3060, RTX 4060 Ti, RTX 4090 y GPUs integradas de memoria compartida con cuantización no documentada.
- Opciones de despliegue: FastAPI con Uvicorn (incluido en el repositorio), Gradio en Colab y, por ser un modelo BERT estándar sobre `transformers`, también es compatible con vLLM, TGI y llama.cpp; el repositorio solo documenta `pip install fastapi uvicorn` y `python api_server.py`.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota operativa: el servidor selecciona automáticamente el modelo en el orden `outputs/model`, después `outputs_rnn/rnn_model.keras` y, si no existe ninguno, cae al analizador léxico. En un entorno sin weights, la instalación funciona pero la salida no procede de un transformer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| waheeb711/ar_reviews_pipeline_colab_annotated_RNN | ~110 M (base camelbert-mix) | 256 tokens | Clasificacion binaria efectiva (Positive) | MIT | Hugging Face, 0 descargas, 1 like |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens | Encoder preentrenado multilingue / arabe | MIT (segun modelo base) | Amplia, publicado por CAMeL Lab |
| Modelo tricategorico sobre el mismo dataset | ~110 M | 256 tokens | Clasificacion Positive/Mixed/Negative | MIT (mismo dataset) | No existe checkpoint publicado; requiere entrenamiento propio |

No se dispone de resultados comparativos de benchmarks entre estos modelos en la información proporcionada, salvo la accuracy de una sola clase del checkpoint publicado.

## Limitaciones y advertencias

- El checkpoint publicado está entrenado solo con la clase `Positive`. Su uso para estimar la distribución de probabilidad de `Positive`, `Mixed` y `Negative` no es fiable; la accuracy de 1,0 no debe interpretarse como rendimiento tricategórico.
- El servidor cae a un analizador léxico cuando falta el modelo. Esa ruta es aproximada y falla en ironía, insinuaciones, dialectos no cubiertos y reseñas largas con múltiples aspectos.
- Sesgos potenciales: la precisión varía según dialecto y dominio (hoteles frente a tecnología o política) en función de la distribución de los datos de entrenamiento; no se recomienda su uso para evaluar a personas ni para decisiones sensibles.
- No hay corrección ortográfica de diccionario: el preprocesado se limita a normalización Unicode, hamzas, elongación y enlaces, conservando el texto original en `text_original`.
- Solo soporta árabe; los textos en inglés no se clasifican de forma fiable.
- Riesgo de alucinación propio de un clasificador: el modelo no genera texto, pero las confianzas pueden estar mal calibradas por la falta de entrenamiento tricategórico.
- Licencia MIT, sin restricciones documentadas para uso comercial, aunque la model card desaconseja explícitamente emplearlo como sistema crítico para decisiones comerciales o legales.
- Repositorio con 0 descargas y 1 like, creado el 23 de diciembre de 2026 y actualizado horas después; no hay evidencia de mantenimiento posterior.
- Los scripts y la interfaz están orientados a Colab y a la ejecución local en Windows o Linux; no se documenta soporte en contenedores ni orquestación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/waheeb711/ar_reviews_pipeline_colab_annotated_RNN
- Checkpoint publicado: https://huggingface.co/waheeb711/ar-reviews-camelbert
- Metricas del checkpoint: https://huggingface.co/waheeb711/ar-reviews-camelbert/blob/main/metrics.json
- Dataset limpio: https://huggingface.co/datasets/waheeb711/ar-reviews-100k-clean
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
