# satriaasli/pragmalens-indobertweet

## Resumen

PragmaLens-IndoBERTweet es un clasificador de texto en indonesio especializado en detectar cortesía e descortesía en publicaciones de la red social X. Lo desarrolla el usuario satriaasli, vinculado a la Universidad de Telkom (Indonesia), y se obtiene mediante *fine-tuning* del modelo base `indolem/indobertweet-base-uncased`, un BERT adaptado al registro informal de Twitter en indonesio. El modelo resuelve una tarea de clasificación de 11 categorías basadas en una taxonomía de investigación en Ciencias de la Comunicación, agrupadas en dos grandes bloques: cortesía (positiva y negativa) y descortesía (sarcasmo, insulto, ironía, regaño, reprensión, crítica excesiva, provocación, queja emocional y lenguaje repetitivo).

Arquitectónicamente es un transformer encoder de tipo BERT con 110,5 millones de parámetros, publicado en formatos safetensors y ONNX, y con licencia MIT. Su relevancia radica en que aborda una tarea poco cubierta —el análisis pragmático de la cortesía en redes sociales en una lengua de recursos limitados como el indonesio— y lo hace con un modelo ligero que puede desplegarse en CPU o GPU de consumo.

El modelo está pensado para investigación y moderación de contenido, no como un sistema de moderación automática de alta precisión, dado que su rendimiento en la clasificación fina de 11 categorías es moderado (macro F1 del 37,90 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (IndoBERTweet base, uncased) |
| Parametros totales | 110.566.667 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT base); el ejemplo de la model card trunca a 160 tokens |
| Tipos de cuantizacion | no disponible (el repo incluye pesos ONNX, que pueden cuantizarse, pero no se documentan variantes) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un *fine-tuning* de `indolem/indobertweet-base-uncased`, un BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) preentrenado específicamente sobre corpus de Twitter en indonesio, lo que le da familiaridad con el registro informal, abreviaturas y jerga de redes sociales. Sobre esa base se añade una cabeza de clasificación de secuencia con 11 salidas, una por categoría de la taxonomía.

No se detallan en la información disponible el número de ejemplos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de reequilibrado, *data augmentation* o ajuste de hiperparámetros más allá del *fine-tuning* supervisado estándar. La evaluación se realizó sobre un conjunto de test de 4.835 textos únicos. No se menciona el uso de RLHF ni de DPO, algo esperable en un modelo encoder de clasificación.

## Capacidades

- Clasificación de texto multietiqueta en 11 categorías de cortesía y descortesía en indonesio.
- Clasificación binaria derivada (cortesía frente a descortesía), con mejor rendimiento que la clasificación fina.
- Detección de fenómenos pragmáticos concretos: sarcasmo, ironía, insulto, provocación, queja emocional, crítica excesiva, regaño y reprensión.
- Procesamiento de texto informal de redes sociales (X), incluyendo jerga y abreviaturas propias del indonesio coloquial.
- Salida de logits por categoría, lo que permite obtener probabilidades calibradas mediante softmax.
- No soporta *tool calling*, ni razonamiento multi-paso, ni generación de texto: es exclusivamente un clasificador.
- No tiene capacidades de visión ni de audio.
- No cubre otros idiomas distintos del indonesio.

## Casos de uso

- Moderación de comunidades en indonesio: el modelo puede puntuar publicaciones de foros o redes y marcar aquellas con alta probabilidad de insulto, provocación o sarcasmo para revisión humana, aprovechando su especialización en registro informal de X.
- Investigación en pragmática y ciencias de la comunicación: permite etiquetar corpus de tuits según la taxonomía de 11 categorías y analizar patrones de cortesía a escala, con la ventaja de que la taxonomía ya está validada en el contexto académico de origen.
- Análisis de sentimiento y toxicidad en atención al cliente: se puede usar para detectar quejas emocionales o críticas excesivas en menciones a marcas y priorizar respuestas del equipo de soporte.
- Monitorización de reputación de marca en redes sociales indonesias: clasificar menciones entrantes en categorías de descortesía permite generar alertas tempranas cuando aumenta el volumen de provocaciones o insultos.
- Filtrado previo en pipelines de anotación: como modelo ligero (110 M de parámetros), puede preetiquetar grandes volúmenes de texto y reducir el coste de anotación humana, que después corrige los casos dudosos.
- Detección de ironía y sarcasmo para sistemas de análisis de opinión: útil en estudios de percepción pública donde el sarcasmo invierte la polaridad aparente del mensaje.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de consumo, es viable en servicios edge o en infraestructura sin aceleradores dedicados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (n = 4.835 textos únicos):

| Metrica | Resultado |
|---|---|
| Accuracy 2 clases (cortesía frente a descortesía) | 84,72 % |
| F1 2 clases | 84,07 % |
| Accuracy 11 categorías | 67,86 % |
| Weighted F1 11 categorías | 67,87 % |
| Macro F1 11 categorías | 37,90 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB de pesos (110,5 M de parámetros × 4 bytes), más activaciones; en la práctica, menos de 1 GB.
- En fp16: aproximadamente 0,22 GB de pesos.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090) y también en CPU para lotes pequeños.
- Despliegue recomendado: `transformers` con PyTorch, o el runtime ONNX incluido en el repo para inferencia en CPU con `onnxruntime`.
- Servido en producción: se puede envolver con FastAPI o Triton; no requiere vLLM ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PragmaLens-IndoBERTweet | 110,5 M | 512 tokens | Clasificación de cortesía en indonesio (11 clases) | MIT | Hugging Face |
| indolem/indobertweet-base-uncased | ~110 M | 512 tokens | Modelo base de lenguaje indonesio (enmascarado) | no disponible en la información | Hugging Face |
| IndoBERT base (indobenchmark) | ~124 M | 512 tokens | Modelo base de lenguaje indonesio | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en esta tarea concreta, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El macro F1 de 37,90 % en las 11 categorías indica un rendimiento muy desigual entre clases; algunas categorías minoritarias probablemente se confunden entre sí. No es adecuado como único criterio para decisiones automatizadas de moderación.
- Riesgo de sesgo hacia las clases mayoritarias del conjunto de entrenamiento, que no se documenta en la model card.
- El modelo está entrenado únicamente en indonesio y en el registro de X; su comportamiento en otros dominios (prensa, literatura, habla formal) no está validado.
- La ventana de contexto es de 512 tokens, y el ejemplo de uso trunca a 160; textos más largos pierden información.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en sarcasmo e ironía, que son fenómenos dependientes del contexto y del conocimiento del mundo.
- La licencia MIT permite uso comercial, pero el modelo base `indolem/indobertweet-base-uncased` tiene su propia licencia que conviene verificar antes de un despliegue comercial.
- El modelo tiene 0 descargas y 0 *likes* en el momento de la consulta, y no se ha sometido a una validación externa por parte de la comunidad; trátese como un artefacto de investigación.
- No hay información sobre la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos demográficos o de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satriaasli/pragmalens-indobertweet
- Modelo base: https://huggingface.co/indolem/indobertweet-base-uncased
