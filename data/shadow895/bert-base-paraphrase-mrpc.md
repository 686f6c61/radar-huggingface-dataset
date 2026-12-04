# Shadow895/bert-base-paraphrase-mrpc

## Resumen

Shadow895/bert-base-paraphrase-mrpc es un ajuste fino (fine-tuning) de BERT-base sobre la tarea de identificacion de parafrasis del corpus MRPC (Microsoft Research Paraphrase Corpus). Lo desarrolla el usuario Shadow895 en el marco de un proyecto de curso (CS6120, NLP) de la Northeastern University, en el otono de 2026. El modelo resuelve un problema binario de clasificacion de pares de frases: determinar si dos oraciones son parafrasis (etiqueta 1) o no lo son (etiqueta 0).

Se trata de un modelo encoder-only de la familia BERT, con la arquitectura transformer encoder original de 12 capas y aproximadamente 110 millones de parametros, partiendo del checkpoint google-bert/bert-base-uncased. El repositorio incluye cinco ejecuciones de entrenamiento independientes (semillas 42 a 46), cada una en su propio subdirectorio, lo que permite evaluar la variabilidad del ajuste fino segun la inicializacion aleatoria.

Su relevancia es acotada: no es un modelo de proposito general ni un modelo conversacional, sino un clasificador especializado de pares de frases entrenado sobre un dataset pequeno (MRPC, unas 3.700 parejas de entrenamiento). Es util como referencia para estudiar reproducibilidad y estabilidad de fine-tuning, y como componente ligero en pipelines de deduplicacion o deteccion de similitud semantica, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) |
| Parametros totales | Aproximadamente 110 millones (BERT-base mas cabeza de clasificacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo posicional de BERT-base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | No disponible (el modelo base es uncased en ingles; la model card no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de pares de frases (paraphrase identification, binaria) |
| Etiquetas | 0 = no parafrasis, 1 = parafrasis |
| Variantes incluidas | 5 subcarpetas de semillas (seed42 a seed46) |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de BERT-base uncased: un transformer encoder bidireccional de 12 capas con atencion multi-cabeza completa, 768 dimensiones ocultas y embeddings de posicion aprendidos, con un maximo de 512 tokens. Sobre la salida del token especial [CLS] se anade una cabeza lineal de clasificacion de dos clases, tal como corresponde a AutoModelForSequenceClassification.

El entrenamiento consiste en un ajuste fino supervisado sobre el corpus MRPC, que contiene pares de oraciones en ingles etiquetados como parafrasis o no parafrasis. Se realizaron cinco ejecuciones independientes con semillas 42 a 46, cada una guardada en su subcarpeta correspondiente. La model card no especifica hiperparametros (tasa de aprendizaje, numero de epocas, tamano de batch), ni si se aplico alguna tecnica de regularizacion o seleccion de mejor checkpoint. Tampoco se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de MRPC. No consta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un encoder de clasificacion.

## Capacidades

- Clasificacion binaria de pares de frases: determina si dos oraciones son parafrasis o no.
- Deteccion de similitud semantica a nivel de oracion en ingles.
- Inferencia ligera: al ser un encoder de 110 millones de parametros, la latencia por par es muy baja en GPU y aceptable en CPU.
- Reproducibilidad experimental: las cinco semillas permiten estudiar la varianza del fine-tuning y hacer ensembles por votacion mayoritaria.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue no documentada; el modelo base es uncased en ingles, por lo que su uso en castellano no esta validado.

## Casos de uso

- Deduplicacion de preguntas en foros o bases de conocimiento: comparar pares de preguntas de usuario y marcar como duplicadas aquellas que el modelo clasifique como parafrasis, reduciendo el ruido antes de la busqueda semantica.
- Deteccion de contenido duplicado en ingesta de datos: en un pipeline de crawling, emparejar titulares o resumenes y filtrar variantes redundantes con un clasificador barato de 110 millones de parametros.
- Agrupacion de FAQs: identificar preguntas equivalentes formuladas de forma distinta para consolidar respuestas y evitar entradas repetidas en la base de conocimiento.
- Evaluacion de reformulaciones en sistemas de resumen o traduccion: comprobar si una reescritura generada preserva el significado de la oracion original comparando pares con el clasificador.
- Filtrado de pares de entrenamiento en tareas de similitud semantica: usar el modelo como pre-filtro para descartar pares claramente no relacionados antes de aplicar un modelo mas costoso.
- Investigacion sobre estabilidad de fine-tuning: emplear las cinco semillas para medir la varianza en las predicciones y construir un ensemble por mayoria que reduzca el ruido de una unica ejecucion.
- Moderacion de duplicados en soporte tecnico: detectar tickets repetidos comparando la descripcion del ticket nuevo con los existentes y enrutar solo los no duplicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de validacion ni de test (accuracy, F1) para ninguna de las cinco semillas, ni comparaciones con otros ajustes de BERT sobre MRPC.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para una sola semilla (110 millones de parametros), y alrededor de 0,25 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, que puede ejecutarse incluso en CPU con latencias de decenas de milisegundos por par.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3050 o integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript, o exportacion a GGUF para llama.cpp. No requiere vLLM ni TGI, pensados para modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shadow895/bert-base-paraphrase-mrpc | ~110 M | 512 tokens | Paraphrase identification (MRPC) | No disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | ~110 M | 512 tokens | Modelo base sin ajuste | Apache 2.0 | Hugging Face, ampliamente usado |
| RoBERTa-base ajustado en MRPC | ~125 M | 512 tokens | Paraphrase identification | MIT (segun checkpoint) | Multiples checkpoints en Hugging Face |
| Sentence-BERT (all-MiniLM-L6-v2) | ~22 M | 256 tokens | Similitud semantica via embeddings | Apache 2.0 | Hugging Face, muy usado |

La comparacion con RoBERTa-base y Sentence-BERT es orientativa: no se dispone de metricas de este checkpoint para confrontar rendimiento de forma directa. La ventaja principal de este modelo frente a alternativas genericas es la reproducibilidad de sus cinco semillas; su desventaja es la ausencia de licencia declarada y de resultados publicados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el modelo base BERT-base-uncased es Apache 2.0, pero el fine-tuning no declara terminos.
- Sin metricas publicadas: no hay evidencia de accuracy o F1 en validacion o test, por lo que su calidad real es desconocida.
- Dataset pequeno: MRPC contiene alrededor de 3.700 pares de entrenamiento, lo que limita la generalizacion y favorece el sobreajuste.
- Dominio restringido: entrenado exclusivamente para pares de oraciones en ingles; su comportamiento en castellano u otros idiomas no esta validado.
- Ventana de contexto de 512 tokens: los pares de frases mas largos se truncan, con perdida de informacion.
- Riesgo de sesgo: el corpus MRPC proviene de noticias en ingles, por lo que el modelo puede heredar sesgos de dominio y de estilo periodistico.
- No es un modelo generativo: no debe usarse para responder preguntas, resumir ni conversar; su salida es una probabilidad de parafrasis.
- Sin garantias de produccion: al ser un proyecto de curso con 0 descargas y 0 likes, no hay evidencia de uso en entornos reales ni mantenimiento posterior.
- Las cinco semillas pueden producir predicciones discrepantes; conviene usar ensemble o validar la semilla elegida antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shadow895/bert-base-paraphrase-mrpc
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Dataset MRPC (GLUE): https://huggingface.co/datasets/glue/viewer/mrpc
- Paper de GLUE: https://arxiv.org/abs/1804.07461
