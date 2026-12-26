# Noor-Khan/noor-sentiment-small-v1.0

## Resumen

Noor Sentiment Small v1.0 es un clasificador binario de sentimiento (negativo frente a positivo) publicado por el autor Noor-Khan (Noorullah Zamindar) en Hugging Face. Se trata de un transformer encoder entrenado desde cero —sin partir de ningún checkpoint preentrenado— sobre el conjunto de datos Amazon Polarity, con 37,4 millones de parámetros y un vocabulario a nivel de palabra de 36.000 tokens. El modelo resuelve una tarea acotada: asignar a una reseña en inglés la etiqueta `negative` o `positive`.

Su relevancia es más académica y didáctica que industrial: documenta de forma transparente el diseño completo (arquitectura, tokenizador, bucle de entrenamiento y evaluación) y publica métricas sobre 10.000 ejemplos reservados del conjunto de test (accuracy y macro-F1 de 0,9130). Al ser una arquitectura personalizada, no se carga con `AutoModel` ni con el `pipeline()` de Transformers; requiere reimplementar el encoder descrito en `config.json`.

El repositorio es muy ligero (0,1 GB), tiene licencia MIT y, en el momento de la consulta, registra cero descargas y cero likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (pre-norm) con pooling por media y cabeza lineal de clasificacion, entrenado desde cero |
| Parametros totales | 37.446.658 (unos 37,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (truncado) |
| Tipos de cuantizacion | no disponible; el repo solo publica pesos en safetensors sin variantes cuantizadas |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y `vocab.json` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 6 capas con dimension de modelo 512, 8 cabezas de atencion y dimension de feed-forward de 2.048. El vocabulario es a nivel de palabra (36.000 tokens, con tokens especiales `<pad>`, `<unk>`, `<bos>` y `<eos>`), tokenizando mediante una expresion regular que pasa a minusculas: `[a-z0-9]+(?:'[a-z]+)?`. Se aplica dropout de 0,15, pooling por media sobre los tokens no de relleno y una cabeza lineal final que produce las dos clases `negative` (0) y `positive` (1). Las capas son pre-norm y se anaden embeddings posicionales.

El entrenamiento se realizo sobre Amazon Polarity con 300.000 ejemplos de entrenamiento, 20.000 de validacion y 10.000 de test reservados. Se uso AdamW (learning rate 3e-4, weight decay 0,01), batch de 128, label smoothing de 0,05, un schedule de warmup seguido de coseno y precision mixta. Se ejecutaron 8 epocas y el mejor checkpoint se selecciono por macro-F1 de validacion, correspondiendo a la epoca 6. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles: salida de dos clases, `negative` y `positive`.
- Procesamiento de texto de resenas con entrada limitada a 192 tokens.
- Devuelve probabilidades por clase, aunque el autor advierte que no estan calibradas.
- No soporta tool calling, function calling ni agentes.
- No tiene modo de razonamiento extendido ni capacidades de vision, audio o multimodalidad.
- No ofrece clases intermedias (neutro) ni deteccion de emociones mas finas.

## Casos de uso

- Analisis de resenas de productos en comercio electronico: el modelo esta entrenado exactamente en ese dominio y separa resenas positivas y negativas con un F1 de 0,9130, por lo que puede usarse para agregar la polaridad de resenas en un catalogo de productos en ingles.
- Monitorizacion de opiniones en fichas de producto: procesando lotes de resenas con truncado a 192 tokens, permite calcular la proporcion de polaridad por articulo y detectar caidas de satisfaccion.
- Filtrado previo en pipelines de mineria de datos de resenas: puede servir como clasificador rapido (37 M de parametros) para etiquetar grandes volumenes de texto antes de pasar a un modelo mayor.
- Experimentacion docente e investigacion sobre transformers desde cero: al publicar `config.json`, `vocab.json`, curvas de entrenamiento y matriz de confusion, es un caso de estudio reproducible para aprender a implementar un encoder completo.
- Linea base (baseline) en estudios de analisis de sentimiento: dado su tamano reducido y su licencia MIT, resulta util como referencia de comparacion frente a modelos preentrenados afinados.
- Deteccion rapida de quejas en resenas cortas de productos: recombinado con una etapa de filtrado por longitud, puede marcar resenas negativas para su revision manual.

## Benchmarks y rendimiento

El autor publica resultados sobre 10.000 ejemplos de test reservados de Amazon Polarity, no sobre el conjunto de test completo.

| Split | Ejemplos | Accuracy | Macro-F1 |
|---|---:|---:|---:|
| Validacion | 20.000 | 0,9126 | 0,9126 |
| Test | 10.000 | 0,9130 | 0,9130 |

Resultados por clase en test:

| Clase | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| Negative | 0,9134 | 0,9124 | 0,9129 | 5.000 |
| Positive | 0,9126 | 0,9136 | 0,9131 | 5.000 |

Matriz de confusion en test (filas = etiqueta real, columnas = predicha, orden negativo, positivo): `[[4562, 438], [432, 4568]]`.

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 37,4 M de parametros en float32, los pesos ocupan del orden de 150 MB; la memoria de activaciones es reducida con secuencias de hasta 192 tokens, por lo que cabe con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090) es suficiente; en CPU tambien es viable para lotes pequenos.
- Cabe en GPU consumer: si, ampliamente, cualquier GPU consumer reciente.
- Opciones de despliegue: al ser una arquitectura personalizada, no es compatible con vLLM, TGI, Ollama o llama.cpp sin reimplementar el modelo; la carga se hace con la libreria `safetensors` y el codigo del encoder descrito en `config.json`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Como referencia cualitativa, este modelo es un encoder propio de 37 M de parametros frente a alternativas preentrenadas y afinadas para clasificacion de texto, pero no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Modelo binario y especifico de dominio: solo distingue negativo frente a positivo y esta entrenado con resenas de Amazon; puede no transferir bien a redes sociales, noticias, tickets de soporte o texto formal.
- Solo ingles y vocabulario a nivel de palabra: las palabras fuera de vocabulario, errores ortograficos, jerga y texto no ingles se mapean a `<unk>` y degradan las predicciones; no hay respaldo por subpalabras.
- Truncado a 192 tokens: el sentimiento expresado al final de resenas largas puede perderse.
- Sarcasmo, negacion y resenas mixtas siguen siendo casos dificiles; las probabilidades no estan calibradas y no deben interpretarse como confianza fiable.
- Sesgo de dataset: Amazon Polarity refleja a los revisores, productos y periodo temporal recogidos; no se evaluo el comportamiento sesgado sobre otras poblaciones.
- No apto para decisiones de alto impacto: no debe usarse como unica base en moderacion, contratacion, credito, medicina, derecho u otras decisiones consecuentes.
- Las metricas publicadas corresponden a un subconjunto de 10.000 ejemplos del test de Amazon Polarity, no al test completo.
- Restricciones de licencia: MIT permite uso comercial sin restricciones destacadas, siempre que se mantenga el aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noor-Khan/noor-sentiment-small-v1.0
- Dataset Amazon Polarity: https://huggingface.co/datasets/fancyzhx/amazon_polarity
- No se han encontrado otros enlaces relevantes en la busqueda web; los resultados devueltos corresponden a entidades homonimas sin relacion con el modelo.
