# tadiecool29/STL-Full-FT-mt5-base-sentiment

## Resumen

STL-Full-FT-mt5-base-sentiment es un modelo de generacion de texto derivado de google/mt5-base, ajustado por completo (full fine-tuning) por el usuario tadiecool29 sobre un conjunto de datos de deteccion de postura (stance detection) y sentimiento en amharico. El modelo resuelve la tarea de clasificar la postura o el sentimiento de un texto en amharico reformulandola como una tarea de generacion texto-a-texto, aprovechando la arquitectura encoder-decoder de mT5.

El modelo cuenta con 582.401.280 parametros, hereda la tokenizacion multilingue de mT5 y se distribuye bajo licencia Apache 2.0 en formato safetensors. Es un modelo de nicho, con muy pocas descargas y sin resultados de benchmarks publicados, orientado a la investigacion en procesamiento de lenguaje natural para lenguas de bajos recursos como el amharico.

Su relevancia actual es limitada pero concreta: demuestra la viabilidad de aplicar ajuste completo sobre mT5-base para tareas de clasificacion en amharico, un idioma con escasa representacion en modelos especializados. Los resultados reportados por el autor (accuracy 0.6047, macro F1 0.5807) son modestos y deben interpretarse con cautela dado el tamano reducido del conjunto de evaluacion implicito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 582.401.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mT5-base soporta hasta 512 tokens de entrada por defecto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16, sin versiones GGUF publicadas) |
| Idiomas soportados | amharico (entrenamiento); mT5-base subyacente es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en mT5-base, un transformer encoder-decoder con atencion completa y vocabulario SentencePiece multilingue (aproximadamente 250.000 tokens). El ajuste se realizo mediante full fine-tuning, es decir, actualizando todos los parametros del modelo base, sobre el dataset Amharic_Stance_Sentiment_Normalized_Stratified del mismo autor. La tarea se plantea como text2text-generation, lo que permite formular la clasificacion de postura y sentimiento como una generacion condicionada.

Los hiperparametros de entrenamiento incluyen learning rate de 3e-4, batch total de 32 (batch 8 con acumulacion de gradientes de 4), optimizador AdamW fused con betas (0.9, 0.999), scheduler coseno con 300 pasos de warmup, 10 epocas, label smoothing de 0.05 y semilla 42. El entrenamiento se ejecuto con Transformers 5.16.1, PyTorch 2.11.0+cu128, Datasets 4.8.5 y Tokenizers 0.23.1. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto condicionada en formato texto-a-texto, orientada a la clasificacion de postura y sentimiento.
- Clasificacion de sentimiento y stance detection en amharico.
- Procesamiento de texto multilingue heredado de mT5-base, aunque el ajuste se centra en amharico.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad de clasificacion limitada a las etiquetas del dataset de entrenamiento.

## Casos de uso

- Analisis de sentimiento en redes sociales en amharico: el modelo puede clasificar publicaciones y comentarios en amharico para monitorizar la percepcion publica, aprovechando su ajuste especifico sobre datos normalizados y estratificados.
- Deteccion de postura en debates politicos: permite etiquetar la posicion de textos amharicos respecto a un tema, util para estudios de opinion y analisis de discurso.
- Investigacion en PLN de bajos recursos: sirve como punto de partida o baseline para experimentos con mT5 en amharico, dado su caracter de full fine-tuning documentado.
- Moderacion de contenido en plataformas amharoparlantes: puede asistir en la identificacion de tono negativo o posturas conflictivas en textos generados por usuarios.
- Enriquecimiento de datasets: puede usarse para preetiquetar grandes volumenes de texto amharico antes de una revision humana, reduciendo el coste de anotacion.
- Analisis de encuestas y feedback: clasificacion automatica de respuestas abiertas en amharico para extraer sentimiento agregado en estudios de mercado o sociales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion:

| Metrica | Valor |
|---|---|
| Loss | 1.1774 |
| Accuracy | 0.6047 |
| Macro F1 | 0.5807 |

Evolucion durante el entrenamiento (seleccion de epocas clave):

| Epoca | Validation loss | Accuracy | Macro F1 |
|---|---|---|---|
| 1.0 | 3.3935 | 0.3766 | 0.1378 |
| 4.0 | 1.1993 | 0.6047 | 0.5993 |
| 7.0 | 1.1774 | 0.6047 | 0.5807 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica unos 3-4 GB.
- VRAM estimada en fp16: aproximadamente 1,2 GB para pesos, con overhead total en torno a 2-3 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en A100/H100 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas.
- Opciones de despliegue: transformers con pipeline text2text-generation, TGI, vLLM (soporte de encoder-decoder limitado), llama.cpp no aplica por falta de pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 582M parametros, la inferencia es rapida en GPU consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STL-Full-FT-mt5-base-sentiment | 582M | no disponible (512 por defecto en mT5) | Stance/sentimiento en amharico | Apache 2.0 | Hugging Face |
| google/mt5-base | 582M | 512 | Generacion multilingue general | Apache 2.0 | Hugging Face |
| google/mt5-small | 300M | 512 | Generacion multilingue general | Apache 2.0 | Hugging Face |
| Modelos de sentimiento multilingues (p. ej. XLM-R base ajustados) | ~278M | 512 | Clasificacion multilingue | MIT/Apache segun variante | Hugging Face |

No se dispone de comparativas de rendimiento directas con otros modelos especializados en amharico en la informacion proporcionada.

## Limitaciones y advertencias

- Accuracy de 0.6047 y macro F1 de 0.5807: rendimiento modesto que limita su uso en produccion sin validacion adicional.
- Riesgo elevado de alucinacion al ser un modelo generativo aplicado a clasificacion; puede producir etiquetas fuera del conjunto esperado.
- Entrenado exclusivamente sobre un dataset de amharico; su comportamiento en otros idiomas no esta validado.
- No se documenta la composicion ni el tamano del dataset, lo que impide evaluar sesgos de representacion.
- Posibles sesgos derivados de la fuente de los datos (redes sociales, temas politicos) que pueden reflejarse en las clasificaciones.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el dataset subyacente requiere cautela legal.
- Modelo con muy pocas descargas y sin validacion externa; no recomendado como unico componente en sistemas criticos.
- No hay pesos cuantizados publicados, lo que limita su despliegue en entornos con restricciones de memoria muy severas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/STL-Full-FT-mt5-base-sentiment
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de entrenamiento: https://huggingface.co/datasets/tadiecool29/Amharic_Stance_Sentiment_Normalized_Stratified
