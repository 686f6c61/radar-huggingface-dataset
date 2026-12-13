# sxrhl/reviewsense-distilbert-hotel-sentiment

## Resumen

ReviewSense es un modelo de clasificación de texto obtenido por fine-tuning de `distilbert-base-uncased` sobre reseñas de hoteles en inglés del dataset `jniimi/tripadvisor-review-rating`. Clasifica cada reseña en tres clases de sentimiento (negativa, neutra o positiva) a partir de la puntuación en estrellas del huésped. Lo desarrolla el usuario `sxrhl` como proyecto individual del curso *Mastering Prompt Engineering for Generative AI* de la Universidad de Bahçeşehir, y alimenta el paso de análisis de sentimiento de un chatbot llamado ReviewSense.

Se trata de un modelo encoder-only de la familia DistilBERT, con 66.955.779 parámetros reales en safetensors (incluye la cabeza de clasificación de tres etiquetas), una longitud máxima de entrada de 256 tokens y un tamaño de repositorio de 0,3 GB. No es un modelo generativo ni conversacional: es un clasificador discriminativo de una sola pasada, pensado para etiquetar texto corto con baja latencia y coste mínimo.

Su relevancia práctica es acotada pero clara: sirve como ejemplo reproducible de fine-tuning ligero en una T4 de Google Colab y como componente de triaje de reseñas en un pipeline mayor. Con 34 descargas y ningún "like" en el momento de la consulta, es un artefacto de demostración académica, no un modelo de producción validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only destilado de BERT), con cabeza de clasificación de secuencia de 3 etiquetas |
| Parametros totales | 66.955.779 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento; entradas más largas se truncan) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32; no se documentan variantes GGUF, ONNX ni int8) |
| Idiomas soportados | inglés (`language: en` en la model card; el campo de idiomas de Hugging Face figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

La base es `distilbert-base-uncased`, un transformer encoder-only de 6 capas obtenido por destilación de BERT-base, con tokenizador WordPiece sin distinción de mayúsculas. Sobre el vector del token `[CLS]` se añade una cabeza lineal de tres salidas que se entrena de extremo a extremo para clasificación multiclase.

El ajuste fino se hizo sobre reseñas de hoteles de TripAdvisor en inglés, con etiquetas derivadas de la puntuación global: 1–2 estrellas se mapean a negativa, 3 a neutra y 4–5 a positiva. El split es estratificado 80/10/10 (entrenamiento, validación y test), pero el conjunto de entrenamiento se balanceó a 4.000 reseñas por clase (12.000 en total), mientras que validación y test conservan la distribución natural. La configuración es de 2 épocas, learning rate 2e-5, batch size 16, weight decay 0,01, longitud máxima de 256 tokens y selección del mejor checkpoint por macro-F1 de validación. El entrenamiento se ejecutó en una GPU T4 de Google Colab en fp16. No se documenta uso de RLHF, DPO ni ninguna innovación de decodificación (no aplica, al no ser un modelo generativo).

## Capacidades

- Clasificación de sentimiento en tres clases (negativa, neutra, positiva) sobre texto en inglés.
- Etiquetado de reseñas cortas de dominio hotelero con una única pasada del encoder.
- Integración directa con `transformers.pipeline("text-classification")` y soporte de truncado automático.
- Inferencia por lotes con throughput alto gracias a su tamaño reducido (67 M de parámetros).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, visión, audio ni generación de texto libre.
- Capacidad multilingüe: no disponible; el modelo está entrenado y declarado solo para inglés.

## Casos de uso

- Triaje de reseñas en un panel de reputación hotelera: clasificar automáticamente cada nueva reseña como negativa, neutra o positiva para enrutarla al equipo adecuado; el coste por inferencia es mínimo al ser un encoder de 67 M de parámetros.
- Componente de sentimiento dentro de un chatbot de atención al cliente: el modelo etiqueta el turno del usuario antes de que el sistema generativo decida la respuesta, tal como hace el propio chatbot ReviewSense.
- Monitorización de flujo de opiniones en tiempo casi real: procesar lotes de reseñas de TripAdvisor con `pipeline` y agregar la distribución de clases por hotel o por periodo.
- Filtro previo en pipelines de moderación: descartar o priorizar reseñas negativas para revisión humana, reduciendo el volumen que llega a los revisores.
- Señal auxiliar para sistemas de ranking: incorporar la probabilidad de clase como característica en un modelo de puntuación de establecimientos.
- Base de partida para fine-tuning en otros dominios: al ser un DistilBERT con licencia Apache 2.0 y un script de entrenamiento público en GitHub, sirve como plantilla reproducible para clasificación de reseñas en otros sectores (restaurantes, productos, transporte).
- Docencia y experimentación: ejemplo completo de ajuste fino con split estratificado, balanceo de clases y selección por macro-F1, ejecutable en una T4 gratuita.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de test no visto, 20.130 reseñas):

| Split | Reseñas | Accuracy | Macro-F1 |
|---|---|---|---|
| Validación (época 2) | 20.129 | 0,843 | 0,758 |
| Test (no visto) | 20.130 | 0,845 | 0,762 |

Dato adicional de la model card: la clase neutra es la más débil, con precisión aproximada de 0,48. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (67 M de parámetros, ~268 MB de pesos); en fp16 unos 134 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una T4, una RTX 3060 o incluso CPU son suficientes para inferencia.
- Cabe en cualquier GPU de consumo actual e incluso en entornos sin GPU; el entrenamiento original se completó en una T4 de Colab.
- Opciones de despliegue: `transformers` (pipeline nativo), `optimum`/ONNX Runtime para exportación, y `torch.compile` para reducir latencia. No se documentan artefactos para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no encaja en esos servidores.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera del orden de milisegundos por lote en GPU moderna, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReviewSense DistilBERT (este) | 66,9 M | 256 tokens | Clasificación 3 clases, inglés | Apache 2.0 | Hugging Face, 34 descargas |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~67 M | 512 tokens | Clasificación binaria, inglés | Apache 2.0 | Hugging Face, ampliamente usado |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 tokens | Clasificación 3 clases, inglés | MIT (según repositorio) | Hugging Face |
| `nlptown/bert-base-multilingual-uncased-sentiment` | ~178 M | 512 tokens | Clasificación 1–5 estrellas, multilingüe | MIT (según repositorio) | Hugging Face |

Los datos de los tres modelos alternativos proceden de conocimiento general de sus repositorios; no se han verificado contra una búsqueda web en esta ficha. En rendimiento, el único dato fiable es el del modelo evaluado (accuracy 0,845, macro-F1 0,762 en test); no hay comparación directa publicada con las alternativas.

## Limitaciones y advertencias

- La clase neutra es claramente la más débil: precisión aproximada de 0,48, con muchas reseñas positivas clasificadas como neutras. El propio autor lo atribuye al sobremuestreo de neutras en el entrenamiento y a la ambigüedad entre 3 y 4 estrellas.
- Solo inglés y solo dominio hotelero: no se ha validado en otros idiomas ni en reseñas de otros sectores.
- Entradas de más de 256 tokens se truncan, lo que puede eliminar la parte de la reseña que contiene la señal de sentimiento.
- La puntuación en estrellas es un proxy imperfecto del sentimiento: una reseña de 4 estrellas puede contener críticas duras y una de 2 estrellas puede ser irónica o mixta.
- Riesgo de alucinación: no aplica en sentido estricto (no genera texto), pero sí hay riesgo de clasificación errónea fuera de distribución.
- Sesgos: no se documenta ningún análisis de sesgo por género, nacionalidad o tipo de establecimiento; el dataset de TripAdvisor puede sobrerrepresentar ciertos perfiles de viajero.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un proyecto académico sin garantías ni mantenimiento; el autor lo declara explícitamente como demostración de estudiante no afiliada a ninguna empresa hotelera.
- No hay model card con evaluación de robustez ante texto adversario, erratas o jerga; para producción conviene validar con un conjunto propio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sxrhl/reviewsense-distilbert-hotel-sentiment
- Dataset de entrenamiento: https://huggingface.co/datasets/jniimi/tripadvisor-review-rating
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Código del proyecto: https://github.com/sxrhl/Hotel-Review-Advisor
