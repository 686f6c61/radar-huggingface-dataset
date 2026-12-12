# Wonseong/FinBERT-FOMC-aspects

## Resumen

FinBERT-FOMC-aspects es un modelo de clasificación de sentimiento basado en BERT, desarrollado por el usuario Wonseong, que afina el modelo ZiweiChen/FinBERT-FOMC (publicado originalmente por Gössi et al. en ICAIF '23) para una tarea de sentimiento condicionado por aspecto sobre comunicados de la Reserva Federal (FOMC). A diferencia de los modelos de sentimiento financiero de salida única, este clasifica una misma frase como Negativa, Neutral o Positiva con respecto a un aspecto explícito elegido por el usuario: crecimiento (growth), empleo (employment) o inflación (inflation). La innovación conceptual es relevante porque una misma frase del FOMC puede ser buena noticia para el crecimiento y mala para la inflación simultáneamente, y los modelos de salida única colapsan esa tensión en un solo número sesgado hacia la actividad real.

Técnicamente es un BERT base con 109.754.115 parámetros (aproximadamente 110 millones), empaquetado en safetensors y con un repositorio de 0,4 GB. El contexto efectivo es el de BERT base (512 tokens), suficiente para frases individuales del FOMC. Solo soporta inglés y se distribuye con licencia Apache 2.0. El modelo se entrenó sobre 10.500 filas de frases (9.581 frases únicas del FOMC) multiplicadas por tres aspectos, con etiquetado mixto: 1.405 filas anotadas por humanos y 9.095 generadas por etiquetado zero-shot con un LLM `oss-20b`, todo ello declarado de forma transparente en la model card.

El modelo es relevante ahora porque ofrece una alternativa ligera y desplegable en CPU para el análisis de política monetaria a nivel de frase, con métricas de holdout publicadas (accuracy 0,879 y macro F1 0,798) y un benchmark verificado por humanos (accuracy 0,909, macro F1 0,870) sobre el subconjunto de 377 frases de holdout cubiertas por el consenso humano. Su contrato de inferencia exige pasar el aspecto como primer segmento y la frase como segundo, algo que conviene respetar para no obtener etiquetas engañosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) para clasificación de secuencias con entrada de par de textos |
| Parametros totales | 109.754.115 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (BERT base; no confirmado explícitamente en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizaciones GGUF/ONNX no publicadas en el repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT para clasificación de secuencias (`BertForSequenceClassification`) con tres etiquetas de salida (Negative = 0, Neutral = 1, Positive = 2). La entrada es un par de textos: el primer segmento es el nombre del aspecto (`growth`, `employment` o `inflation`) y el segundo es la frase del FOMC. Esta formulación de par de textos permite que el mismo codificador condicione la representación de la frase al aspecto consultado, sin necesidad de cabezas de clasificación separadas por aspecto. El modelo parte de ZiweiChen/FinBERT-FOMC, ya ajustado al dominio financiero, y se afina sobre la tarea de sentimiento condicionado por aspecto.

El conjunto de entrenamiento consta de 10.500 filas de frases (9.581 frases únicas del FOMC) multiplicadas por tres aspectos. El etiquetado es mixto y completamente declarado: 1.405 filas anotadas por humanos y 9.095 filas generadas mediante etiquetado zero-shot con un LLM `oss-20b`. La evaluación se realizó sobre un holdout de 959 frases fuente con separación agrupada por frase (sentence-grouped, leakage-guarded), lo que da 1.041 filas de workbook × 3 aspectos = 3.123 filas de evaluación. No se especifican en la información disponible detalles sobre hiperparámetros, número de épocas, composición exacta del dataset más allá del recuento de filas, ni si hubo RLHF o DPO (no aplicable en un modelo de clasificación de este tamaño). El workbook de entrenamiento y el archivo `eval_detailed_metrics.json` con métricas por etiqueta y matrices de confusión están incluidos en el repositorio.

## Capacidades

- Clasificación de sentimiento condicionado por aspecto: dada una frase del FOMC y un aspecto (`growth`, `employment`, `inflation`), devuelve una etiqueta Negativa, Neutral o Positiva con su puntuación.
- Entrada de par de textos: el modelo distingue explícitamente el aspecto consultado de la frase analizada, lo que permite obtener tres respuestas distintas para la misma frase.
- Análisis de lenguaje de política monetaria: entrenado específicamente sobre frases del FOMC (comunicados, actas y material relacionado), no sobre texto financiero genérico.
- Tres etiquetas de salida con probabilidades: útil para umbralizar o agregar señales a nivel de documento.
- Capacidad multilingüe: no, únicamente inglés.
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades especiales: no dispone de modo thinking, visión ni audio; es un clasificador discriminativo.

## Casos de uso

- Análisis de sentimiento de comunicados del FOMC a nivel de frase: se pasa cada frase del comunicado junto con cada uno de los tres aspectos para obtener una señal desagregada de cómo se percibe el crecimiento, el empleo y la inflación, en lugar de una única puntuación global sesgada hacia la actividad real.
- Seguimiento de la evolución del tono de la Fed en el tiempo: al aplicar el modelo a los comunicados históricos del FOMC, se puede construir una serie temporal de sentimiento por aspecto y comparar reuniones consecutivas para detectar giros de política monetaria.
- Investigación académica en finanzas y macroeconomía: el modelo sirve como instrumento reproducible para medir el tono del banco central por dimensión (crecimiento, empleo, inflación), con métricas de holdout y benchmark humano publicados que permiten citar su fiabilidad.
- Señalización para estrategias de trading macro o de tipos de interés: la desagregación por aspecto permite construir factores de sentimiento específicos de inflación o empleo que alimenten modelos de predicción de movimientos en la curva de tipos.
- Análisis de actas y discursos de miembros del FOMC: aunque el modelo se entrenó sobre frases del FOMC, su formulación de par de textos permite aplicarlo a otros textos de política monetaria en inglés, siempre que se respete el contrato de inferencia.
- Monitorización de noticias y comunicados en tiempo real: al ser un modelo de 110 millones de parámetros, se puede desplegar en CPU o en una GPU consumer con latencias bajas, lo que facilita su integración en pipelines de procesamiento de noticias financieras.
- Control de calidad y auditoría de modelos de sentimiento de salida única: permite comparar la etiqueta global de un modelo tradicional con las tres etiquetas por aspecto para detectar frases ambiguas o mal clasificadas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente, `verified: false` en el model-index) sobre el holdout de 3.123 filas (959 frases fuente × 3 aspectos):

| Metrica | Valor |
|---|---|
| Holdout accuracy | 0,879 |
| Holdout macro F1 | 0,798 |
| Holdout macro precision | 0,771 |
| Holdout macro recall | 0,832 |

Desglose por aspecto (holdout):

| Aspecto | Accuracy | Macro F1 | Macro precision | Macro recall |
|---|---|---|---|---|
| growth | 0,808 | 0,790 | 0,769 | 0,821 |
| employment | 0,906 | 0,739 | 0,711 | 0,775 |
| inflation | 0,923 | 0,810 | 0,798 | 0,835 |

Metricas por etiqueta (holdout global):

| Etiqueta | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Negative | 0,666 | 0,778 | 0,718 | 325 |
| Neutral | 0,958 | 0,905 | 0,931 | 2.369 |
| Positive | 0,688 | 0,814 | 0,746 | 429 |

El autor reporta además un benchmark verificado por humanos (consenso) sobre las 377 frases de holdout cubiertas: accuracy 0,909 y macro F1 0,870. También se incluye el ajuste sobre el conjunto completo de entrenamiento (accuracy 0,935, macro F1 0,898) como indicador de sobreajuste, no como afirmación de rendimiento. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un BERT base de 110 millones de parámetros, los pesos en fp32 ocupan aproximadamente 0,44 GB. En fp16, unos 0,22 GB; en int8, unos 0,11 GB. Con activaciones y overhead de framework, una estimación práctica es de 1 a 2 GB de VRAM en fp32 para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs integradas modestas. También es viable en CPU para inferencia por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en muchas integradas.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles, y exportación a ONNX o cuantización a int8 mediante herramientas estándar de transformers. No se publican pesos GGUF ni soporte nativo de llama.cpp u Ollama en el repositorio.
- Latencia y throughput estimados: no disponibles de forma oficial. Por el tamaño del modelo, en una GPU moderna se espera un throughput de cientos a miles de frases por segundo en lotes, y en CPU del orden de decenas a cientos por segundo, pero estas cifras no están confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonseong/FinBERT-FOMC-aspects | 109,7 M | 512 tokens (BERT base) | Sentimiento condicionado por aspecto (growth/employment/inflation) | Apache 2.0 | Hugging Face |
| ZiweiChen/FinBERT-FOMC (modelo base) | no disponible en la información | no disponible | Sentimiento financiero sobre texto del FOMC | no disponible en la información | Hugging Face |
| FinBERT (ProsusAI) | ~110 M | 512 tokens | Sentimiento financiero genérico de salida única | no disponible en la información | Hugging Face |

La comparación con FinBERT genérico es pertinente por tamaño y arquitectura, pero este modelo se diferencia por la condición de aspecto y por el dominio específico del FOMC. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El contrato de inferencia es estricto: el primer segmento debe ser el nombre del aspecto y el segundo la frase. Pasar solo la frase a un pipeline de texto único devuelve etiquetas plausibles pero que no responden a la pregunta condicionada por aspecto.
- El aspecto "employment" es el más débil: su macro F1 en holdout es 0,739 y el F1 de la clase Negative en ese aspecto es 0,512, debido a que la partición de evaluación solo contiene 56 filas Negativas para empleo.
- El etiquetado es mayoritariamente sintético: 9.095 de las 10.500 filas provienen de etiquetado zero-shot con un LLM `oss-20b`, lo que puede introducir sesgos y errores sistemáticos que el modelo hereda.
- El rendimiento en la clase Neutral es muy alto (F1 0,931) pero en Negative y Positive baja a 0,718 y 0,746 respectivamente, lo que indica dificultad para distinguir matices de polaridad en frases ambiguas.
- Solo soporta inglés y está entrenado sobre frases del FOMC; su generalización a otros dominios financieros o a otros bancos centrales no está validada.
- Riesgo de alucinación: al ser un clasificador discriminativo no genera texto, pero puede producir etiquetas erróneas con alta confianza en frases fuera de distribución.
- Sesgos conocidos: no se documentan análisis de sesgo demográfico ni de equidad; el sesgo principal es el derivado del etiquetado sintético y de la sobrerrepresentación de la clase Neutral en los datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base ZiweiChen/FinBERT-FOMC, que no se detalla en la información disponible.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente (`verified: false`); el benchmark humano cubre solo 377 frases de holdout.
- El paper asociado está anunciado como preprint en arXiv pero el enlace no está disponible todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wonseong/FinBERT-FOMC-aspects
- Modelo base: https://huggingface.co/ZiweiChen/FinBERT-FOMC
- Métricas detalladas de evaluación: https://huggingface.co/Wonseong/FinBERT-FOMC-aspects/blob/main/eval_detailed_metrics.json
- Paper anunciado (arXiv, enlace pendiente de publicación): no disponible
- Referencia del modelo base (Gössi et al., ICAIF '23): no disponible en la información proporcionada
