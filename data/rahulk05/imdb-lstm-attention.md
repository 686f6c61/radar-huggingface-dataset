# rahulk05/imdb-lstm-attention

## Resumen

El modelo `rahulk05/imdb-lstm-attention` es un conjunto de tres clasificadores de sentimiento basados en redes recurrentes (LSTM, BiLSTM y BiLSTM con atención) entrenados sobre el corpus IMDB de 25.000 resenas de entrenamiento y evaluados sobre 25.000 resenas de test de otras películas (Maas et al., 2011). Lo desarrolla el usuario rahulk05 y se distribuye bajo licencia MIT en formato de pesos Keras 3 (`.weights.h5`), junto con vocabulario y artefactos auxiliares. No es un modelo generativo ni un LLM: es un clasificador binario de sentimiento con una salida auxiliar de predicción de la puntuación de 1 a 10 estrellas.

El interés del artefacto es comparativo y didáctico: el autor publica de forma conjunta las tres arquitecturas recurrentes junto con dos baselines (TF-IDF + regresión logística y una combinación de BiLSTM-Attention con TF-IDF), de modo que se puede reproducir la comparación de precisión en test con desviación estándar sobre semillas. La mejor variante, BiLSTM-Attention + TF-IDF, alcanza un 91,38 ± 0,18 % de precisión, frente al 90,18 ± 0,49 % del BiLSTM-Attention puro y el 88,17 ± 0,82 % del LSTM simple.

Se trata de un modelo de alcance muy limitado: solo inglés, solo resenas de cine, sin API de generación y con 52 descargas en el momento de la consulta. Es relevante como referencia de línea base reproducible para tareas de análisis de sentimiento, no como componente de un sistema de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes recurrentes: LSTM, BiLSTM y BiLSTM con atencion (tres variantes en el mismo repo) |
| Parametros totales | No disponible (depende de la variante; el repo ocupa 0,1 GB incluyendo pesos, vocabulario y artefactos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 400 tokens (truncado head_tail) |
| Tipos de cuantizacion | No disponible (pesos Keras en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Keras 3 (`.weights.h5`), `vocab.json`, `baseline_vocab.json`, `baseline_arrays.npz`, `config.json`, `examples.json` |

## Arquitectura y entrenamiento

Las tres variantes son redes recurrentes sobre secuencias de 400 tokens con truncado head_tail, es decir, conservando el principio y el final de la resena cuando excede la longitud. La capa de embeddings parte de vectores GloVe, seleccionados según precisión en validación. La variante con atención añade un mecanismo que pondera las representaciones ocultas antes de la capa de clasificación, lo que explica la mejora de precisión frente al LSTM y al BiLSTM simples (90,18 % frente a 88,17 % y 88,06 % respectivamente).

El entrenamiento usa el split oficial de 25.000 resenas de entrenamiento y se evalúa sobre 25.000 resenas de test de películas distintas, con etiquetas polares (puntuaciones 1-4 y 7-10). Cada modelo incorpora además una cabeza auxiliar que predice la puntuación de 1 a 10 estrellas. El autor documenta la media y la desviación estándar de la precisión sobre varias semillas, lo que permite valorar la estabilidad de cada arquitectura. No se documenta el número de épocas, el optimizador, la tasa de aprendizaje ni el tamaño de lote en la información disponible.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en resenas de cine en inglés.
- Predicción auxiliar de la puntuación de 1 a 10 estrellas de la resena.
- Tres variantes de arquitectura seleccionables según el equilibrio precisión/coste.
- Baseline TF-IDF + regresión logística incluido como referencia.
- Combinación BiLSTM-Attention + TF-IDF con la mejor precisión reportada.
- Conjunto `examples.json` con pares de robustez (resenas editadas para invertir el sentimiento).
- Sin soporte de tool calling, agentes, generación de texto, visión ni audio.
- Sin capacidades multilingües: únicamente inglés.

## Casos de uso

- Línea base reproducible en investigación: el paquete incluye pesos, vocabulario y resultados con desviación estándar sobre semillas, lo que permite comparar nuevas arquitecturas contra una referencia estable sin reentrenar desde cero.
- Moderación de opiniones en foros de cine: clasificación rápida de resenas como positivas o negativas para priorizar revisiones humanas, con la ventaja de que el modelo es pequeño y se ejecuta en CPU.
- Etiquetado automático de corpus: uso del clasificador para preetiquetar grandes volúmenes de resenas en inglés antes de una revisión manual, aprovechando la predicción auxiliar de estrellas para ordenar por intensidad.
- Docencia y demostración de mecanismos de atención: la comparación entre LSTM, BiLSTM y BiLSTM-Attention con métricas reportadas sirve para ilustrar el efecto de la atención en tareas de clasificación de secuencias.
- Evaluación de robustez: el archivo `examples.json` con pares de resenas editadas para invertir el sentimiento permite medir la caída de precisión ante cambios adversarios y estudiar la fragilidad de los modelos recurrentes.
- Prototipado de pipelines de análisis de opinión: al ser un modelo Keras 3 de 0,1 GB, se integra en un servicio ligero de inferencia por lotes sin necesidad de GPU.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test oficial de IMDB (25.000 resenas), precisión en porcentaje con media ± desviación estándar sobre semillas:

| Modelo | Precisión en test (%) |
|---|---|
| LSTM | 88,17 ± 0,82 |
| BiLSTM | 88,06 ± 0,84 |
| BiLSTM-Attention | 90,18 ± 0,49 |
| TF-IDF + regresión logística | 90,54 |
| BiLSTM-Attention + TF-IDF | 91,38 ± 0,18 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y la naturaleza de la arquitectura, la inferencia cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU con soporte CUDA o ROCm es suficiente. Para lotes grandes, una RTX 3060 o superior aporta margen de sobra.
- Cabe en GPU de consumo: sí, en cualquier modelo con al menos unos pocos GB de memoria; también en CPU.
- Opciones de despliegue: Keras 3 con TensorFlow, JAX o PyTorch como backend; exportación a TensorFlow SavedModel o TFLite para entornos ligeros. No se documenta soporte para vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Precisión en IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rahulk05/imdb-lstm-attention (BiLSTM-Attention + TF-IDF) | RNN + atención + TF-IDF | 400 tokens | 91,38 ± 0,18 % | MIT | Hugging Face, Keras 3 |
| rahulk05/imdb-lstm-attention (LSTM) | RNN | 400 tokens | 88,17 ± 0,82 % | MIT | Hugging Face, Keras 3 |
| TF-IDF + regresión logística (baseline del mismo repo) | Modelo lineal | No aplica | 90,54 % | MIT | Incluido en el repo |
| Transformers tipo BERT fine-tuneados en IMDB | Transformer encoder | 512 tokens típicamente | No disponible en esta información | Varía según modelo base | Hugging Face |

## Limitaciones y advertencias

- Solo admite inglés y solo resenas de cine; no generaliza a otros dominios ni idiomas sin reentrenamiento.
- Las etiquetas de entrenamiento son polares (1-4 y 7-10), por lo que las resenas mixtas no tienen ejemplos de entrenamiento y el modelo puede clasificarlas de forma arbitraria.
- La precisión cae de forma documentada en resenas editadas para invertir su sentimiento; el autor remite al informe del repositorio para los detalles.
- Ventana de contexto fija de 400 tokens con truncado head_tail: se descarta el contenido central de las resenas largas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de calibración deficiente en la salida de estrellas, que es una predicción auxiliar sin garantías de calibración.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales documentadas.
- No es un modelo de propósito general: no genera texto, no soporta tool calling ni agentes, y no debe presentarse como un LLM en documentación de producto.
- Con 52 descargas y 0 likes, no hay evidencia de validación por parte de la comunidad; conviene verificar los resultados de forma independiente antes de usarlo como referencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rahulk05/imdb-lstm-attention
- Repositorio de código: https://github.com/rahulrvu-24/imdb-lstm-attention
- Dataset IMDB en Hugging Face: https://huggingface.co/datasets/stanfordnlp/imdb
- Paper original del corpus IMDB (Maas et al., 2011): https://ai.stanford.edu/~amaas/data/sentiment/
