# Rishi12032006/Sentiment-Distillbert

## Resumen
Sentiment-Distillbert es un modelo de clasificación de sentimiento en tres clases (negativo, neutro, positivo) desarrollado por el usuario Rishi12032006. Se trata de un fine-tuning de `distilbert-base-uncased` entrenado sobre el dataset de Kaggle "Twitter Tweets Sentiment Dataset", con 27.481 tuits etiquetados, y orientado específicamente a texto de redes sociales en inglés. El problema que resuelve es el análisis de polaridad en mensajes cortos (longitud máxima de 64 tokens), donde modelos clásicos basados en TF-IDF obtienen resultados sensiblemente inferiores.

El modelo tiene 66,96 M de parámetros, una ventana de 64 tokens y se distribuye tanto en `safetensors` como en ONNX cuantizado en INT8, lo que permite inferencia íntegra en el navegador mediante Transformers.js. Su relevancia práctica radica en que ofrece un clasificador ligero y desplegable en cliente (web) con una precisión de 0,7948 y macro-F1 de 0,7979 sobre el conjunto de test, por encima de las líneas base de regresión logística, SVM lineal y Naive Bayes con TF-IDF.

Es un modelo de alcance acotado: un único entrenamiento, un dominio concreto (tuits en inglés) y sin evaluación de sesgos ni de otros idiomas. Resulta útil como componente de filtrado o monitorización en flujos de texto social, no como sistema de decisión de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilado de BERT, 6 capas) |
| Parametros totales | 66.955.779 (~66,96 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | ONNX INT8 dinámica (`onnx/model_quantized.onnx`, 67,4 MB); pesos PyTorch en `safetensors` (267,8 MB) |
| Idiomas soportados | inglés (`en`) únicamente, según la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX (cuantizado INT8) |

## Arquitectura y entrenamiento
DistilBERT es un transformer encoder de 6 capas, obtenido por destilación de conocimiento de BERT-base, con embedding de tokens de vocabulario `uncased` en inglés y clasificación mediante una cabeza de secuencia con salida softmax sobre tres etiquetas: `0 = negative`, `1 = neutral`, `2 = positive`. No emplea mecanismos de atención lineal ni decodificación especulativa.

El ajuste fino se realizó sobre 27.481 tuits del Twitter Tweets Sentiment Dataset con partición estratificada 80/10/10 (21.984 de entrenamiento, 2.748 de validación, 2.748 de test, semilla 42). Hiperparámetros declarados: tasa de aprendizaje 2e-5, tamaño de lote 32, 3 épocas, weight decay 0,01 y longitud máxima de secuencia 64. El checkpoint seleccionado fue el de mejor macro-F1 en validación. Antes del entrenamiento y de la inferencia se aplica una limpieza de texto consistente en eliminar URLs y menciones `@`, suprimir el símbolo `#`, retirar caracteres especiales y colapsar espacios en blanco. No se indica uso de RLHF, DPO ni destilación adicional tras el ajuste.

## Capacidades
- Clasificación de texto en tres clases de sentimiento: negativo, neutro y positivo.
- Especialización en texto de redes sociales en inglés y longitud corta (hasta 64 tokens).
- Distribución lista para inferencia en navegador con Transformers.js usando el ONNX cuantizado en INT8.
- Uso directo con la API `pipeline("text-classification")` de Hugging Face Transformers.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio), de generación de texto largo, código ni matemáticas.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso
- Monitorización de marca en redes sociales: clasificar en tiempo real un flujo de tuits filtrados por términos de marca y agregar porcentajes de negativo/neutro/positivo por ventana temporal. Adecuado porque el modelo se entrenó con el mismo registro (tuits en inglés) y clasifica en milisegundos.
- Análisis de opinión en评论区 de producto y reseñas cortas en inglés: aplicar la misma limpieza de URLs y menciones y clasificar cada frase. Su ventana de 64 tokens queda, sin embargo, por debajo de reseñas largas, que habrá que trocear.
- Widget de análisis de sentimiento en el navegador: gracias al ONNX INT8 de 67,4 MB y Transformers.js, se puede clasificar texto localmente en cliente sin enviar datos al servidor, lo que es útil para privacidad en formularios y chats web.
- Alerta temprana de crisis en redes: etiquetar lotes nocturnos de tuits y disparar avisos cuando la proporción de clase negativa supere un umbral. La inferencia en ONNX INT8 permite ejecutarlo en CPU sin GPU.
- Etiquetado asistido para curación de datos: preanotar grandes volúmenes de tuits con este clasificador y revisar solo las predicciones de baja confianza (la clase neutra es la más difícil, F1 0,76), reduciendo el coste de etiquetado manual.
- Filtrado previo en pipelines de análisis más amplios: descartar o enrutar mensajes claramente positivos/negativos antes de aplicar modelos más caros (LLM, embeddings o clasificadores específicos de tema), actuando como primera etapa de bajo coste.
- Investigación académica sobre sesgo y polaridad en redes: línea base reproducible (notebook en GitHub) frente a baselines de TF-IDF, con métricas por clase documentadas.

## Benchmarks y rendimiento

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| DistilBERT (este modelo) | 0,7948 | 0,7979 |
| Regresión logística (TF-IDF) | 0,6907 | 0,6915 |
| SVM lineal (TF-IDF) | 0,6783 | 0,6805 |
| Naive Bayes (TF-IDF) | 0,6434 | 0,6388 |

F1 por clase de este modelo: negativo 0,80; neutro 0,76; positivo 0,84. Resultados medidos sobre el conjunto de test retenido de 2.748 tuits. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la información disponible.

## Requisitos de hardware
- Inferencia en CPU: viable con el modelo ONNX INT8 de 67,4 MB y la API de Transformers.js o de `onnxruntime`; el modelo cabe en unos pocos cientos de megabytes de RAM.
- VRAM estimada para pesos completos en `safetensors` (267,8 MB): inferior a 1 GB en fp32; con cuantización INT8, en torno a 70 MB de pesos más activaciones.
- Cabe en cualquier GPU de consumo, incluida una RTX 3060 de 6 GB o incluso GPUs integradas, aunque no se necesita GPU: por tamaño (66,96 M de parámetros) y longitud de contexto (64 tokens), el cuello de botella es el preprocesado, no la memoria.
- GPUs de centro de datos (A100, H100) no están justificadas para este modelo; solo tendrían sentido para procesamiento por lotes masivos.
- Opciones de despliegue: Transformers.js (navegador, `dtype: "q8"`), ONNX Runtime, Hugging Face Transformers con `pipeline`, llama.cpp no es aplicable (no hay GGUF), vLLM y TGI son opciones sobredimensionadas para un encoder de 67 M.
- Latencia y throughput estimados: no disponibles de forma explícita; por tamaño del modelo y secuencia de 64 tokens, se espera inferencia del orden de milisegundos por muestra en CPU y aún menor en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentiment-Distillbert (este modelo) | 66,96 M | 64 tokens | Accuracy 0,7948, macro-F1 0,7979 en test de tuits | no disponible | Hugging Face, ONNX, Transformers.js |
| DistilBERT-base-uncased (modelo base) | 66,96 M | hasta 512 tokens en su configuración original | Sin fine-tuning para sentimiento de 3 clases | Apache 2.0 (modelo base) | Hugging Face |
| Regresión logística con TF-IDF | no disponible (modelo clásico) | no disponible | Accuracy 0,6907, macro-F1 0,6915 | no disponible | Notebook del autor |
| SVM lineal con TF-IDF | no disponible (modelo clásico) | no disponible | Accuracy 0,6783, macro-F1 0,6805 | no disponible | Notebook del autor |

## Limitaciones y advertencias
- Dominio restringido: entrenado solo con tuits en inglés; el rendimiento en reseñas, texto formal u otros idiomas no está evaluado.
- Longitud de contexto muy corta (64 tokens): textos más largos requieren troceado previo y agregación de predicciones, lo que introduce dependencia del criterio de agregación.
- La clase neutra es la más difícil (F1 0,76); se confunde con frecuencia con tuits levemente positivos o negativos.
- Resultados procedentes de una única ejecución de entrenamiento; se espera variabilidad entre ejecuciones.
- No se realizó evaluación de sesgos ni de equidad; el autor advierte explícitamente de no usarlo para decisiones que afecten a personas.
- Preprocesado obligatorio: si no se aplica la misma limpieza de texto (URLs, menciones, `#`, caracteres especiales, espacios) usada en entrenamiento, las predicciones pueden degradarse.
- Licencia no indicada en la información disponible: antes de cualquier uso comercial conviene confirmar los términos con el autor, ya que el modelo base es Apache 2.0 pero el fine-tuning no declara licencia.
- Riesgo de alucinación no aplica como tal (es un clasificador, no un generador), pero sí de etiquetado incorrecto en textos ambiguos o con sarcasmo, fenómeno abundante en tuits.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rishi12032006/Sentiment-Distillbert
- Demo en navegador: https://sentiment-analyser-peach.vercel.app
- Código y notebook de entrenamiento: https://github.com/Rajarshi2006/sentiment-analyser
- Dataset de Kaggle: https://www.kaggle.com/datasets/yasserh/twitter-tweets-sentiment-dataset
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
