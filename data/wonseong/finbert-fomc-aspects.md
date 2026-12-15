# Wonseong/FinBERT-FOMC-aspects

## Resumen

FinBERT-FOMC-aspects es un modelo de clasificación de sentimiento condicionado por aspecto, desarrollado por el usuario Wonseong sobre el modelo base ZiweiChen/FinBERT-FOMC. Resuelve un problema específico del análisis de comunicados de la Reserva Federal (FOMC): una misma frase puede ser positiva para el crecimiento y negativa para la inflación al mismo tiempo, y los modelos de sentimiento de salida única colapsan esa tensión en una sola puntuación que, además, tiende a reflejar el crecimiento porque el lenguaje sobre actividad real domina el corpus.

El modelo recibe un par de textos: el primero es el aspecto (`growth`, `employment` o `inflation`) y el segundo es la frase del FOMC. Devuelve una etiqueta Negative, Neutral o Positive condicionada a ese aspecto. Es un BERT base con 109,7 millones de parámetros y ventana de contexto típica de BERT (512 tokens), afinado sobre 10.500 filas de frases del FOMC expandidas a tres aspectos. Su relevancia actual radica en que ofrece una forma estructurada de medir el dilema crecimiento-empleo-inflación que la Fed gestiona explícitamente en su mandato dual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, clasificación de secuencias con entrada de par de textos) |
| Parametros totales | 109.754.115 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; arquitectura BERT, típicamente 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | ZiweiChen/FinBERT-FOMC |
| Tarea | text-classification (aspect-conditioned sentiment) |
| Etiquetas | Negative (0), Neutral (1), Positive (2) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un BERT base (encoder transformer) adaptado a clasificación de secuencias con entrada de par de textos: el primer segmento codifica el nombre del aspecto y el segundo la frase del FOMC. El backbone proviene de ZiweiChen/FinBERT-FOMC (Gössi et al., ICAIF '23), un modelo financiero preentrenado sobre comunicados del FOMC, que a su vez se afina aquí para la tarea de sentimiento condicionado por aspecto.

Los datos de entrenamiento consisten en 10.500 filas de frases del FOMC (9.581 frases únicas) expandidas a los tres aspectos. La procedencia de las etiquetas está totalmente divulgada: 1.405 filas etiquetadas por humanos y 9.095 filas etiquetadas mediante zero-shot con un modelo de 20B parámetros (`oss-20b`). El conjunto de evaluación (holdout) está separado por frases (sentence-grouped, leakage-guarded): 959 frases fuente, 1.041 filas del libro de trabajo multiplicadas por tres aspectos, es decir, 3.123 filas de evaluación. No se informa de uso de RLHF ni DPO, lo cual es coherente con una tarea de clasificación supervisada.

Un detalle técnico relevante es la convención de polaridad: las etiquetas siguen la convención de "resultado deseado" del prompt de etiquetado. Para crecimiento y empleo, Positive significa fortalecimiento; para inflación, Positive significa alivio de la presión de precios o expectativas ancladas, y Negative significa presión de precios al alza. Para construir un índice que suba con la presión inflacionaria debe usarse Negative menos Positive en el aspecto de inflación.

## Capacidades

- Clasificación de sentimiento de frases del FOMC condicionada por aspecto (crecimiento, empleo, inflación).
- Entrada de par de textos: aspecto como `text` y frase como `text_pair`.
- Salida de tres clases: Negative, Neutral, Positive.
- Evaluación por aspecto independiente sobre la misma frase (tres respuestas distintas para una misma oración).
- Inferencia mediante la librería `transformers` (BertForSequenceClassification, BertTokenizer, pipeline).
- Helper incluido `predict_aspect.py` con la clase `FinBERTFOMCModeClassifier` que fuerza el contrato de par de textos.
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Análisis de actas y comunicados del FOMC: el modelo permite puntuar cada frase del comunicado para los tres aspectos y construir series temporales de tono por aspecto, lo que captura el dilema crecimiento-empleo-inflación que un modelo de sentimiento único no puede separar.
- Investigación macroeconómica y nowcasting: los scores por aspecto pueden usarse como variables explicativas en modelos de predicción de tipos de interés, inflación o decisiones de política monetaria, aprovechando que el modelo distingue el tono sobre inflación del tono sobre crecimiento.
- Seguimiento de expectativas de mercado: al procesar discursos de miembros del FOMC y comparar el tono por aspecto con días anteriores, se pueden detectar giros de lenguaje (por ejemplo, endurecimiento en inflación sin cambio en empleo) antes de que se reflejen en los precios.
- Sistemas de alerta para mesas de renta fija: integración del clasificador en un pipeline que procese en tiempo real los comunicados publicados y genere alertas cuando el score de inflación cruce un umbral negativo, usando la convención de polaridad documentada.
- Auditoría y clasificación de corpus históricos: el modelo puede etiquetar automáticamente miles de frases del FOMC para construir datasets anotados por aspecto, aprovechando la ventana de contexto de BERT y su bajo coste de inferencia en CPU o GPU consumer.
- Análisis de riesgo de carteras: generar un índice de presión inflacionaria a partir de la diferencia Negative menos Positive en el aspecto de inflación, y usar ese índice como señal en modelos de asignación de activos.
- Docencia y divulgación económica: el helper `FinBERTFOMCModeClassifier` permite demostrar de forma interactiva cómo una misma frase recibe tres etiquetas distintas según el aspecto, ilustrando el mandato dual de la Fed.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre el holdout de 3.123 filas (1.041 filas × 3 aspectos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,879 |
| Macro F1 | 0,798 |
| Macro Precision | 0,771 |
| Macro Recall | 0,832 |

Desglose por aspecto (holdout):

| Aspecto | Accuracy | Macro F1 | Macro Precision | Macro Recall |
|---|---|---|---|---|
| growth | 0,808 | 0,790 | 0,769 | 0,821 |
| employment | 0,906 | 0,739 | 0,711 | 0,775 |
| inflation | 0,923 | 0,810 | 0,798 | 0,835 |

El autor indica además un benchmark verificado por humanos con Accuracy 0,909 y Macro F1 0,870 sobre las 377 frases del holdout cubiertas por el benchmark de consenso. El aspecto de empleo es el más débil: su split de evaluación contiene solo 56 filas Negative y el F1 de la clase Negative es 0,512 en ese aspecto. Los desgloses completos por etiqueta y las matrices de confusión están en `eval_detailed_metrics.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 para los 109,7 M de parámetros, más overhead de activaciones; en fp16 alrededor de 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); también funciona en CPU con latencias de decenas de milisegundos por frase.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en portátiles integradas.
- Opciones de despliegue: `transformers` (pipeline o BertForSequenceClassification), text-embeddings-inference (según tags del Hub), endpoints compatibles; no se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonseong/FinBERT-FOMC-aspects | 109,7 M | BERT (típ. 512) | Sentimiento condicionado por aspecto (3 aspectos) | Apache 2.0 | Hugging Face |
| ZiweiChen/FinBERT-FOMC (base) | no disponible | BERT (típ. 512) | Sentimiento financiero FOMC de salida única | no disponible | Hugging Face |
| FinBERT (ProsusAI) | ~110 M | BERT (típ. 512) | Sentimiento financiero general | no disponible | Hugging Face |

La diferencia clave frente al modelo base y frente a FinBERT genérico es la condicionalidad por aspecto: el mismo input produce tres etiquetas distintas según el aspecto consultado, mientras que los modelos de salida única colapsan la tensión crecimiento-inflación en una sola puntuación. No se dispone de comparativas numéricas publicadas frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contrato de inferencia estricto: debe pasarse un par de textos con el aspecto como `text` y la frase como `text_pair`. Llamadas con un solo texto devuelven etiquetas plausibles pero que no responden a la pregunta condicionada por aspecto.
- Polaridad contraintuitiva en inflación: Positive significa alivio de la presión de precios, no subida de precios. Un uso incorrecto de la convención invierte la señal.
- El aspecto de empleo tiene rendimiento más débil (Macro F1 0,739) y solo 56 filas Negative en evaluación, con F1 de clase Negative de 0,512; los resultados en esa clase deben tratarse con cautela.
- El 86,6 % de las etiquetas de entrenamiento (9.095 de 10.500 filas) provienen de etiquetado zero-shot con un modelo de 20B, no de anotación humana; el sesgo del etiquetador puede propagarse al clasificador.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`).
- Idioma único: inglés. No hay soporte multilingüe documentado.
- Contexto limitado a la arquitectura BERT (típicamente 512 tokens); frases o documentos más largos deben segmentarse.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base ZiweiChen/FinBERT-FOMC tiene licencia no disponible en la información proporcionada, por lo que conviene verificar la compatibilidad antes de un despliegue comercial.
- Riesgo de alucinación bajo en una tarea de clasificación, pero riesgo de sobreconfianza en etiquetas fuera de la distribución del corpus FOMC (por ejemplo, textos financieros no procedentes de la Fed).
- El paper asociado está anunciado como preprint de arXiv pero el enlace no está disponible todavía.

## Enlaces

- Hugging Face: https://huggingface.co/Wonseong/FinBERT-FOMC-aspects
- Modelo base: https://huggingface.co/ZiweiChen/FinBERT-FOMC
- Paper del modelo base (Gössi et al., ICAIF '23): no disponible en la información proporcionada
- Paper del modelo (arXiv preprint, enlace pendiente de anuncio): no disponible
- Repositorio de evaluación detallada: `eval_detailed_metrics.json` incluido en el repositorio de Hugging Face
- Helper de inferencia: `predict_aspect.py` incluido en el repositorio de Hugging Face
- Prompt de etiquetado: `zeroshot_fomc_sentiment_prompt.txt` incluido en el repositorio de Hugging Face
