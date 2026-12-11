# Sristi101/banglabert-fake-news-distilled

## Resumen

banglabert-fake-news-distilled es un clasificador binario de noticias falsas en bengalí (bangla), desarrollado por Sristi101. Se trata de un modelo estudiante obtenido mediante destilación de conocimiento a partir de un ensemble de cinco transformers (BanglaBERT base y large, MuRiL base, XLM-RoBERTa base y Bangla-BERT de sagorsarker), que suman aproximadamente 1.130 millones de parámetros. El estudiante resultante es un único BanglaBERT base de 110,62 millones de parámetros, lo que reduce el tamaño en un factor de 10,2 y la latencia en un factor de 7,3 respecto al profesor.

El modelo resuelve una tarea concreta y acotada: clasificar un artículo de noticias en bengalí como veraz (etiqueta 0) o falso (etiqueta 1). Está pensado para despliegue en producción a gran escala, con inferencia en FP16 sobre una única GPU Tesla T4 a 3,81 ms por artículo, lo que permite puntuar más de 50.000 artículos en pocos minutos. Su punto fuerte declarado es la alta especificidad sobre noticias veraces (99,5 %, solo 2 falsos positivos de 400), lo que minimiza las alertas erróneas en sistemas de moderación.

La relevancia actual del modelo radica en su simplicidad de integración: usa `AutoModelForSequenceClassification` estándar, no requiere `trust_remote_code=True` y se carga directamente con `transformers.pipeline("text-classification")`. La licencia Apache 2.0 facilita su uso comercial. No obstante, conviene señalar que los resultados declarados no están verificados de forma independiente y que el conjunto de evaluación es pequeño (800 muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ELECTRA (BanglaBERT), codificador bidireccional para clasificación de secuencias |
| Parametros totales | 110.618.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de entrenamiento e inferencia recomendada; límite arquitectónico de BanglaBERT no disponible) |
| Tipos de cuantizacion | no disponible (la model card solo menciona FP32 y FP16 en inferencia) |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | csebuetnlp/banglabert |
| Tarea | text-classification (binaria: 0 = Real News, 1 = Fake News) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un BanglaBERT base (arquitectura ELECTRA) adaptado como cabeza de clasificación binaria mediante `AutoModelForSequenceClassification`. La innovación principal no está en la arquitectura, sino en el proceso de destilación: se entrenaron secuencialmente cinco transformers (BanglaBERT base, BanglaBERT large, XLM-RoBERTa base, MuRiL base y Bangla-BERT) durante 3 épocas con `lr=2e-5` y `max_len=256`, y se promediaron sus logits suaves como profesor. El estudiante se entrenó con destilación de conocimiento usando temperatura T=2.0 y alpha=0.5, combinando la pérdida de destilación con la de clasificación supervisada.

Los datos de entrenamiento provienen del conjunto `bangla_fake_news_final.csv`, con 4.000 artículos balanceados (2.000 veraces y 2.000 falsos). El reparto estratificado con `random_state=42` fue de 2.880 muestras de entrenamiento, 320 de validación (selección de checkpoint por Macro F1) y 800 de test (400 veraces y 400 falsos). No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador. Tampoco se detalla la composición de fuentes del corpus ni el número total de tokens de entrenamiento, más allá de las 2.880 muestras por época.

## Capacidades

- Clasificación binaria de noticias en bengalí: devuelve la etiqueta `Real News` (0) o `Fake News` (1) con una puntuación de confianza.
- Alta especificidad sobre noticias veraces: 99,5 % de especificidad declarada (2 falsos positivos de 400 artículos reales).
- Inferencia por lotes eficiente: soporta `KeyDataset` de Hugging Face con `batch_size=64` y FP16 para puntuar decenas de miles de artículos.
- Integración directa con `transformers.pipeline`, sin código remoto ni dependencias personalizadas.
- Truncamiento configurable a 256 tokens para titulares y cuerpos de noticia de longitud moderada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. Es exclusivamente un clasificador de texto.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado únicamente en bengalí.

## Casos de uso

- Moderación de contenidos en plataformas de noticias bengalíes: el modelo puede filtrar automáticamente artículos sospechosos antes de la revisión humana, con una tasa de falsos positivos muy baja (0,5 %) que reduce la carga de revisión sobre contenido legítimo.
- Verificación de hechos a escala en redacciones: integrado en un pipeline de ingesta, permite puntuar miles de artículos al día (3,81 ms por artículo en T4) y priorizar los de mayor confianza como falsos para verificación manual.
- Monitorización de desinformación en redes sociales: dado su bajo coste computacional (2,46 GB de VRAM en FP16), puede desplegarse en una GPU de consumo o en una instancia T4 para clasificar flujos continuos de publicaciones en bengalí.
- Enriquecimiento de datasets de investigación: el script de inferencia por lotes de la model card permite etiquetar corpus de 50.000 o más artículos en minutos, útil para estudios de desinformación o para generar datos de entrenamiento adicionales.
- Filtrado previo en agregadores de noticias: se puede usar como primera etapa de un sistema de recomendación para descartar contenido falso antes de que llegue al usuario, manteniendo la latencia total del pipeline por debajo de los 10 ms por artículo.
- API de verificación para medios regionales: al ser un modelo pequeño y con licencia Apache 2.0, se puede servir con `transformers` o con un servidor de inferencia ligero (por ejemplo, un contenedor con FastAPI y `pipeline`) en infraestructura modesta, ofreciendo un endpoint de clasificación a redacciones con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de test estratificado de 800 artículos (400 veraces, 400 falsos), con `max_len=256` y GPU Tesla T4. Todos los valores son los publicados en la model card; la verificación independiente no está disponible.

| Modelo | Test Acc (%) | Macro Prec. | Macro Rec. | Macro F1 | Params totales | Latencia (ms/artículo) | VRAM inferencia (GB) |
|---|---|---|---|---|---|---|---|
| csebuetnlp/banglabert | 97,88 | 0,9789 | 0,9788 | 0,9787 | 110,62M | 3,84 | 1,96 |
| csebuetnlp/banglabert_large | 97,62 | 0,9769 | 0,9763 | 0,9762 | 336,66M | 12,59 | 5,66 |
| google/muril-base-cased | 96,25 | 0,9642 | 0,9625 | 0,9625 | 237,56M | 3,77 | 3,85 |
| xlm-roberta-base | 94,62 | 0,9486 | 0,9463 | 0,9462 | 278,05M | 3,79 | 4,46 |
| sagorsarker/bangla-bert-base | 93,88 | 0,9402 | 0,9387 | 0,9387 | 164,40M | 3,85 | 2,76 |
| Ensemble profesor (5 modelos, media de logits) | 97,38 | 0,9746 | 0,9738 | 0,9737 | 1.127,28M | 27,84 | 5,66 |
| Estudiante destilado (este modelo) | 96,50 | 0,9667 | 0,9650 | 0,9650 | 110,62M | 3,81 | 2,46 |

Rendimiento por clase del estudiante destilado:

| Clase | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| Real News (0) | 0,94 | 0,99 | 0,97 | 400 |
| Fake News (1) | 0,99 | 0,94 | 0,96 | 400 |

Matriz de confusión (`[[TN, FP], [FN, TP]]`): `[[398, 2], [26, 374]]`.

Observación: el BanglaBERT base sin destilar obtiene un F1 macro ligeramente superior (0,9787 frente a 0,9650) en esta misma partición, según los datos del autor. La ventaja del modelo destilado es la reducción de latencia y tamaño frente al ensemble, no una mejora sobre el modelo base individual.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,46 GB en FP16 (dato declarado por el autor en T4); en FP32 se puede estimar en torno a 2 GB adicionales, aunque no se publica una cifra exacta.
- GPU recomendadas: NVIDIA Tesla T4 (referencia de los benchmarks), así como cualquier GPU con al menos 4 GB de VRAM para FP16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, dado el reducido tamaño del modelo.
- Opciones de despliegue: `transformers.pipeline` (soporte nativo), servidores de inferencia estándar compatibles con modelos `AutoModelForSequenceClassification`. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo ELECTRA de clasificación, estas herramientas de generación no son el entorno natural.
- Latencia y throughput: 3,81 ms por artículo en T4 con FP16 y `max_len=256`; con `batch_size=64` el autor indica que se puntúan más de 50.000 artículos en pocos minutos en una sola T4.
- Entrenamiento: 166,51 s y 2,05 GB de VRAM pico en T4 (dato del autor).

## Comparativa con modelos similares

| Modelo | Params | Contexto | F1 macro (test 800) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banglabert-fake-news-distilled (este) | 110,62M | 256 | 0,9650 | Apache 2.0 | Hugging Face |
| csebuetnlp/banglabert | 110,62M | 256 (recomendado) | 0,9787 | no disponible en la información | Hugging Face |
| csebuetnlp/banglabert_large | 336,66M | 256 (recomendado) | 0,9762 | no disponible en la información | Hugging Face |
| google/muril-base-cased | 237,56M | 256 (recomendado) | 0,9625 | no disponible en la información | Hugging Face |
| Ensemble profesor (5 modelos) | 1.127,28M | 256 | 0,9737 | no disponible en la información | no disponible como artefacto único |

La comparación se limita a los modelos evaluados por el autor en la misma partición de test. No se dispone de comparaciones con otros clasificadores de noticias falsas en bengalí fuera de este conjunto.

## Limitaciones y advertencias

- El conjunto de evaluación es pequeño (800 muestras) y los resultados no están verificados de forma independiente (`verified: false` en el model-index). La precisión real en dominios distintos puede diferir.
- El modelo base sin destilar obtiene un F1 macro superior (0,9787) en la misma partición según los datos del autor; la destilación sacrifica algo de rendimiento a cambio de velocidad y tamaño, no al revés.
- Sesgos conocidos: no se documentan análisis de sesgo por fuente, región, temática o estilo periodístico. El corpus de entrenamiento (4.000 artículos) es reducido y su composición no se detalla, lo que puede limitar la generalización a medios o registros no representados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en textos ambiguos, satíricos, de opinión o con titulares engañosos pero cuerpo veraz.
- Limitación de longitud: el truncamiento a 256 tokens puede descartar información relevante en artículos largos; el modelo solo ve el inicio del texto.
- Limitación de idioma: solo bengalí; no se ha evaluado en otras lenguas ni en code-mixing bengalí-inglés, frecuente en redes sociales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la exactitud de las métricas declaradas.
- En producción, se recomienda calibrar el umbral de decisión y validar sobre una muestra representativa del dominio objetivo antes de automatizar decisiones editoriales o de moderación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sristi101/banglabert-fake-news-distilled
- Modelo base BanglaBERT: https://huggingface.co/csebuetnlp/banglabert
- BanglaBERT large: https://huggingface.co/csebuetnlp/banglabert_large
- MuRiL base: https://huggingface.co/google/muril-base-cased
- XLM-RoBERTa base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Bangla-BERT de sagorsarker: https://huggingface.co/sagorsarker/bangla-bert-base
- Documentación de `transformers.pipeline`: https://huggingface.co/docs/transformers/main_classes/pipelines
