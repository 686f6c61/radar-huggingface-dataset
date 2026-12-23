# SafaaYaseer/saf-arabic-nlp-project

## Resumen

`SafaaYaseer/saf-arabic-nlp-project` es un clasificador de sentimiento en arabe implementado como una red Transformer pequena y autocontenida en Keras/TensorFlow, entrenada desde cero sobre resenas de usuarios en arabe. El autor la presenta como "Arabic Sentiment Transformer" y la publica dentro de un proyecto de procesamiento de lenguaje natural arabe que incluye el codigo de limpieza de datos, el vocabulario y el cuaderno de entrenamiento.

El modelo resuelve una tarea concreta de clasificacion de texto en tres clases (negativo, mixto y positivo) sobre resenas arabes. Su relevancia es mas educativa y de referencia que de produccion: es un ejemplo reproducible de arquitectura con auto-atencion de cuatro cabezas, embeddings de 64 dimensiones y una ventana de solo 120 tokens, con todos los artefactos publicados para poder reentrenarlo.

El punto de interes tecnico es que el autor compara honestamente su Transformer con alternativas mas simples (BiLSTM y TF-IDF + LinearSVC) y muestra que el clasico TF-IDF + LinearSVC obtiene mejor exactitud (0,703 frente a 0,682), lo que convierte al repositorio en un caso de estudio util sobre cuando la complejidad arquitectonica no compensa con datos y vocabulario limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con auto-atencion (4 cabezas), embeddings de palabra y posicion, bloque feed-forward de dos capas (128 y 64) con conexiones residuales y normalizacion, pooling por media y salida softmax de 3 clases |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 120 tokens (el modelo lee solo las primeras 120 palabras o simbolos) |
| Tipos de cuantizacion | no disponible (formato nativo Keras; no se publican variantes cuantizadas) |
| Idiomas soportados | arabe (codigo `ar`) |
| Licencia | MIT |
| Formato de pesos | `model.keras` (Keras 3), acompanado de `token_layer.py` (capa personalizada) y `vocab.txt` |

## Arquitectura y entrenamiento

La red es un encoder Transformer de escala reducida construido con Keras. Cada palabra se proyecta a un vector de 64 dimensiones al que se suma un vector de posicion; a continuacion, una capa de auto-atencion con cuatro cabezas permite que cada token atienda al resto de la resena. El bloque feed-forward tiene dos capas densas de 128 y 64 unidades, con conexiones residuales y normalizacion tras cada subbloque. La representacion final se obtiene promediando los vectores de los tokens y se pasa por una capa softmax de tres clases (negativo, mixto, positivo).

El entrenamiento usa el optimizador Adam, perdida `sparse categorical cross-entropy` y parada temprana sobre la perdida de validacion. Los datos provienen del conjunto `akhooli/ar_reviews_100k_3` (99.999 resenas equilibradas), dividido en 70 % entrenamiento, 15 % validacion y 15 % test antes del preprocesamiento. El autor publica ademas el conjunto limpio `SafaaYaseer/arabic-reviews-clean` junto con el codigo de limpieza. No se documenta el numero de tokens de entrenamiento, el vocabulario efectivo ni si hubo ajuste fino con datos adicionales; el modelo se entrena desde cero, sin pesos preentrenados.

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: negativo, mixto y positivo.
- Procesamiento de resenas y opiniones de usuarios (dominio de reviews, segun los datasets de entrenamiento).
- Analisis de texto corto: ventana maxima de 120 tokens.
- Inferencia local en Python mediante Keras, sin dependencia de servicios externos.
- Reproducibilidad completa: se publican vocabulario, capa personalizada, cuaderno de entrenamiento y script `train.py`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.
- No es multilingue: solo arabe.

## Casos de uso

- Analisis de resenas de productos o servicios en arabe: el modelo clasifica opiniones en negativo, mixto y positivo, adecuado para resenas cortas (menos de 120 tokens) como las de comercio electronico o plataformas de reservas.
- Monitorizacion de reputacion en redes y foros arabes: permite agregar el sentimiento de menciones de marca por lotes, con la ventaja de que la inferencia es local y de bajo coste.
- Filtrado previo en pipelines de atencion al cliente: clasificar quejas y comentarios entrantes para enrutarlos a equipos humanos segun polaridad, usando la clase "mixto" como senal de revision manual.
- Base para experimentos academicos de PLN arabe: el repositorio incluye datos limpios, vocabulario y cuaderno, lo que facilita reproducir y comparar arquitecturas (Transformer frente a BiLSTM frente a TF-IDF + LinearSVC).
- Prototipado rapido en entornos sin GPU: al ser una red de 64 dimensiones y ventana de 120 tokens, se puede ejecutar en CPU para demos y pruebas de concepto.
- Analisis exploratorio de encuestas abiertas en arabe: clasificar respuestas de texto libre en estudios de satisfaccion, siempre que las respuestas sean breves.
- Docencia y formacion: ejemplo didactico completo de un Transformer con auto-atencion implementado en Keras, desde la tokenizacion hasta la evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de `SafaaYaseer/arabic-reviews-clean` (15.000 resenas). Los valores no estan verificados (`verified: false`).

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Transformer con auto-atencion (este modelo) | 0,682 | 0,682 |
| BiLSTM (modelo previo del autor) | 0,679 | 0,678 |
| TF-IDF + LinearSVC (primer modelo del autor) | 0,703 | 0,700 |

Desglose de F1 por clase para el Transformer:

| Clase | F1 |
|---|---|
| Negative | 0,726 |
| Mixed | 0,594 |
| Positive | 0,726 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura (embeddings de 64 dimensiones, ventana de 120 tokens), la huella de memoria es minima y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: carga nativa con Keras (`keras.models.load_model("model.keras")` importando antes `token_layer.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo ni publicarse en GGUF.
- Latencia y throughput: no disponible. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saf-arabic-nlp-project (Transformer Keras) | no disponible | 120 tokens | 0,682 | MIT | Hugging Face, pesos Keras |
| BiLSTM del mismo autor | no disponible | no disponible | 0,679 | no disponible | Referenciado en la model card, sin artefacto publicado |
| TF-IDF + LinearSVC del mismo autor | no disponible | no disponible | 0,703 | no disponible | Referenciado en la model card, sin artefacto publicado |

No se dispone de datos de benchmarks frente a modelos arabes de terceros (como modelos preentrenados tipo AraBERT o MARBERT) en la informacion proporcionada.

## Limitaciones y advertencias

- La clase "mixto" es claramente la mas debil (F1 de 0,594 frente a 0,726 en negativo y positivo), porque combina elogios y criticas en el mismo texto.
- Ventana de contexto muy corta: solo se leen las primeras 120 palabras o simbolos; las resenas largas se truncan y pierden informacion.
- Entrenado desde cero sobre un unico dominio (resenas), por lo que la generalizacion a otros generos textuales no esta garantizada.
- El modelo clasico TF-IDF + LinearSVC supera al Transformer en exactitud (0,703 frente a 0,682), de modo que la arquitectura no aporta ventaja medible en este conjunto.
- Los resultados de benchmarks estan declarados por el autor y no verificados.
- Requiere replicar exactamente las mismas etapas de preprocesamiento del cuaderno antes de predecir; no se documenta una funcion de inferencia empaquetada.
- Licencia MIT: permite uso comercial y modificacion, con la obligacion de conservar el aviso de copyright y la licencia.
- No es un modelo generativo: no sirve para chat, redaccion, codigo ni tareas de razonamiento.
- No hay informacion sobre sesgos, cobertura dialectal del arabe ni evaluacion fuera del dominio de resenas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SafaaYaseer/saf-arabic-nlp-project
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SafaaYaseer/Arabic-Sentiment-Analyzer
- Cuaderno de entrenamiento (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/SafaaYaseer/saf-arabic-nlp-project/blob/main/notebook.ipynb
- Dataset limpio: https://huggingface.co/datasets/SafaaYaseer/arabic-reviews-clean
- Dataset original: https://huggingface.co/datasets/akhooli/ar_reviews_100k_3
