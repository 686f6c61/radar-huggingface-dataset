# roshan050/yt-sentiment-roberta

## Resumen

yt-sentiment-roberta es un clasificador de sentimiento para comentarios de YouTube en ingles, desarrollado por el usuario roshan050. Se trata de un ajuste fino (fine-tuning) del modelo cardiffnlp/twitter-roberta-base-sentiment-latest, que a su vez es una version de RoBERTa-base preentrenada sobre corpus de Twitter. El modelo resuelve una tarea concreta de clasificacion de texto en tres clases: negativo, neutro y positivo, aplicada especificamente al dominio de los comentarios de YouTube.

La relevancia del modelo reside en su especializacion: parte de un checkpoint entrenado en redes sociales y se adapta a un dataset etiquetado de comentarios de YouTube, lo que mejora la precision respecto al modelo base sin ajustar. Con 124,6 millones de parametros, es un modelo ligero que puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace adecuado para integrarse en aplicaciones de analitica de canales o en pipelines de moderacion y monitorizacion de audiencia.

La longitud de contexto efectiva es de 96 tokens, fijada durante el entrenamiento, y el modelo solo soporta ingles. La licencia es CC BY-SA 4.0, heredada del dataset de entrenamiento, lo que impone obligaciones de atribucion y compartir igual para usos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) para clasificacion de secuencias |
| Parametros totales | 124.647.939 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser un modelo de 124M es viable en fp32 y fp16) |
| Idiomas soportados | ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un RoBERTa-base con cabeza de clasificacion de secuencias para tres clases. Se inicializa desde cardiffnlp/twitter-roberta-base-sentiment-latest y se ajusta sobre un subconjunto en ingles del dataset AmaanP314/youtube-comment-sentiment. El preprocesamiento reemplaza URLs por "http" y menciones de usuario por "@user", y trunca a 96 tokens. El entrenamiento duro 2 epocas con learning rate 2e-5, batch size 32, weight decay 0,01, 300 pasos de warmup, precision mixta fp16 y seleccion del mejor checkpoint por macro-F1 de validacion, con un total de 3.070 pasos.

El dataset se limpio eliminando filas sinteticas (IDs terminados en "_aug"), textos o etiquetas ausentes, duplicados y comentarios de un solo caracter; tambien se filtraron comentarios en escrituras no latinas y se retuvieron solo los ingleses mediante langdetect. La particion se hizo por videos: un 5% de videos se reservo para test, de modo que los comentarios de test provienen de videos nunca vistos en entrenamiento. Tras el filtro quedaron 49.114 comentarios de entrenamiento, 2.585 de validacion (split estratificado del 5%) y 5.186 de test. El entrenamiento completo tardo unos 8,5 minutos en una GPU de Google Colab. No se documenta el uso de RLHF ni DPO, al tratarse de un ajuste supervisado clasico.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) para comentarios de YouTube en ingles.
- Inferencia por lotes mediante el pipeline de text-classification de Transformers, con truncamiento y max_length configurable.
- Salida de probabilidades por clase con top_k=None, lo que permite umbrales personalizados.
- Compatible con text-embeddings-inference y endpoints de Hugging Face segun los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking ni de vision o audio.
- Capacidad multilingue limitada al ingles; el autor declara fuera de alcance el hindi, el hinglish y cualquier otro idioma.

## Casos de uso

- Analitica de sentimiento de audiencia en canales de YouTube: el modelo clasifica lotes de comentarios y permite agregar la distribucion de sentimiento por video, lo que sirve para medir la reaccion de la audiencia a contenidos concretos. Es el caso de uso original, ya que es el backend de la app Yt_Analyzer.
- Monitorizacion de reputacion de marca: se pueden procesar comentarios de videos donde se menciona una marca o producto y detectar picos de sentimiento negativo para activar alertas tempranas.
- Moderacion asistida: el modelo puede priorizar comentarios negativos para revision humana, reduciendo el volumen que los moderadores deben inspeccionar manualmente.
- Investigacion de opinion publica: analisis de grandes volumenes de comentarios para estudiar tendencias de opinion sobre temas concretos, con la ventaja de que el modelo es ligero y puede procesar miles de comentarios por minuto en CPU.
- Integracion en apps moviles o de escritorio: al tener 124,6 millones de parametros, puede desplegarse en entornos con recursos limitados o incluso en el cliente mediante conversion a ONNX, lo que facilita su uso en aplicaciones Flutter o similares.
- Clasificacion previa en pipelines de NLP: como primera etapa para filtrar comentarios positivos y negativos antes de un analisis mas profundo con modelos generativos, reduciendo coste computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 5.186 comentarios ingleses de videos no vistos (1.580 negativos, 1.503 neutros, 2.103 positivos). Los valores de verificacion estan marcados como no verificados en el model-index.

| Modelo | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---|---|---|---|
| VADER (baseline lexico) | 0,5605 | 0,5503 | 0,5346 | 0,5329 |
| cardiffnlp/twitter-roberta-base-sentiment-latest (sin ajuste) | 0,6996 | 0,6923 | 0,6939 | 0,6902 |
| yt-sentiment-roberta (este modelo) | 0,7601 | 0,7523 | 0,7531 | 0,7511 |

Rendimiento por clase del modelo:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| negative | 0,7122 | 0,8114 | 0,7586 | 1580 |
| neutral | 0,7018 | 0,6420 | 0,6706 | 1503 |
| positive | 0,8429 | 0,8060 | 0,8240 | 2103 |

Matriz de confusion (filas: etiqueta real; columnas: prediccion):

| Real \ Predicho | negative | neutral | positive |
|---|---|---|---|
| negative | 1282 | 209 | 89 |
| neutral | 311 | 965 | 227 |
| positive | 207 | 201 | 1695 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124,6M de parametros ocupan unos 500 MB) y aproximadamente 250 MB en fp16. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, T4 o A100 son mas que suficientes. Tambien es viable en CPU para lotes moderados.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en iGPU y en CPU.
- Opciones de despliegue: pipeline de Transformers, text-embeddings-inference (segun los tags del repo), exportacion a ONNX para inferencia optimizada, y servidores de inferencia compatibles con endpoints de Hugging Face. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial. El autor solo reporta 8,5 minutos de entrenamiento en una GPU de Colab; no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (dataset del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yt-sentiment-roberta | 124,6M | 96 tokens | 0,7511 | CC BY-SA 4.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6M | 512 tokens (RoBERTa-base) | 0,6902 | CC BY 4.0 | Hugging Face |
| VADER | no aplica (lexico) | no aplica | 0,5329 | MIT | Libreria Python |

La comparativa se limita a los modelos evaluados por el autor en el mismo conjunto de test. No se dispone de datos de otros clasificadores de sentimiento especificos de YouTube en la informacion proporcionada, por lo que no se incluyen alternativas adicionales.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento y test fueron generadas por un modelo de IA con validacion manual parcial, no por un proceso completamente humano; las metricas miden la concordancia con esas etiquetas, no con anotacion humana pura.
- La clase neutra es la mas dificil (F1 0,6706); el sarcasmo y el sentimiento mixto se clasifican erroneamente con frecuencia.
- El modelo solo esta evaluado en un unico dataset y no se ha analizado la equidad entre temas, grupos o periodos temporales; puede reflejar sesgos del dataset original y del modelo de etiquetado.
- Fuera de alcance: idiomas distintos del ingles (incluidos hindi y hinglish), otras plataformas y tipos de texto, y tareas de deteccion de toxicidad, odio o abuso, asi como decisiones sobre personas individuales.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual para obras derivadas; el modelo base es CC BY 4.0 y el dataset CC BY-SA 4.0, lo que condiciona el uso comercial de adaptaciones.
- La ventana de contexto efectiva es de solo 96 tokens, por lo que comentarios largos se truncan y pueden perder informacion relevante para la clasificacion.
- El modelo tiene un numero muy bajo de descargas (15) y cero likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roshan050/yt-sentiment-roberta
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Dataset de entrenamiento: https://huggingface.co/datasets/AmaanP314/youtube-comment-sentiment
- Demo en Gradio: https://huggingface.co/spaces/roshan050/sentiment-analysis-gradio
- Paper de referencia (arxiv:2202.03829): https://arxiv.org/abs/2202.03829
