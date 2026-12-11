# willt-dc/VvG-1

## Resumen

VvG-1 es un clasificador de emociones multietiqueta para texto en ingles, desarrollado por Willinton Triana Cardona y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre el encoder `microsoft/deberta-v3-large` (435 millones de parametros) y anade un pooler de contexto y una cabeza lineal con 28 sigmoides independientes, una por cada emocion del corpus GoEmotions (27 emociones mas la clase `neutral`). Su rasgo diferencial es que no se entrena contra etiquetas de voto mayoritario, sino contra las fracciones de acuerdo entre anotadores, de modo que cada salida es una probabilidad calibrada interpretable como la fraccion de lectores que percibirian esa emocion en el texto.

El modelo resuelve un problema practico habitual en analisis de emociones: los clasificadores convencionales devuelven etiquetas discretas y sobreconfiadas que no reflejan la ambiguedad real del lenguaje afectivo. VvG-1 separa explicitamente la estimacion de probabilidad (calibrada mediante temperature scaling con T = 1.0191) de la decision de presencia (mediante umbrales por etiqueta almacenados en `config.json`). Esa separacion permite usar las probabilidades como senal de riesgo o ranking en sistemas downstream, y reservar los umbrales solo cuando se necesita un conjunto de etiquetas.

Con 435 millones de parametros, una ventana de entrada de 128 tokens y un repositorio de 1,7 GB, el modelo esta pensado para inferencia ligera en produccion: cabe en GPU de consumo, admite cuantizacion int8 para CPU y se integra con la libreria `transformers` y con Text Embeddings Inference. Su relevancia actual reside en la combinacion de calibracion casi perfecta (ECE agrupado de 0.0024) con un rendimiento competitivo en F1 sobre GoEmotions, algo poco frecuente en clasificadores de emociones de tamano medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`microsoft/deberta-v3-large`) + context pooler + cabeza lineal con 28 sigmoides |
| Parametros totales | 435.090.460 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (entrada superior truncada) |
| Tipos de cuantizacion | fp32, bf16, int8 dinamica (capas lineales, para CPU); fp16 desaconsejado por overflow |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura parte del encoder DeBERTa-v3-large, un transformer con atencion desacoplada y embeddings de posicion relativos, al que se anade un pooler de contexto y una cabeza de clasificacion lineal que proyecta a 28 logits independientes. La funcion de activacion final es sigmoide por etiqueta, no softmax, lo que permite que varias emociones coexistan en la misma prediccion. El objetivo de entrenamiento es una entropia cruzada binaria (BCE) contra objetivos suaves: para cada ejemplo y etiqueta, el target es la fraccion de anotadores de GoEmotions que seleccionaron esa emocion, en lugar del voto mayoritario.

La calibracion se realiza mediante temperature scaling con T = 1.0191, ajustado sobre el split de validacion de GoEmotions y plegado directamente en la cabeza, de modo que los logits ya salen escalados en inferencia. La decision de presencia se delega a umbrales por etiqueta (`decision_thresholds` en `config.json`), optimizados para F1 con regularizacion por shrinkage y con la tasa de `neutral` igualada. El modelo se entreno sobre el corpus GoEmotions (dataset `google-research-datasets/go_emotions`, configuracion `simplified`), que contiene comentarios de Reddit anotados por multiples evaluadores. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO, algo esperable en un clasificador supervisado de este tipo.

## Capacidades

- Clasificacion multietiqueta de emociones en texto ingles con 28 categorias (27 emociones de GoEmotions mas `neutral`).
- Salidas probabilisticas calibradas interpretables como fraccion de lectores que percibirian cada emocion.
- Umbrales de decision por etiqueta incluidos en la configuracion del modelo, ajustados para F1.
- Inferencia por lotes mediante `AutoModelForSequenceClassification` y tokenizador estandar de `transformers`.
- Integracion con el pipeline `text-classification` con `function_to_apply="sigmoid"` y `top_k=None`.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- Capacidad de servir en CPU con cuantizacion int8 dinamica de las capas lineales.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un clasificador discriminativo.

## Casos de uso

- Moderacion de comunidades online: el modelo permite detectar toxicidad emocional o emociones negativas (ira, disgusto) en comentarios de foros y redes, usando las probabilidades calibradas como senal de riesgo y los umbrales para disparar revision humana.
- Analisis de sentimiento a nivel de emocion en resenas de producto: en lugar de un unico positivo/negativo, se obtienen intensidades de alegria, decepcion, sorpresa o gratitud, lo que permite segmentar feedback por matiz afectivo.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de un mensaje entrante (frustracion, confusion, gratitud) para priorizar casos con alta carga emocional negativa y asignarlos a agentes especializados.
- Monitorizacion de salud mental en foros de apoyo: detectar senales de tristeza, miedo o culpa en textos de usuarios, con la ventaja de que las probabilidades calibradas permiten fijar umbrales de alerta con significado estadistico claro.
- Investigacion en ciencias sociales y linguistica computacional: analisis a gran escala de corpus de texto para estudiar la distribucion de emociones por tema, epoca o demografia, aprovechando que las salidas son fracciones de acuerdo entre anotadores y no etiquetas ruidosas.
- Sistemas de recomendacion sensibles al tono: ajustar la respuesta o el contenido sugerido segun el perfil emocional del texto que escribe el usuario, por ejemplo suavizando recomendaciones cuando predominan emociones negativas.
- Evaluacion de calidad de contenido generado: medir la carga emocional de respuestas de chatbots o textos sinteticos para auditar sesgos afectivos o verificar que el tono es el adecuado antes de publicar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor | IC 95% |
|---|---|---|---|
| GoEmotions test (28 etiquetas) | Macro F1 | 0.5219 | [0.500, 0.539] |
| GoEmotions test (28 etiquetas) | Micro F1 | 0.6116 | [0.601, 0.622] |
| GoEmotions test (28 etiquetas) | ECE agrupado | 0.0024 | no disponible |
| GoEmotions test (28 etiquetas) | ECE por clase | 0.0062 | no disponible |
| GoEmotions test (28 etiquetas) | Soft BCE / Brier | 0.1041 / 0.0103 | no disponible |
| dair-ai/emotion test (6 clases mapeadas) | Accuracy | 0.5600 | no disponible |

Los intervalos de confianza se calculan con bootstrap percentil de 1.000 remuestreos sobre el conjunto de test. El autor reporta una comparacion con `rosa-v1-cal` (BERT-base afinado en GoEmotions con umbrales ajustados en la misma validacion y neutral fijado a 0.5), pero la tabla comparativa no aparece completa en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB de pesos mas activaciones y cache, en torno a 2,5-3 GB para lotes pequenos.
- VRAM estimada en bf16: aproximadamente 1 GB de pesos, en torno a 1,5-2 GB con overhead.
- Cabe en cualquier GPU de consumo moderna: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, e incluso en GPUs con 4 GB si se usa cuantizacion.
- En CPU es viable con cuantizacion int8 dinamica de las capas lineales; el autor advierte que la cuantizacion desplaza los logits y obliga a reajustar umbrales y recalibrar.
- Despliegue recomendado con `transformers` (pipeline o `AutoModelForSequenceClassification`), Text Embeddings Inference o endpoints de Hugging Face. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput no disponibles en la informacion proporcionada; para un encoder de 435 M parametros con contexto de 128 tokens se espera un throughput alto en GPU, pero no se aportan cifras.
- Evitar fp16: DeBERTa-v3 es propenso a overflow en precision media; usar fp32 o bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 GoEmotions | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VvG-1 | 435 M (DeBERTa-v3-large) | 128 tokens | 0.5219 | Apache 2.0 | Hugging Face |
| rosa-v1-cal (ROSA v1) | no disponible (BERT-base) | no disponible | no disponible | no disponible | Hugging Face |
| Clasificadores BERT-base en GoEmotions | ~110 M | 512 tokens | no disponible en la informacion | variable | Hugging Face |

La comparacion directa con `rosa-v1-cal` se menciona en la model card, pero los valores numericos de esa alternativa no estan incluidos en la informacion disponible. No se aportan datos de otros clasificadores de emociones comparables.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- La ventana de entrada es de 128 tokens: textos mas largos se truncan, lo que puede perder emociones expresadas al final del documento.
- Las probabilidades representan fracciones de acuerdo entre anotadores, no certeza del modelo; valores por debajo de 0.5 son normales incluso en casos claros, y los umbrales suelen estar entre 0.2 y 0.45.
- La clase `neutral` es una decision de dominio: si el texto de destino es casi siempre emocional o casi nunca, conviene corregir el prior de neutral (por ejemplo, con el metodo de Saerens et al., 2002) y acotar el desplazamiento.
- La cuantizacion int8 desplaza los logits y puede degradar la calibracion; es necesario reajustar umbrales y recalibrar sobre datos de validacion propios.
- No usar fp16 por riesgo de overflow en DeBERTa-v3.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos o negativos en la deteccion de emociones, especialmente en textos ironicos, sarcasticos o con emociones mixtas.
- Sesgos potenciales derivados del corpus GoEmotions (comentarios de Reddit en ingles), que puede sobrerrepresentar ciertos registros y demografias.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willt-dc/VvG-1
- DOI: https://doi.org/10.57967/hf/12315
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset dair-ai/emotion: https://huggingface.co/datasets/dair-ai/emotion
