# vechey/khmersense-xlmr-sentiment

## Resumen

KhmerSense es un clasificador de sentimiento triclase (negativo, neutro, positivo) especializado en comentarios de redes sociales en jemer, ingles y mezcla jemer-ingles. Lo desarrolla Chhorn Vechey y se distribuye como un adaptador LoRA sobre el modelo base `cardiffnlp/twitter-xlm-roberta-base-sentiment`, un XLM-RoBERTa afinado para sentimiento en Twitter. El modelo resuelve un hueco concreto: la ausencia de recursos publicos de analisis de sentimiento en jemer, uno de los idiomas con menor cobertura en el ecosistema NLP.

La relevancia practica viene de su enfoque de entrenamiento: ante la falta de un corpus jemer etiquetado, el autor emplea *translate-train*, traduciendo 1.200 comentarios ingleses etiquetados manualmente al jemer con NLLB-200 y anadiendo 154 comentarios escritos a mano que cubren jerga de YouTube, comentarios neutros casuales y negativos. El resultado es un modelo pequeno (278 millones de parametros totales, de los cuales solo 1,18 millones son entrenables en el adaptador) que mejora de forma medible sobre el modelo base en un conjunto de prueba de oro escrito a mano.

Es un modelo de nicho, con 38 descargas y ninguna valoracion en el momento de redactar esta ficha, orientado a integraciones ligeras de moderacion y analisis de opinion en comunidades jemeres y bilingues. Su licencia MIT y su tamano lo hacen facil de desplegar incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con adaptador LoRA y cabeza de clasificacion |
| Parametros totales | 278.045.955 |
| Parametros activos | no aplica (no es MoE); 1,18 M entrenables en el adaptador (0,42 %) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch, no documentada) |
| Idiomas soportados | jemer (km), ingles (en), mezcla jemer-ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de `cardiffnlp/twitter-xlm-roberta-base-sentiment`, un encoder XLM-RoBERTa afinado previamente para clasificacion de sentimiento en tuits. Sobre el se aplica un adaptador LoRA con r=16, alpha=32 y dropout 0,1 en las proyecciones query y value de la atencion, ademas de la cabeza de clasificacion. El entrenamiento se realizo con un bucle de PyTorch escrito a mano, optimizador AdamW con learning rate 2e-4, 3 epocas, tamano de lote 16 y calentamiento lineal, seleccionando la mejor epoca por macro-F1 en validacion. Todo el entrenamiento se ejecuto en CPU.

El conjunto de datos combina 1.200 comentarios ingleses etiquetados por humanos del dataset `mteb/tweet_sentiment_multilingual` (balanceado) con sus traducciones al jemer generadas por `facebook/nllb-200-distilled-600M`, a las que se eliminan los espacios entre palabras jemeres que inserta NLLB para aproximarse a la escritura real de los comentarios. A esto se anaden 154 comentarios estilo YouTube escritos a mano (jerga de hype, comentarios neutros casuales y negativos) en ingles, jemer y mixto, repetidos dos veces. El total asciende a 2.708 ejemplos de entrenamiento y 648 de validacion. No se documenta uso de RLHF ni DPO, algo esperable en un clasificador de este tamano.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre texto corto tipo comentario.
- Procesamiento de jemer nativo, ingles y texto mixto jemer-ingles en una misma entrada.
- Manejo razonable de jerga de redes sociales y cultura de YouTube (palabras de hype como "insane", emojis de llanto, etc.) tras la version 3.
- Reconocimiento parcial de comentarios neutros casuales, tras el reequilibrado introducido en la version 3.
- Integracion directa con el pipeline `text-classification` de Transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comentarios en comunidades jemeres: el modelo permite etiquetar automaticamente el tono de los comentarios en plataformas de noticias o foros jemeres, filtrando negatividad antes de la revision humana y reduciendo la carga de moderadores que no dominan el idioma.
- Analisis de opinion en canales de YouTube jemeres: dado que fue entrenado especificamente con jerga de YouTube, es adecuado para agregar el sentimiento de miles de comentarios y detectar reacciones de hype o rechazo ante un video.
- Monitorizacion de marca en redes bilingues: al manejar mezcla jemer-ingles, sirve para rastrear menciones de una marca en cuentas que alternan ambos idiomas, algo habitual en Camboya.
- Enrutamiento de tickets de soporte: clasificar la emocion de un mensaje entrante para priorizar quejas negativas hacia agentes humanos y derivar comentarios neutros o positivos a respuestas automaticas.
- Investigacion sociolinguistica: analizar la polaridad de corpus de comentarios jemeres recogidos de redes sociales, aprovechando que el modelo tolera texto informal y sin espacios entre palabras.
- Filtrado previo en pipelines de datos: descartar o etiquetar comentarios toxicos o negativos antes de alimentar un sistema de analisis mayor, como un resumen de opiniones o un panel de control.
- Prototipado rapido en CPU: su tamano (278 M de parametros) y su licencia MIT permiten desplegarlo en una maquina sin GPU para validar una idea de producto antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de prueba escritos a mano (antes = modelo base, despues = KhmerSense v3):

| Conjunto de prueba | n | Precision antes | Precision despues | Macro-F1 antes | Macro-F1 despues |
|---|---|---|---|---|---|
| Gold test - todos | 102 | 81 % | 92 % | 0,82 | 0,92 |
| Gold - jemer | 61 | 84 % | 93 % | 0,84 | 0,94 |
| Gold - mixto jemer/ingles | 15 | 93 % | 100 % | 0,94 | 1,00 |
| Gold - ingles | 26 | 69 % | 85 % | 0,70 | 0,83 |
| Gold - jerga, bromas, sarcasmo | 13 | 38 % | 69 % | 0,19 | 0,41 |
| Slang test (palabras de hype de YouTube) | 38 | 71 % | 95 % | 0,67 | 0,96 |
| Validacion - jemer (traducido) | 324 | 45 % | 61 % | 0,40 | 0,61 |
| Validacion - ingles (humano) | 324 | 71 % | 71 % | 0,71 | 0,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 para los 278 M de parametros, y en torno a 0,6 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) ofrece latencias de milisegundos por lote.
- Cabe en GPU consumer: si, en todas las NVIDIA modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: pipeline de Transformers, text-embeddings-inference, servidores de inferencia compatibles con endpoints de Hugging Face, y exportacion a ONNX o cuantizacion dinamica de PyTorch para reducir latencia en CPU.
- Latencia y throughput estimados: no disponibles en la model card; al ser un encoder base de 278 M, el throughput tipico en CPU ronda decenas de clasificaciones por segundo y en GPU supera el centenar por segundo, pero son estimaciones no verificadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| vechey/khmersense-xlmr-sentiment | 278 M | no disponible | jemer, ingles, mixto | MIT | Especializado en jemer y jerga de YouTube; 92 % de precision en gold test propio |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | 278 M | 512 tokens (XLM-R base) | multilingue (100 idiomas) | no disponible en la informacion | Modelo base; cobertura multilingue amplia pero mucho mas debil en jemer (45 % en validacion jemer) |
| Modelos de sentimiento multilingues genericos (p. ej. variantes de XLM-R o mBERT afinadas) | 170-560 M | 512 tokens | multilingue | variable | Sin ajuste especifico en jemer ni en jerga de redes sociales; rendimiento en jemer no documentado en la informacion disponible |

La comparativa con alternativas especificas para jemer no esta disponible: la model card senala que no existe un corpus publico de sentimiento en jemer, lo que sugiere una ausencia de modelos especializados comparables.

## Limitaciones y advertencias

- El sarcasmo sigue siendo un punto debil: la model card reconoce que frases como "Oh wow only 3 hours late. Amazing service." se clasifican a menudo de forma incorrecta (69 % de precision en el subconjunto de sarcasmo y bromas).
- El entrenamiento en jemer se basa en tuits traducidos automaticamente por NLLB, no en comentarios jemeres etiquetados por humanos; un corpus humano mejoraria el rendimiento, como demuestra el 61 % de macro-F1 en la validacion jemer traducida frente al 94 % en el gold test jemer.
- El conjunto de prueba de oro es pequeno (102 comentarios), por lo que diferencias de pocos puntos porcentuales no son estadisticamente significativas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente en textos ambiguos o muy cortos.
- Sesgos potenciales derivados del corpus original de Twitter y de las traducciones automaticas: el dominio de entrenamiento son tuits y comentarios de YouTube, no resenas formales ni texto literario.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el modelo base `cardiffnlp/twitter-xlm-roberta-base-sentiment` tiene su propia licencia que conviene revisar antes de un despliegue comercial.
- Para produccion, conviene calibrar los umbrales de decision con datos propios del dominio y monitorizar el rendimiento, dado el bajo numero de descargas y la ausencia de validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vechey/khmersense-xlmr-sentiment
- Aplicacion demo KhmerSense: https://vechey-khmersense.hf.space
- Modelo base: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- Dataset de sentimiento multilingue usado: https://huggingface.co/datasets/mteb/tweet_sentiment_multilingual
- Modelo de traduccion NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
