# Sarath0x8f/vakta-sentiment-indicbert-v2

## Resumen

Vakta sentiment IndicBERT v2 es un clasificador de sentimiento de tres clases (negativo, neutro, positivo) orientado a mensajes cortos en ingles, hinglish y trece lenguas indias. Lo desarrolla el usuario Sarath0x8f partiendo del modelo base ai4bharat/IndicBERTv2-MLM-only, un transformer tipo BERT de 278 millones de parametros entrenado por AI4Bharat. El modelo resuelve la necesidad de puntuar turnos individuales de conversacion en entornos con CPU, por lo que se distribuye en formato ONNX en dos variantes: fp32 (1,1 GB) e int8 con cuantizacion dinamica (279 MB).

La relevancia practica del modelo esta en su huella reducida y su latencia: con cuantizacion int8 procesa un mensaje en 83 ms con un solo hilo de CPU con AVX2, lo que lo hace apto para despliegues de bajo coste sin GPU. Cubre trece lenguas indias (asames, bengali, bodo, gujarati, kannada, malayalam, marathi, oriya, punyabi, tamil, telugu, urdu e hindi) ademas de ingles y hinglish, con una precision media del 93,0 % en int8 y del 94,1 % en fp32 sobre el split de test de IndicSentiment.

El modelo se publico en diciembre de 2026 y no registra descargas en el momento de redactar esta ficha. Su licencia es MIT, igual que la del modelo base, aunque el uso comercial debe revisarse por la procedencia de los datos de entrenamiento (tweets de SemEval-2020 Task 9).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (IndicBERTv2-MLM-only) |
| Parametros totales | 278 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento e inferencia) |
| Tipos de cuantizacion | fp32 (model.onnx, 1,1 GB) e int8 dinamica por canal con rango reducido (model_int8.onnx, 279 MB) |
| Idiomas soportados | en, hi, as, bn, brx, gu, kn, ml, mr, or, pa, ta, te, ur (mas hinglish) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx, model_int8.onnx) + tokenizer.json y config.json |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT derivado de IndicBERTv2-MLM-only, con 278 millones de parametros y una cabeza de clasificacion de tres clases sobre la representacion del token de clasificacion. Se entreno durante dos epocas sobre 5.184 ejemplos con embeddings de palabras congelados, actualizando solo el encoder y la cabeza de clasificacion. La configuracion de entrenamiento fue: tasa de aprendizaje 3e-5, tamano de lote 16 y longitud maxima de 128 tokens, con un coste total de unos 59 minutos en CPU.

Los datos provienen de dos fuentes: el split de validacion de IndicSentiment (trece lenguas indias mas ingles), separado del split de test usado para evaluar, y 3.000 tweets muestreados aleatoriamente del split de entrenamiento de SentiMix (SemEval-2020 Task 9) para hinglish. La cuantizacion int8 se aplico con la herramienta de cuantizacion dinamica de ONNX Runtime, por canal y con rango reducido; el autor advierte que los ajustes por defecto pierden mucha mas precision, por lo que recomienda usar el fichero publicado en lugar de recuantizar.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre mensajes cortos.
- Cobertura multilingue de trece lenguas indias, ingles y hinglish (hindi romanizado con mezcla de ingles).
- Procesamiento de texto code-mixed, es decir, mensajes que alternan idiomas dentro de la misma frase.
- Inferencia en CPU con latencia baja gracias a los artefactos ONNX (83 ms en int8, 112 ms en fp32 con un hilo y AVX2).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta tool calling, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador de texto puro.

## Casos de uso

- Moderacion de comunidades multilingues: puntuar cada mensaje de un foro o chat en lenguas indias para detectar tono negativo y priorizar revision humana, aprovechando la latencia de 83 ms por mensaje en una sola CPU.
- Analisis de resenas de producto en comercio electronico: el modelo se entreno sobre resenas de IndicSentiment, por lo que es directamente aplicable a clasificar opiniones de clientes en trece lenguas indias sin GPU.
- Monitorizacion de redes sociales en hinglish: clasificar tweets y comentarios code-mixed para agregar sentimiento de marca, con la advertencia de que la precision en tres clases baja al 61,8 % en int8.
- Enrutamiento de tickets de soporte: etiquetar automaticamente la carga emocional de cada ticket entrante para dirigirlo a colas prioritarias o a agentes especializados.
- Encuestas de satisfaccion (NPS, CSAT): procesar respuestas abiertas cortas en varios idiomas indios en un pipeline batch sin infraestructura GPU.
- Filtrado previo en pipelines de LLM: usar el clasificador como etapa barata que descarte o marque mensajes negativos antes de invocar un modelo generativo mas costoso.
- Analitica de conversaciones de atencion al cliente: agregar el sentimiento por turno para construir dashboards de evolucion emocional, siempre que se validen antes las predicciones de la clase neutra.

## Benchmarks y rendimiento

Datos publicados por el autor. Precision medida en diciembre de 2026 sobre 300 resenas aleatorias por lengua del split de test de IndicSentiment (positivo contra negativo) y sobre el conjunto de test de 3.000 tweets de SemEval-2020 Task 9 (tres clases).

| Lengua | Precision int8 % | Precision fp32 % |
|---|---|---|
| as | 92,0 | 94,0 |
| bd | 85,7 | 86,7 |
| bn | 94,3 | 94,0 |
| gu | 93,3 | 95,0 |
| hi | 95,7 | 95,3 |
| kn | 94,0 | 93,7 |
| ml | 94,7 | 96,3 |
| mr | 93,3 | 94,7 |
| or | 93,3 | 94,7 |
| pa | 93,0 | 94,0 |
| ta | 92,3 | 93,7 |
| te | 95,0 | 97,0 |
| ur | 92,0 | 94,3 |
| en | 94,0 | 95,0 |

| Fichero | Media indic | Ingles | Hinglish (precision / macro-F1) | Latencia por mensaje (1 hilo CPU, AVX2) |
|---|---|---|---|---|
| model_int8.onnx | 93,0 % | 94,0 % | 61,8 % / 62,0 | 83 ms |
| model.onnx | 94,1 % | 95,0 % | 65,2 % / 65,6 | 112 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU.
- Memoria RAM: aproximadamente 1,1 GB para el fichero fp32 y 279 MB para el int8, mas el overhead de ONNX Runtime.
- GPU: no es necesaria; si se usa, cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo, pero el diseno prioriza CPU.
- CPU: se recomienda un procesador con AVX2 para alcanzar las latencias publicadas (83 ms en int8 con un hilo).
- Despliegue: ONNX Runtime (recomendado por el autor), text-embeddings-inference y endpoints compatibles.
- Throughput: no publicado de forma agregada; con 83 ms por mensaje en un hilo, en un servidor de varios nucleos se pueden procesar decenas de mensajes por segundo por nucleo, aunque el autor no lo especifica.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Cualitativamente, el modelo se posiciona frente a clasificadores de sentimiento multilingues genericos por su cobertura especifica de lenguas indias y hinglish y por su formato ONNX optimizado para CPU.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| vakta-sentiment-indicbert-v2 | 278 M | 128 tokens | 13 indic + en + hinglish | MIT | ONNX |
| Alternativas genericas multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio: los datos indic son resenas de producto y los de hinglish son tweets; la precision sobre mensajes de chat no se ha medido.
- Clase neutra: los datos indic no contienen ejemplos neutros, por lo que esta clase solo se aprendio de tweets en hinglish; las predicciones neutras en otras lenguas son menos fiables.
- Hinglish: la precision en tres clases cae al 61,8 % (int8) y al 65,2 % (fp32) debido a la variabilidad ortografica del hindi romanizado.
- Bodo (bd): es la lengua mas debil, con aproximadamente un 86 % de precision.
- Longitud: el contexto esta limitado a 128 tokens, insuficiente para documentos largos o conversaciones completas.
- Licencias de datos: IndicSentiment es CC0, pero SentiMix procede de SemEval-2020 Task 9 y esta compuesto por tweets publicos; conviene revisar sus terminos antes de un uso comercial.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos fuera de dominio o con sarcasmo.
- Sesgos: no se documentan evaluaciones de sesgo por lengua, genero o region; el desequilibrio de datos entre lenguas puede introducir diferencias de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sarath0x8f/vakta-sentiment-indicbert-v2
- Modelo base: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Dataset IndicSentiment: https://huggingface.co/datasets/ai4bharat/IndicSentiment
- Paper IndicBERT v2 e IndicSentiment (Doddapaneni et al., ACL 2023): no disponible enlace directo en la informacion proporcionada
- Paper SentiMix (Patwa et al., SemEval-2020 Task 9): no disponible enlace directo en la informacion proporcionada
