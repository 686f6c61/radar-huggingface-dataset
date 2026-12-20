# pkrisz/hun2eng-70m

## Resumen

`hun2eng-70m` es un modelo de traduccion automatica hungaro-ingles desarrollado por el usuario pkrisz, entrenado desde cero con una arquitectura T5Gemma2 de tipo encoder-decoder. Con 70,6 millones de parametros, 9 capas de encoder y 3 de decoder, esta disenado para traducir frases sueltas o pasajes cortos (hasta 256 tokens de entrada y salida). El autor lo presenta explicitamente como un proyecto de aprendizaje ("toy model") y advierte de que no debe usarse para tareas serias.

Su relevancia radica en que demuestra que es posible entrenar un modelo de traduccion funcional con un presupuesto minimo: 22 horas en una RTX 4090 alquilada y unos 16 dolares. El corpus de entrenamiento contiene 7,28 millones de pares de traduccion tras el filtrado, con aproximadamente 6.200 millones de tokens vistos a lo largo de 15 epocas, predominantemente sinteticos (algunos por destilacion y otros generados programaticamente) y complementados con el dataset MASSIVE de AmazonScience.

La arquitectura T5Gemma2 se ha usado sin la parte multimodal, con un tokenizador BPE personalizado de 32.000 tokens y sensible a mayusculas, y con mas capas en el encoder para concentrar capacidad en la comprension del hungaro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma2 (encoder-decoder transformer, sin componente multimodal) |
| Parametros totales | 70.676.992 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada y 256 tokens de salida |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos en fp32, 283 MB) |
| Idiomas soportados | Hungaro (hu) como origen, ingles (en) como destino |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

Otras especificaciones de arquitectura:

| Parametro | Valor |
|---|---|
| Capas de encoder | 9 |
| Capas de decoder | 3 |
| Dimension oculta | 512 |
| Dimension feed-forward | 1920 |
| Mecanismo de atencion | GQA (Grouped Query Attention) |
| Cabezas de query | 8 |
| Cabezas key-value | 4 |
| Dimension de cabeza | 128 |
| Embeddings atados | Si |
| Vocabulario | 32.000 (BPE personalizado, sensible a mayusculas) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura T5Gemma2, una variante moderna de encoder-decoder que en su forma original incluye capacidades multimodales; aqui se ha despojado de la torre de vision y del proyector multimodal para reducir el consumo de memoria. La asignacion de capas (9 en el encoder frente a 3 en el decoder) prioriza la comprension de la entrada hungara, que es la parte mas compleja de la tarea, y acelera la inferencia al reducir el coste del decoder autoregresivo. La atencion usa GQA con 8 cabezas de query y 4 de key-value, y los embeddings estan atados entre encoder y decoder.

El entrenamiento se realizo sobre un corpus predominantemente sintetico que combina datos generados programaticamente, datos destilados y el dataset MASSIVE. Tras aplicar heuristicas de filtrado especificas del corpus (longitudes muy dispares, eliminacion de boilerplate, reparacion de codificaciones y comprobaciones de consistencia), quedaron 7,28 millones de pares de traduccion. El modelo vio unos 6.200 millones de tokens en 15 epocas, con 22 horas de entrenamiento en una RTX 4090 alquilada. Se aplico aumento de datos para cubrir debilidades detectadas, como la conversion de texto en minusculas a mayusculas para mejorar la alineacion con el tokenizador sensible a mayusculas. El dataset sintetico incluye frases cortas generadas programaticamente para ensenar convenciones concretas: horas de reloj (por ejemplo, "fel 7" se traduce como "half past 6"), parentescos ("huga" como "younger sister"), uso de "they" singular para genero ambiguo y preservacion literal de cantidades, unidades, nombres e identificadores.

## Capacidades

- Traduccion de texto de hungaro a ingles para frases sueltas y pasajes cortos (hasta 256 tokens).
- Entrada de texto plano sin prompt ni prefijo especial.
- Cierta robustez ante entrada del mundo real: mayusculas, erratas menores, caracteres unicode y emojis.
- Preservacion de formato y marcado: etiquetas HTML, cadenas JSON, nombres de fichero e identificadores se mantienen verbatim.
- Manejo de convenciones culturales hungaras: horas de reloj, parentescos y genero ambiguo con "they" singular.
- No soporta traduccion inversa (ingles a hungaro).
- No dispone de tool calling, modo thinking, vision ni audio.

## Casos de uso

- Prototipado e investigacion de traduccion automatica: sirve como linea base ligera para experimentar con arquitecturas encoder-decoder y pipelines de datos sinteticos sin necesidad de GPUs de gran capacidad.
- Traduccion de contenido breve en aplicaciones de bajo riesgo: mensajes de chat, titulares, pies de foto o notificaciones cortas donde un error ocasional es tolerable y no hay consecuencias criticas.
- Normalizacion de datos multilingues en investigacion: traduccion rapida de corpus hungaros de dominio especifico (por ejemplo, comentarios o resenas) para analisis exploratorio o generacion de datasets paralelos aproximados.
- Extraccion de informacion estructurada: al preservar JSON, etiquetas HTML y nombres de fichero, puede usarse para traducir los campos de texto de registros estructurados manteniendo intacta la sintaxis.
- Educacion y demostraciones: su bajo coste de ejecucion (283 MB en fp32) lo hace adecuado para talleres y tutoriales sobre entrenamiento de modelos de traduccion desde cero.
- Filtrado o preetiquetado en pipelines de datos: como primer paso para generar traducciones aproximadas que luego se revisan o se usan para entrenar modelos mayores.
- Traduccion de interfaces y cadenas cortas en prototipos: textos de botones, menus o mensajes de error de pocas palabras, aprovechando la preservacion de mayusculas y formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente una tabla de ejemplos seleccionados manualmente ("cherry-picked") que muestran traducciones correctas de frases como "Az orvos azt mondta, hogy tobbet kellene mozognom..." o "HOL A SZINHAZ?", pero no se proporcionan metricas cuantitativas como BLEU, COMET o METEOR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 283 MB en fp32; con cuantizacion a fp16 o int8 el consumo seria aun menor (no se han publicado pesos cuantizados).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor lo entreno en una RTX 4090, pero para inferencia basta con una GPU de gama baja o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (verificado para PyTorch 2.14.0 y Transformers 5.17.0), con la clase `T5Gemma2ForConditionalGeneration` o una subclase que elimine la torre de vision. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hun2eng-70m | 70,6 M | 256 tokens | hu -> en | CC-BY-SA-4.0 | Entrenado desde cero, corpus sintetico, proyecto de aprendizaje |
| Helsinki-NLP/opus-mt-hu-en | ~77 M | ~512 tokens | hu -> en | CC-BY-4.0 | Modelo MarianMT entrenado con datos paralelos de OPUS; referencia establecida en traduccion hungaro-ingles |
| Facebook NLLB-200 (variante 600M) | 600 M | 512 tokens | 200 idiomas | CC-BY-NC-4.0 | Modelo multilingue de mayor tamano y cobertura, pero con licencia no comercial |

La comparativa se basa en caracteristicas publicas conocidas de los modelos alternativos; no se dispone de datos de benchmarks para comparar el rendimiento real de `hun2eng-70m` frente a ellos.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo "no esta pensado para tareas serias" y "generara sinsentidos".
- Los modismos suelen traducirse de forma literal.
- Pueden desaparecer palabras, calificadores y negaciones durante la traduccion.
- Las traducciones de erratas y texto sin acentos pueden ser peores que las de texto limpio.
- Sesgo estereotipado de genero (he/she) en la eleccion de pronombres.
- No soporta traduccion de ingles a hungaro.
- Contexto muy limitado: 256 tokens de entrada y salida, insuficiente para documentos o parrafos largos.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y compartir derivados bajo la misma licencia.
- Alucinacion posible en entradas fuera de distribucion o con vocabulario poco frecuente.
- No se han publicado benchmarks ni evaluaciones sistematicas que permitan estimar su calidad real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pkrisz/hun2eng-70m
- Dataset de formato de palabras sintetico: https://huggingface.co/datasets/pkrisz/hun2eng-synthetic-word-formatting
- Dataset de frases cotidianas sinteticas: https://huggingface.co/datasets/pkrisz/hun2eng-synthetic-everyday-sentences
- Dataset MASSIVE (AmazonScience): https://huggingface.co/datasets/AmazonScience/massive
- Articulo arXiv 2010.06354 (MASSIVE): https://arxiv.org/abs/2010.06354
- Articulo arXiv 2204.08582: https://arxiv.org/abs/2204.08582
- Articulo arXiv 2512.14856: https://arxiv.org/abs/2512.14856
