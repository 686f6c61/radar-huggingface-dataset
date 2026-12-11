# tinylens/financial-sentiment-small

## Resumen

`tinylens/financial-sentiment-small` es un clasificador de texto en inglés especializado en análisis de sentimiento financiero, desarrollado por el usuario tinylens. Etiqueta noticias financieras, titulares y publicaciones como positivas, negativas o neutras, empleando exactamente el mismo orden de etiquetas que FinBERT (`0 positive`, `1 negative`, `2 neutral`), de modo que el código escrito para FinBERT funciona cambiando únicamente el nombre del modelo. Deriva del modelo base `nreimers/MiniLM-L6-H384-uncased` mediante fine-tuning.

Su relevancia radica en dos factores. Por un lado, su licencia Apache-2.0 permite uso comercial sin las restricciones de FinBERT (CC BY-NC-SA 4.0). Por otro, su tamaño reducido de 22,7 millones de parámetros (frente a los 109 millones de FinBERT) lo hace aproximadamente 6 veces más rápido en CPU, con un macro-F1 medio de 83,25 en dos conjuntos de test frente a 70,04 de FinBERT.

El modelo se distribuye en formato PyTorch (safetensors) y ONNX (fp32 e int8), lo que permite ejecución tanto en servidores con onnxruntime como en el navegador mediante Transformers.js. Existe una variante mayor, `tinylens/financial-sentiment-base` (33M), con mejor rendimiento pero mayor coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, MiniLM-L6) |
| Parametros totales | 22.714.371 (23M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entradas mas largas) |
| Tipos de cuantizacion | fp32 (ONNX), int8 dinamica (ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx 91 MB fp32, model_quantized.onnx 23 MB int8) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 6 capas y 384 dimensiones ocultas, derivado de MiniLM-L6-H384-uncased, con una cabeza de clasificación de tres clases sobre la representación del token `[CLS]`. El grafo ONNX acepta `input_ids` y `attention_mask` (sin `token_type_ids`) y devuelve logits de tres columnas en el orden positive, negative, neutral.

El fine-tuning se realizó sobre tres conjuntos de datos: `NOSIBLE/financial-sentiment` (noticias financieras), `zeroshot/twitter-financial-news-sentiment` (tuits financieros, con mapeo Bearish/Bullish/Neutral a negative/positive/neutral) y `eloukas/edgar-corpus`. El autor indica que la composición del dataset permite uso comercial. La partición de test de NOSIBLE se hizo por hash de la URL de origen, reservando un 10% para test y eliminando textos de test que compartieran secuencias de 8 palabras con los de entrenamiento. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un clasificador.

## Capacidades

- Clasificación de sentimiento financiero en tres clases: positivo, negativo y neutro.
- Procesamiento de titulares, noticias y publicaciones cortas de redes sociales en inglés.
- Ejecución en PyTorch (transformers pipeline), onnxruntime (fp32 e int8) y Transformers.js en el navegador.
- Salida de puntuaciones para las tres clases mediante `top_k=None`.
- Compatibilidad directa con código escrito para FinBERT (mismo orden de etiquetas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento de noticias financieras en tiempo real: el modelo clasifica titulares y snippets de agencias o agregadores con un coste de inferencia muy bajo (aproximadamente 10 ms por texto en CPU según la medición del autor de 1.004 ms para 100 textos), lo que permite procesar flujos de noticias continuos.
- Monitorización de redes sociales financieras: clasificación de tuits y publicaciones de foros para detectar cambios de sentimiento del mercado, aprovechando que fue entrenado también con el corpus de tuits financieros de zeroshot.
- Enriquecimiento de pipelines de datos de mercado: etiquetado automático de grandes volúmenes de documentos y noticias históricas para construir series temporales de sentimiento que alimenten modelos de predicción o dashboards.
- Filtrado y priorización de alertas: en un sistema de alertas para traders o analistas, el modelo puede descartar o priorizar noticias según su polaridad antes de que lleguen a revisión humana.
- Clasificación en el navegador o en el edge: gracias a los pesos ONNX int8 (23 MB) y a Transformers.js, puede ejecutarse íntegramente en el cliente sin enviar datos a un servidor, útil en aplicaciones web de análisis financiero con requisitos de privacidad.
- Análisis de sentimiento en informes y comunicados: clasificación de fragmentos de informes trimestrales o notas de prensa para resumir la tonalidad de la comunicación corporativa, aunque para documentos largos será necesario trocear en fragmentos de hasta 512 tokens.
- Preprocesamiento para modelos mayores: uso como primer filtro barato que etiqueta y ordena documentos antes de pasarlos a un LLM más costoso para análisis profundo.

## Benchmarks y rendimiento

Macro-F1 (escala 0-100) reportado por el autor, con el mismo código y longitud máxima 512. Los conjuntos de test son NOSIBLE (7.815 snippets de noticias) y TFNS (2.388 tuits de validación). La columna PhraseBank corresponde a las 2.264 frases con acuerdo unánime de anotadores; el autor advierte que varios modelos comparados fueron entrenados con PhraseBank, por lo que sus cifras ahí no son held-out.

| Modelo | Parametros | Licencia | NOSIBLE test | TFNS test | Media | PhraseBank | ms CPU / 100 textos |
|---|---:|---|---:|---:|---:|---:|---:|
| tinylens/financial-sentiment-small | 23M | Apache-2.0 | 83,59 | 82,91 | 83,25 | 95,08 | 1.004 |
| tinylens/financial-sentiment-base | 33M | Apache-2.0 | 85,85 | 85,72 | 85,78 | 96,02 | 1.968 |
| mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis | 82M | Apache-2.0 | 70,92 | 70,51 | 70,71 | 99,59 | 3.148 |
| ProsusAI/finbert | 109M | CC BY-NC-SA 4.0 | 73,25 | 66,82 | 70,04 | 96,25 | 6.036 |
| ahmedrachid/FinancialBERT-Sentiment-Analysis | 110M | no declarada | 65,14 | 65,43 | 65,28 | 98,62 | no disponible |
| yiyanghkust/finbert-tone | 110M | no declarada | 67,98 | 66,12 | 67,05 | 89,71 | no disponible |

El autor indica que la versión ONNX int8 queda a menos de 0,05 puntos de la media de PyTorch en el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32; aproximadamente 100-200 MB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencia de aproximadamente 10 ms por texto (medición con 8 hilos y batch 16 en Apple silicon). Cualquier GPU moderna (RTX 3060 o superior, T4, A10, A100, H100) acelera el throughput, pero no es necesaria.
- Cabe en cualquier GPU consumer, incluida la gama integrada y dispositivos móviles en formato int8.
- Opciones de despliegue: PyTorch con transformers pipeline, onnxruntime (fp32 o int8), Transformers.js en navegador, y text-embeddings-inference según los tags del repositorio. Compatible con endpoints de Hugging Face.
- Latencia y throughput: 1.004 ms para 100 textos en CPU (PyTorch, 8 hilos, batch 16). El autor afirma que es aproximadamente 6 veces más rápido que FinBERT en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media F1 (NOSIBLE+TFNS) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| tinylens/financial-sentiment-small | 23M | 512 | 83,25 | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| tinylens/financial-sentiment-base | 33M | 512 | 85,78 | Apache-2.0 | Hugging Face |
| ProsusAI/finbert | 109M | 512 | 70,04 | CC BY-NC-SA 4.0 (no comercial) | Hugging Face |
| mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis | 82M | 512 | 70,71 | Apache-2.0 | Hugging Face |

Frente a FinBERT, el modelo pequeño ofrece mayor F1 medio (83,25 frente a 70,04), un tamaño 4,8 veces menor y una licencia permisiva, a costa de un rendimiento inferior en PhraseBank (95,08 frente a 96,25, aunque con la advertencia de que FinBERT fue entrenado con ese corpus). Frente a la variante base de 33M, el pequeño pierde aproximadamente 2,5 puntos de F1 medio pero es casi el doble de rápido en CPU.

## Limitaciones y advertencias

- Solo soporta inglés; textos en otros idiomas no están cubiertos.
- Longitud máxima de 512 tokens; documentos más largos deben trocearse y agregarse, lo que puede perder contexto.
- Rendimiento inferior a FinBERT y otros modelos en PhraseBank (95,08 frente a 96,25-99,59), aunque el autor señala que esos modelos fueron entrenados con ese corpus y la comparación no es estrictamente held-out.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o con jerga financiera no representada en el entrenamiento.
- Sesgos potenciales derivados de los corpus de entrenamiento (noticias y tuits en inglés, principalmente de fuentes estadounidenses); no se documentan análisis de sesgo en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero el autor no detalla restricciones adicionales sobre los datos de entrenamiento más allá de afirmar que permiten uso comercial.
- Para producción, conviene validar el rendimiento en el dominio específico (por ejemplo, criptomonedas o mercados no estadounidenses), ya que los conjuntos de test son de noticias y tuits financieros generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/financial-sentiment-small
- Variante base: https://huggingface.co/tinylens/financial-sentiment-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/financial-sentiment
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Dataset NOSIBLE: https://huggingface.co/datasets/NOSIBLE/financial-sentiment
- Dataset zeroshot: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset edgar-corpus: https://huggingface.co/datasets/eloukas/edgar-corpus
- FinBERT (referencia): https://huggingface.co/ProsusAI/finbert
- DistilRoBERTa financiero (referencia): https://huggingface.co/mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis
- FinancialBERT (referencia): https://huggingface.co/ahmedrachid/FinancialBERT-Sentiment-Analysis
- finbert-tone (referencia): https://huggingface.co/yiyanghkust/finbert-tone
