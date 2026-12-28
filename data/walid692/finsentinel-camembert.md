# Walid692/finsentinel-camembert

## Resumen
FinSentinel es un clasificador de sentimiento financiero de tres clases (bearish, bullish y neutral) desarrollado por Ahmed Walid Bouanzoul bajo el identificador Walid692. Se ha construido mediante fine-tuning de CamemBERT base, un modelo transformer BERT de 110 millones de parámetros publicado originalmente por ALMANACH, sobre un conjunto etiquetado de 12.816 textos cortos en inglés procedente de Twitter Financial News y FiQA 2018. El resultado es un modelo de encoders de 110,6 millones de parámetros con ventana máxima de 128 tokens.

La propuesta de valor no es solo el clasificador, sino todo el entorno de puesta en producción que lo acompaña: inferencia servida con FastAPI, empaquetado en Docker, métricas en Prometheus y cuadros de mando en Grafana, más soporte de drift detection. En ese sentido, FinSentinel se posiciona como un ejemplo completo de MLOps aplicado a NLP financiero más que como un modelo de vanguardia en precisión.

Su relevancia ahora es fundamentalmente formativa y arquitectónica: documenta de forma transparente las cifras de evaluación (0,781 de accuracy y 0,776 de F1 ponderado sobre un 10 % reservado) y también sus defectos conocidos, como la incoherencia de etiquetas en un 6 % del conjunto o el desajuste entre el idioma de entrenamiento (inglés) y el idioma nativo del backbone (francés). El autor desaconseja explícitamente su uso para decisiones de inversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (CamemBERT base) |
| Parametros totales | 110.624.259 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (metadato `en`); no validado en francés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo es un fine-tuning del checkpoint almanach/camembert-base, un encoder BERT de 110 millones de parámetros entrenado originalmente sobre corpus en francés y publicado bajo la librería transformers. La tarea añadida es una cabeza de clasificación de secuencias con tres etiquetas (`LABEL_0` = bearish, `LABEL_1` = bullish, `LABEL_2` = neutral), ajustada sobre textos financieros cortos en inglés.

El entrenamiento se realizó durante 3 épocas con una tasa de aprendizaje de 2e-5 y una longitud máxima de 128 tokens. El conjunto de 12.816 textos etiquetados se dividió de forma estratificada por clase en 10.252 para entrenamiento, 1.282 para validación y 1.282 para test. La progresión de métricas reportada es: época 1 con 0,707 de accuracy y 0,641 de F1 ponderado; época 2 con 0,768 y 0,756; época 3 con 0,780 y 0,772. Los datos provienen de dos fuentes públicas: zeroshot/twitter-financial-news-sentiment y pauri32/fiqa-2018. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades
- Clasificación de sentimiento financiero en tres clases (bearish, bullish, neutral) sobre titulares y noticias cortas en inglés.
- Análisis de polaridad a nivel de frase o titular, con longitud de entrada limitada a 128 tokens.
- Inferencia integrable mediante la API `pipeline("text-classification")` de transformers y compatible con Text Embeddings Inference y endpoints compatibles.
- Capacidades de monitorización asociadas al proyecto FinSentinel: servicio FastAPI con Docker, métricas Prometheus, cuadros de mando Grafana y detección de deriva (drift).
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidad de agentes, visión, audio ni modo de reflexión (etiquetas think).

## Casos de uso
- Detección de polaridad en tiempo real de titulares financieros: el modelo consume notas breves (por debajo de 128 tokens) y emite una etiqueta de sentimiento apta para agregarse en un índice de mercado o alertas internas.
- Monitorización de sentimiento en redes sociales financieras (Twitter/X): permite agregar el tono de miles de posts cortos y visualizar tendencias por ticker o sector.
- Etiquetado previo para pipelines de gestión de carteras basados en noticias: una primera fase de filtrado semántico que descarta titulares neutros y prioriza los que presentan polaridad clara.
- Módulo de análisis cualitativo en herramientas de research: complementa datos fundamentales con un indicador de tono para informes internos.
- Demostración educativa de MLOps: el repositorio sirve como referencia para servir un transformer con FastAPI, Prometheus y Grafana, monitorizar accuracy a lo largo del tiempo y detectar deriva de datos.
- Filtrado de contenido para bases de conocimiento financieras: clasificar artículos o feeds RSS para indexarlos según su tono antes de una búsqueda semántica.
- Investigación en NLP financiero: punto de partida para comparar fine-tunings de distintos backbones (en comparación con FinBERT o modelos basados en RoBERTa) sobre los mismos corpus.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7808 |
| F1 ponderado | 0,7759 |

Test: Twitter Financial News + FiQA (10 % reservado, 1.282 textos en inglés).

Desglose por clase (según la model card):

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Bearish | 0,60 | 0,52 | 0,55 |
| Bullish | 0,69 | 0,64 | 0,66 |
| Neutral | 0,84 | 0,89 | 0,87 |

Progresión por época (según la model card):

| Epoch | Accuracy | F1 ponderado |
|---|---|---|
| 1 | 0,707 | 0,641 |
| 2 | 0,768 | 0,756 |
| 3 | 0,780 | 0,772 |

No se han publicado resultados comparativos con otros modelos financieros (FinBERT, FinBERT-tone, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: en torno a 0,44 GB en fp32 (110 M de parámetros × 4 bytes), aproximadamente 0,22 GB en fp16 y del orden de 0,11 GB en cuantización int8.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, T4, A10G, L4, A100 y H100. Para inferencia en CPU es viable en producción de baja concurrencia.
- Cabe en consumer GPU: sí, en cualquier GPU doméstica desde modelos de gama media-baja.
- Opciones de despliegue: transformers (`pipeline`), Text Embeddings Inference (metadato `text-embeddings-inference` en las tags), Endpoints compatible, servidor FastAPI del repositorio FinSentinel, Docker. No se menciona compatibilidad con vLLM, llama.cpp ni Ollama, aunque llama.cpp/GGUF no se documenta en esta ficha.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño del modelo y la ventana de 128 tokens, la latencia esperada en GPU es de milisegundos por documento, pero no hay cifras oficiales.

## Comparativa con modelos similares
No se han publicado comparativas con modelos de la misma categoría en la información proporcionada. Como referencia estructural, FinSentinel se apoya en un backbone CamemBERT base (110 M de parámetros, encoder BERT multilingüe/francés) afinado a clasificación en inglés; son alternativas típicas de la categoría otros fine-tunings de tipo FinBERT/FinBERT-tone basados en BERT base o RoBERTa, pero no hay datos disponibles en esta ficha para comparar parámetros, contexto, rendimiento, licencia o disponibilidad.

## Limitaciones y advertencias
- No validado en francés: aunque el backbone CamemBERT es un modelo francés, los datos etiquetados están en inglés. En las frases en francés usadas para probar la monitorización el modelo nunca predijo "bearish".
- Etiquetas incorrectas en parte del corpus: las clases de FiQA estaban numeradas de forma distinta, por lo que 761 textos (6 %) llevan la clase errónea tanto en entrenamiento como en test.
- Desbalance de clases: aproximadamente el 64 % de los textos están etiquetados como neutral, lo que empuja al modelo a predecir esa clase.
- Recalls bajos en bearish (0,52) y bullish (0,64): el modelo detecta aproximadamente la mitad de las noticias negativas. El F1 global oculta esta brecha.
- Riesgo de alucinación: menor que en LLM generativos, pero existe la posibilidad de clasificar erróneamente noticias ambiguas o con vocabulario financiero específico no visto en entrenamiento.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución, aunque el autor desaconseja de forma explícita su uso para decisiones de inversión.
- Ámbito restringido: solo clasificación de textos cortos (≤ 128 tokens) en inglés y dominio financiero.
- No soporta tool calling, agentes ni generación de texto: es un clasificador, no un modelo conversacional.
- Versión corregida planificada por el autor: primero corregir las etiquetas y después cambiar el backbone por uno que coincida con el idioma de los datos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Walid692/finsentinel-camembert
- Repositorio de código: https://github.com/AhmedWalidbou/FinSentinel
- Documentación de monitorización: https://github.com/AhmedWalidbou/FinSentinel/blob/main/docs/monitoring.md
- Perfil del autor en GitHub: https://github.com/AhmedWalidbou
- LinkedIn del autor: https://www.linkedin.com/in/ahmed-walid-bouanzoul-25648328b/
- Modelo base CamemBERT: https://huggingface.co/almanach/camembert-base
- Dataset Twitter Financial News Sentiment: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset FiQA 2018: https://huggingface.co/datasets/pauri32/fiqa-2018
