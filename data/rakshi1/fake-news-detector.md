# Rakshi1/fake-news-detector

## Resumen

`Rakshi1/fake-news-detector` es un modelo de clasificación binaria de texto entrenado para distinguir noticias falsas de noticias reales. Lo desarrolla el usuario Rakshi1 y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje generativo: es un clasificador supervisado construido con Keras y TensorFlow, compuesto por una capa de embedding, una capa LSTM y una capa densa con activación sigmoide que devuelve una probabilidad de que el texto sea "Real News" (1) o "Fake News" (0).

El modelo se entrena sobre el dataset ISOT Fake and Real News, un corpus ampliamente utilizado en tareas de detección de desinformación. Su arquitectura es deliberadamente ligera: vocabulario de 20.000 tokens, secuencias de 300 tokens, embeddings de 128 dimensiones y 64 unidades LSTM. Esto lo hace apto para entornos con recursos limitados, aunque también limita su capacidad de generalización frente a dominios distintos del corpus de entrenamiento.

Es relevante como referencia práctica para quien necesite un clasificador de noticias falsas rápido de desplegar y con métricas declaradas razonables (F1 de 0,9162). No obstante, conviene tratarlo como un modelo de demostración y no como una herramienta de verificación periodística en producción sin una evaluación adicional sobre datos propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente: Embedding + LSTM + Dropout + Dense (sigmoide) |
| Parámetros totales | no disponible (no se declara el recuento; el tamaño del repo es de 0,0 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 300 tokens (longitud de secuencia fija) |
| Tipos de cuantización | no disponible (pesos Keras en coma flotante; no se publican variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.keras` (Keras v3) y tokenizador en `.pickle` |

## Arquitectura y entrenamiento

La red procesa la concatenación del titular y el cuerpo de la noticia. Primero aplica un preprocesado de texto (minúsculas, eliminación de símbolos y normalización de espacios), después tokeniza con un vocabulario de 20.000 palabras y trunca o rellena a 300 tokens. La secuencia pasa por una capa de embedding de 128 dimensiones con `mask_zero=True`, una LSTM de 64 unidades con `return_sequences=False`, un dropout del 30 % y una capa densa de una unidad con activación sigmoide. El umbral de decisión es 0,5.

El entrenamiento es supervisado sobre el dataset ISOT Fake and Real News, con una partición estratificada de test del 20 %. La model card no detalla el número de épocas, la función de pérdida, el optimizador ni si se aplicaron técnicas de regularización adicionales más allá del dropout. Tampoco se documenta ningún proceso de RLHF, DPO ni ajuste fino posterior; es un clasificador entrenado de forma directa sobre etiquetas binarias.

## Capacidades

- Clasificación binaria de texto: distingue entre noticia falsa (0) y noticia real (1) a partir de titular y cuerpo.
- Salida de probabilidad calibrada de forma implícita mediante sigmoide, con umbral configurable en 0,5.
- Procesamiento de textos en inglés de hasta 300 tokens; los textos más largos se truncan.
- Preprocesado integrado en el flujo de inferencia (minúsculas, eliminación de símbolos, normalización de espacios).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de visión, audio ni generación de texto.
- Multilingüismo limitado al inglés; no se declaran otros idiomas.

## Casos de uso

- Moderación de contenidos en foros y comunidades: el modelo puede puntuar titulares y cuerpos de artículos compartidos por usuarios y marcar automáticamente aquellos con alta probabilidad de ser falsos, usando el umbral de 0,5 o uno más conservador para reducir falsos positivos.
- Filtrado previo en agregadores de noticias: integrado como primer paso de un pipeline, descarta candidatos sospechosos antes de una revisión humana, aprovechando su bajo coste computacional y su latencia reducida.
- Herramienta educativa en cursos de NLP: sirve para ilustrar el flujo completo de un clasificador supervisado (tokenización, embeddings, LSTM, métricas de evaluación) con un ejemplo real y código de carga reproducible.
- Prototipado rápido de verificación de desinformación: permite validar una hipótesis de producto o una interfaz de usuario (por ejemplo, la app Streamlit incluida) antes de invertir en un modelo mayor o en un servicio de fact-checking.
- Enriquecimiento de datasets de investigación: puede etiquetar de forma automática grandes volúmenes de titulares en inglés para construir corpus preliminares, siempre con revisión posterior dado el recall de 0,8933.
- Detección de estilo sensacionalista: aunque el modelo se presenta como detector de noticias falsas, su señal aprendida captura patrones léxicos y de estilo; puede reutilizarse como heurística para marcar titulares con lenguaje alarmista o no verificado.
- Despliegue en entornos con recursos limitados: al ser una red pequeña en Keras, cabe en CPU y en instancias modestas, lo que facilita su uso en pruebas internas o en dispositivos sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre una partición de test estratificada del 20 % del dataset ISOT (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9183 |
| Precision | 0,9404 |
| Recall | 0,8933 |
| F1 Score | 0,9162 |

Matriz de confusión declarada en la model card:

| Clase | Aciertos |
|---|---|
| Fake detectadas correctamente | 283 / 300 (94,3 %) |
| Real detectadas correctamente | 268 / 300 (89,3 %) |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas sobre el propio corpus de evaluación. No hay comparación con MMLU, HumanEval, GSM8K ni otros benchmarks estándar, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repo (0,0 GB) y la arquitectura (embedding de 20.000 × 128 y LSTM de 64 unidades), el modelo es del orden de pocos megabytes y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: TensorFlow/Keras nativo, carga mediante `hf_hub_download` y `load_model`; la app de referencia usa Streamlit. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma oficial; por la arquitectura, la inferencia es de milisegundos por muestra en CPU y puede procesar lotes grandes en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Métricas declaradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rakshi1/fake-news-detector | LSTM + embedding (Keras) | 300 tokens | Accuracy 0,9183; F1 0,9162 | MIT | Hugging Face |
| Clasificadores basados en BERT (por ejemplo, `bert-base-uncased` ajustado) | Transformer encoder | 512 tokens | no disponible en esta ficha | Apache 2.0 (base) | Hugging Face |
| Modelos zero-shot de NLI (por ejemplo, `facebook/bart-large-mnli`) | Transformer encoder-decoder | 1024 tokens | no disponible en esta ficha | MIT | Hugging Face |

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación cualitativa se limita a tipo de arquitectura, longitud de contexto y licencia.

## Limitaciones y advertencias

- Sesgos de dominio: entrenado únicamente sobre el dataset ISOT, por lo que puede aprender sesgos específicos de ese corpus (estilo de agencia, formato de Reuters, etc.) y fallar en dominios distintos.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza; el modelo no explica sus decisiones.
- Limitación de idioma: solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- Limitación de longitud: los textos de más de 300 tokens se truncan, lo que puede eliminar información relevante en artículos largos.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`; proceden del autor y no de una evaluación independiente.
- Recall moderado: un 89,33 % implica que aproximadamente una de cada diez noticias reales se clasifica como falsa, lo que puede generar falsos positivos en producción.
- Licencia MIT: permite uso comercial, pero no exime de responsabilidad sobre las decisiones tomadas a partir de las predicciones.
- No apto como verificador de hechos autónomo: debe usarse como señal auxiliar dentro de un flujo con revisión humana.
- Fecha de creación futura en los metadatos (2026-09-23): conviene tratar las fechas con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rakshi1/fake-news-detector
- Aplicación demo (Space): https://huggingface.co/spaces/Rakshi1/fake-news-detector-app
- Repositorio de notebooks en GitHub (referenciado en el badge de Colab): https://github.com/Rakshi1
