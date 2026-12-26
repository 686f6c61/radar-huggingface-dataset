# Nihalnm/gmail-spam-detector-distilbert

## Resumen

`Nihalnm/gmail-spam-detector-distilbert` es un clasificador binario de texto especializado en distinguir correos electronicos legitimos de correos de spam y phishing. Lo ha publicado el usuario Nihalnm en Hugging Face y esta construido como un ajuste fino (fine-tuning) de `distilbert-base-uncased`, el modelo destilado de BERT con 66,9 millones de parametros y encoder de 6 capas.

El modelo resuelve una tarea concreta de filtrado de correo: dada una cadena de texto que represente un mensaje, devuelve la etiqueta `LEGITIMATE` (0) o `SPAM/PHISHING` (1). El autor lo entreno sobre un conjunto equilibrado de 13.200 correos (6.600 legitimos y 6.600 de spam/phishing) con particion 80/10/10, y reporta metricas sobre 1.320 correos no vistos en entrenamiento.

Su relevancia practica radica en que ofrece un clasificador pequeno, con licencia Apache 2.0, exportado en safetensors y ONNX, compatible con `transformers` y con Text Embeddings Inference, y con resultados declarados de F1 de 96,70 % y ROC-AUC de 99,30 %. Al ser un modelo compacto basado en un encoder de 256 tokens de contexto, es adecuado para inferencia de baja latencia y bajo coste en pipelines de moderacion de correo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DistilBERT (destilado de BERT, 6 capas, cased: uncased) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens (por defecto de DistilBERT-base, no indicado explicitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors y ONNX; el repo ocupa 0,6 GB) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (tag `onnx`) |
| Pipeline declarado | text-classification |
| Libreria | transformers |
| Etiquetas | 0 = LEGITIMATE (HAM), 1 = SPAM/PHISHING (SPAM) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 12 cabezas de atencion (66,9 M de parametros) que destila el comportamiento de BERT-base conservando aproximadamente el 97 % de su rendimiento con un 40 % menos de parametros. La cabeza de clasificacion se ajusto para una tarea binaria de secuencia completa, devolviendo una distribucion sobre las dos etiquetas definidas por el autor.

El proceso de entrenamiento descrito en la model card es un fine-tuning supervisado sobre un dataset equilibrado de 13.200 correos (6.600 legitimos y 6.600 de spam/phishing) con particion 80/10/10: 10.560 ejemplos de entrenamiento, 1.320 de validacion y 1.320 de test. Se reportan cinco metricas sobre el conjunto de test (accuracy, precision, recall, F1, ROC-AUC y Average Precision), aunque la model card no detalla hiperparametros, numero de epocas, tasa de aprendizaje, funcion de perdida ni si se aplico tecnicas de regularizacion como weight decay o early stopping. Tampoco se especifica si se realizo algun tipo de aumentacion de datos o si se procesaron las cabeceras de los correos.

## Capacidades

- Clasificacion binaria de texto: distingue entre correo legitimo (`LEGITIMATE`) y correo no deseado o phishing (`SPAM/PHISHING`).
- Deteccion de phishing: la etiqueta `SPAM` agrupa tanto spam comercial como correos fraudulentos, segun indica el propio nombre del conjunto de etiquetas.
- Procesamiento en ingles: el modelo esta entrenado y evaluado sobre texto en ingles.
- Integracion con `pipeline` de `transformers`: una linea de codigo devuelve la etiqueta y la puntuacion de confianza.
- Compatibilidad con inferencia ONNX: el repo incluye exportacion a ONNX para despliegue fuera de PyTorch.
- Compatibilidad con Text Embeddings Inference (TEI): tag `text-embeddings-inference` y `endpoints_compatible`.
- No se documenta soporte de tool calling, agentes, multi-step reasoning, vision, audio, matematicas o codigo fuera del propio ambito de clasificacion de texto.

## Casos de uso

- Filtrado previo en servidores de correo: el modelo se situa como primera capa de clasificacion (antes de SpamAssassin o filtros heuridicos) y descarta mensajes con alta puntuacion de spam, reduciendo el coste computacional del resto del pipeline.
- Deteccion de phishing en pasarelas corporativas: los correos entrantes a un buzon corporativo se clasifican con el modelo y los marcados como `SPAM/PHISHING` con probabilidad alta se cuarentenan antes de llegar al usuario.
- Clasificacion de bandejas de entrada en productos SaaS: aplicaciones de gestion de correo o CRM pueden clasificar mensajes entrantes para dirigir automaticamente los legitimos a la bandeja principal y los sospechosos a una carpeta de revision.
- Moderacion de formularios de contacto: el modelo puede evaluar mensajes recibidos en formularios web y etiquetar como spam o phishing antes de que el equipo humano los revise.
- Dataset de entrenamiento para clasificadores mayores: al ser un modelo pequeno y con licencia Apache 2.0, sirve como profesor para etiquetar grandes volumenes de texto y preentrenar clasificadores mas grandes o modelos de dominio especifico.
- Despliegue edge/on-premise: con 66,9 M de parametros y exportacion ONNX, el modelo puede ejecutarse en CPU en entornos con recursos limitados (por ejemplo, servidores de correo autoalojados) sin GPU.
- Analisis de campanas de correo: procesar lotes de correos historicos para etiquetar y medir la proporcion de spam/phishing a lo largo del tiempo en un buzon o repositorio.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas sobre 1.320 correos de test no vistos durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Accuracy | 96,67 % |
| Precision | 95,70 % |
| Recall | 97,73 % |
| F1-score | 96,70 % |
| ROC-AUC | 99,30 % |
| Average Precision | 99,21 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos (como RoBERTa, DeBERTa o modelos de spam especificos) en el mismo conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP32: aproximadamente 270 MB para los pesos (66,9 M de parametros), mas overhead de activaciones y batch; en la practica cabe holgadamente en 1 GB de VRAM.
- VRAM estimada en FP16/BF16: en torno a 135 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) sirve; tambien funciona en CPU para lotes pequenos.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline), ONNX Runtime (repo con exportacion ONNX), Text Embeddings Inference (TEI), y potencialmente `llama.cpp` no aplica al no ser un modelo GGUF; vLLM puede servir el modelo pero no aprovecha las optimizaciones para LLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un DistilBERT de 256 tokens, se espera una latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Nihalnm/gmail-spam-detector-distilbert | 66,9 M | 256 tokens (DistilBERT-base) | Clasificacion spam/phishing (ingles) | Apache 2.0 | F1 96,70 %, ROC-AUC 99,30 % (test propio) |
| distilbert-base-uncased (base) | 66,9 M | 512 tokens (segun documentacion de DistilBERT; no verificado aqui) | Modelo base sin fine-tuning de spam | Apache 2.0 | No aplica (modelo base) |
| roberta-base (fine-tuned para spam, si existe) | 125 M | 512 tokens (RoBERTa-base) | Clasificacion de spam | MIT/Apache segun repo | No disponible |
| Modelos especificos de spam de terceros en Hugging Face | Variable | Variable | Clasificacion de spam | Variable | No disponible |

No se dispone de resultados comparativos directos entre este modelo y alternativas en el mismo conjunto de evaluacion, por lo que la comparativa se limita a caracteristicas y licencia. Cualquier comparacion de rendimiento requeriria evaluar las alternativas sobre el mismo dataset de 1.320 correos, que no se ha hecho publico.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; su uso sobre correos en castellano u otros idiomas no esta validado y probablemente degrade el rendimiento.
- La longitud de contexto de DistilBERT-base es de 256 tokens (el autor no indica si se amplio), por lo que correos largos o conversaciones multi-turno se truncan y pueden perder informacion relevante (cabeceras, enlaces, pie de firma).
- Las metricas reportadas se han calculado sobre un split interno del dataset del autor; no hay evaluacion sobre conjuntos publicos como SpamAssassin, Enron o CEAS, por lo que la generalizacion a dominios distintos no esta demostrada.
- La etiqueta `SPAM/PHISHING` agrupa dos fenomenos distintos (spam y phishing) en una sola clase, lo que impide distinguirlos y puede ocultar errores especificos sobre uno de los dos subtipos.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si existe riesgo de falsos positivos (correos legitimos marcados como spam) y falsos negativos (phishing no detectado), con un recall reportado del 97,73 % y una precision del 95,70 %.
- No se documenta el sesgo del dataset de entrenamiento; al estar equilibrado (6.600/6.600), el modelo puede sobrerrepresentar la prevalencia de spam en produccion, donde la proporcion real suele ser minoritaria, y requerir ajuste del umbral de decision.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y la atribucion.
- El modelo no se ha evaluado en produccion ni tiene descargas ni likes en el momento de la consulta (0 descargas, 0 likes), por lo que se recomienda validar su comportamiento antes de desplegarlo en un flujo real.
- No se especifica si el modelo procesa cabeceras SMTP (remitente, SPF/DKIM, dominios) o solo el cuerpo del correo, lo que es critico para la deteccion de phishing en entornos reales.
- No se han publicado hiperparametros de entrenamiento ni la semilla, por lo que la reproducibilidad exacta de las metricas no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Nihalnm/gmail-spam-detector-distilbert
- Modelo base (DistilBERT): https://huggingface.co/distilbert-base-uncased
- Documentacion de pipelines de `transformers`: https://huggingface.co/docs/transformers/main_classes/pipelines
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- ONNX Runtime: https://onnxruntime.ai/
