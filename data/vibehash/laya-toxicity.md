# VibeHash/laya-toxicity

## Resumen

laya-toxicity es un modelo de clasificación de texto en inglés especializado en detección de toxicidad en comentarios, desarrollado por VibeHash como fine-tune del modelo base Laya de convaiinnovations. Resuelve el problema de moderación de contenido con un enfoque poco habitual: en lugar de devolver una etiqueta binaria para cada comentario, devuelve una probabilidad calibrada y permite abstenerse (selective prediction) cuando la confianza no supera un umbral, derivando esos casos a revisión humana.

El modelo tiene 421.293.830 parámetros y se distribuye en formato safetensors (también hay una variante GGUF en BF16 y Q8_0 para llama.cpp). Está entrenado sobre el dataset google/civil_comments y solo soporta inglés. Su relevancia radica en la combinación de calibración (ECE de 0,0213) y umbral operativo: con min_confidence=0,9729 decide de forma autónoma el 73,2 % de los comentarios del test con un 99,4 % de acierto, enviando el 26,8 % restante a una persona.

La licencia es Apache 2.0, lo que facilita su integración en productos comerciales de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de convaiinnovations/laya; librería laya) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (head_max_len de entrenamiento: 512) |
| Tipos de cuantizacion | BF16 y Q8_0 (en la variante GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (principal); GGUF (BF16 y Q8_0) |
| Pipeline | text-classification |
| Dataset de entrenamiento | google/civil_comments |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base convaiinnovations/laya realizado con la utilidad laya.train.finetune con los ajustes por defecto: 4 épocas, batch efectivo de 64, función de pérdida RLCD, head_max_len de 512 y target_error de 0,01. La arquitectura interna de Laya no se detalla en la información disponible.

El entrenamiento utilizó 40.029 comentarios extraídos de google/civil_comments (7,5 % tóxicos), seleccionados mediante un corte fijo sobre hashes de texto para que la muestra sea reproducible en cualquier máquina. De ellos, 3.000 se reservaron para ajustar el umbral de confianza (0,9729) y 400 para calibrar la temperatura. El entrenamiento completo tardó 54 minutos en una RTX 4070 SUPER. La innovación principal es la combinación de calibración de probabilidades (ECE de 0,0213) con un umbral de abstención que permite derivar a humanos solo los casos inciertos.

## Capacidades

- Clasificación binaria de toxicidad en comentarios (etiquetas fine / toxic) con probabilidad calibrada.
- Predicción selectiva: abstención automática cuando la confianza es inferior al umbral configurable (min_confidence=0,9729 por defecto).
- Inferencia por lotes con predict_batch(texts, questions, batch_size=32).
- Puntuación de confianza por respuesta (answer_confidence) y estado de abstención (abstained).
- Compatibilidad con llama.cpp mediante el endpoint /v1/systemone, con probabilidades devueltas al usuario.
- No dispone de tool calling, agentes, visión, audio ni generación de texto libre: es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios en plataformas de noticias: el modelo procesa comentarios en lotes de 32 a unos 6 ms por comentario y decide el 73,2 % de forma autónoma con un 99,4 % de acierto; el resto se envía a revisores humanos, reduciendo la carga manual sin sacrificar precisión.
- Filtrado previo en foros y comunidades: aplicar el umbral de 0,9729 permite pasar automáticamente el 78,4 % de comentarios no tóxicos sin revisión, manteniendo una tasa de captura del 95,1 % de los tóxicos.
- Sistemas de escalado de incidencias: integrar la salida en un flujo donde los comentarios con abstention="abstained" generan tickets para moderadores, priorizando los casos ambiguos.
- Pipelines de confianza en productos UGC: la calibración ECE de 0,0213 permite usar la probabilidad como señal cuantitativa en reglas de negocio (por ejemplo, umbrales más estrictos en secciones infantiles).
- Despliegue en infraestructura sin GPU: la variante GGUF Q8_0 en llama.cpp con 8 hilos de CPU procesa un comentario en unos 0,2 s, adecuada para moderación de baja concurrencia.
- Evaluación comparativa de moderadores: usar la misma muestra de Civil Comments y el mismo código para contrastar el rendimiento de otros modelos frente a unbiased-toxic-roberta.
- Auditoría de sesgos: el modelo expone su calibración y su tasa de abstención, lo que permite monitorizar la tasa de falsos positivos por subgrupo (aunque el autor advierte que no se han medido los bias AUC).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split test de Civil Comments (97.320 comentarios, 8,0 % tóxicos; tóxico si al menos la mitad de los anotadores lo marcaron como tal):

| Métrica | Untuned Laya | unbiased-toxic-roberta | laya-toxicity |
|---|---|---|---|
| Aciertos (de 97.320) | 80.201 (82,4 %) | 92.007 (94,5 %) | 92.396 (94,9 %) |
| Intervalo 95 % | 82,2–82,6 % | 94,4–94,7 % | 94,8–95,1 % |
| Tóxicos capturados (de 7.777) | 90,7 % | 76,8 % | 61,9 % |
| Comentarios benignos marcados (de 89.543) | 18,3 % | 3,9 % | 2,2 % |
| F1 (tóxico positivo) | 0,452 | 0,692 | 0,662 |
| ECE (15 bins, menor es mejor) | 0,086 | 0,010 | 0,021 |

Con el umbral 0,9729 aplicado al test: 71.238 comentarios (73,2 %) decididos de forma autónoma con un 99,4 % de acierto; 26.082 derivados a humanos. Contando como "pasado" solo cuando el modelo dice fine por encima del umbral: 95,1 % de tóxicos capturados (395 de 7.777 pasan) y 78,4 % de benignos pasan sin tocar.

Velocidad: un comentario en GPU, mediana 60 ms y percentil 95 de 78 ms; en lotes de 32, unos 6 ms por comentario. En llama.cpp con 8 hilos de CPU (BF16), unos 0,2 s por comentario. Las respuestas GGUF coincidieron con laya.load en 300 de 300 comentarios retenidos (BF16 y Q8_0), con diferencias de confianza de 0,0001 en la mediana.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 421 M de parámetros en BF16 el peso ronda los 0,85 GB, por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: RTX 4070 SUPER (utilizada por el autor para entrenar e inferir); cualquier GPU con al menos 2 GB de VRAM libre es suficiente para BF16.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y alta (RTX 3060, RTX 4070, RTX 4090, etc.).
- Opciones de despliegue: librería laya (pip install laya==0.4.31), llama.cpp con la variante GGUF (BF16 o Q8_0) mediante el endpoint /v1/systemone.
- Latencia y throughput: 60 ms mediana por comentario en GPU; 6 ms por comentario en lotes de 32; 0,2 s por comentario en CPU (8 hilos, BF16).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (Civil Comments) | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| laya-toxicity | 421 M | no disponible | 0,662 | 0,021 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| unbiased-toxic-roberta | no disponible | no disponible | 0,692 | 0,010 | no disponible | Hugging Face |
| Untuned Laya | no disponible | no disponible | 0,452 | 0,086 | no disponible | Hugging Face |

unbiased-toxic-roberta se entrenó con los datos completos del reto de Jigsaw (unas 45 veces más comentarios que laya-toxicity) y obtiene mejor F1 y mejor calibración, pero laya-toxicity reduce a la mitad los falsos positivos sobre comentarios benignos (2,2 % frente a 3,9 %) y ofrece predicción selectiva con umbral operativo.

## Limitaciones y advertencias

- Entrenado solo con comentarios en inglés de sitios de noticias anotados por anotadores entre 2015 y 2017; no se ha probado con otras plataformas, otros idiomas ni jerga más reciente.
- La toxicidad es un juicio subjetivo: los comentarios que la mitad de los anotadores marcan como tóxicos quedan en el límite por definición.
- Los modelos entrenados con Civil Comments tienden a marcar en exceso comentarios que mencionan grupos de identidad; el autor no ha medido los bias AUC por subgrupo, por lo que el sesgo frente a grupos protegidos no está cuantificado.
- El entrenamiento usó solo unos 40.000 de los 1,8 millones de comentarios disponibles; se realizó un único fine-tune (semilla 0) y no se ha medido una segunda semilla, por lo que la varianza entre ejecuciones no está caracterizada.
- El modelo es un clasificador binario: no genera texto, no soporta tool calling ni capacidades de agente.
- En llama.cpp las probabilidades se devuelven sin aplicar el umbral; el usuario debe aplicar min_confidence manualmente.
- La pregunta y las opciones de questions.json deben usarse exactamente como están escritas y en el mismo orden; alterarlas puede degradar el comportamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantías sobre el rendimiento en dominios distintos de Civil Comments.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VibeHash/laya-toxicity
- Variante GGUF: https://huggingface.co/VibeHash/laya-toxicity-GGUF
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Modelo comparativo unbiased-toxic-roberta: https://huggingface.co/unitary/unbiased-toxic-roberta
