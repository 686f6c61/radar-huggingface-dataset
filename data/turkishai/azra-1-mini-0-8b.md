# turkishai/Azra-1-Mini-0.8b

## Resumen
Azra 1-Mini 0.8b es un modelo vision-language de OCR especializado en la transcripcion de texto turco otomano en escritura arabe, tanto en estilo nesih (impreso o caligrafico) como en rika (manuscrito). Lo desarrolla el proyecto OttomanNLP; la ficha de Hugging Face que se analiza es una copia publicada por turkishai con los mismos pesos. El modelo resuelve un problema muy concreto: leer linea a linea documentos historicos otomanos y devolver la transcripcion conservando los caracteres arabigos originales, con una tasa de error de caracter (CER) baja incluso frente a modelos propietarios mucho mayores.

Con solo 852.985.920 parametros (aproximadamente 0,8 mil millones), el modelo resulta eficiente para inferencia sobre GPUs de consumo y para despliegue en pipelines de digitalizacion de archivos. Su relevancia actual radica en que el turco otomano es un idioma de bajos recursos (codigo ISO 639-3 `ott`) con poco material de entrenamiento y evaluacion; un modelo sub-millonario que compite con sistemas propietarios de ultima generacion en manos escritas supone una alternativa practica y de licencia abierta (Apache 2.0) para bibliotecas, archivos estatales e investigadores.

El modelo esta tipado en Hugging Face como `image-to-text` y esta pensado para imagenes de una sola linea de texto (satir bazli), no para paginas completas sin segmentacion previa. Su publicacion es muy reciente (24 de diciembre de 2026) y las descargas son aun escasas (42), por lo que la validacion comunitaria es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen 3.5 (tag `qwen3_5`), transformer multimodal de tipo vision-language |
| Parametros totales | 852.985.920 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible explicitamente; formato safetensors, por lo que son aplicables las cuantizaciones estandar aplicadas sobre transformers (FP16, BF16, 8-bit, 4-bit) |
| Idiomas soportados | `ott` (turco otomano), `tr` (turco), `ar` (arabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de una arquitectura vision-language de la familia Qwen 3.5 (tag especificado por el autor), lo que implica un componente de vision para codificar la imagen de linea de texto y un decoder de lenguaje que genera la transcripcion en caracteres arabigos. Con unos 853 millones de parametros totales, el bloque de lenguaje es pequeno, pero el codificador visual y la tarea (OCR de una sola linea) permiten un rendimiento competitivo frente a modelos generalistas de escala mucho mayor.

Los datos y el protocolo de entrenamiento no se detallan en la informacion disponible: no se indica numero de tokens, composicion del dataset (aunque se enlaza como referencia el dataset `OttomanNLP/ottoman-turkish-printed-pages`), ni si hubo RLHF o DPO. Las metricas declaradas en la ficha (`accuracy`, `cer`) indican que la evaluacion se realizo contra un conjunto de test de turco otomano con tasa de error de caracter, pero sin publicar el protocolo de division. La ficha tampoco describe innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades
- OCR linea a linea en texto impreso o caligrafico nesih, con transcripcion en caracteres arabigos originales.
- OCR de texto manuscrito en escritura rika, donde el modelo declara el mejor resultado de su comparativa.
- Salida textual en los alfabetos y variedades linguisticas del turco otomano, turco moderno y arabe (`ott`, `tr`, `ar`).
- Procesamiento de imagenes de una sola linea como entrada multimodal (image-to-text).
- Integracion con motores de inferencia tipo vLLM (tag explicito) y con librerias de transformers.
- No consta soporte de tool calling ni de modo agente; no se describe modo de razonamiento ni etiquetas think.
- No se describen capacidades de audio ni de generacion de imagen.

## Casos de uso
- Digitalizacion de archivos historicos: se recortan las lineas de documentos otomanos impresos y el modelo transcribe cada linea a texto arabigo, reduciendo el trabajo manual de paleografos; la salida puede almacenarse como capa de texto relevante para busqueda.
- Transcripcion de manuscritos: la vacante mas clara de Azra 1-Mini es la escritura rika, donde supera a modelos propietarios grandes, de modo que resulta una opcion razonable para preparar transcripciones preliminares revisables por expertos.
- Investigacion filologica: un modelo abierto de bajo coste permite repetir la misma pasada de OCR sobre corpus anotados y comparar resultados, sin restricciones derivadas de APIs comerciales.
- Publicacion de bibliotecas digitales: cada pagina se segmenta en lineas y el modelo genera transcripciones alineadas, integrrables con visores de documentos historicos.
- Entrenamiento y evaluacion de sistemas auxiliares: como la salida es en arabe otomano, el OCR sirve de preprocesado para modelos de traduccion al turco moderno o para busqueda semantica en corpus historicos.
- Pipeline de investigacion repetible en GPUs de consumo: por el tamano reducido, universidades e investigadores pueden ejecutar lotes diarios de miles de lineas en un servidor modesto.
- LLM para asistencia a catalogacion: al estar bajo licencia Apache 2.0, se puede integrar en herramientas internas de catalogacion sin restricciones de distribucion.

## Benchmarks y rendimiento
La model card solo publica resultados de tasa de exito (100% - CER) en dos conjuntos de test, uno de nesih y otro de rika, comparados con modelos propietarios citados como Gemini 3.1 Pro y Qwen 3.8 Max (nombres y cifras tomadas tal cual de la documentacion original; no se han podido verificar de forma independiente).

| Conjunto | Modelo | Tamano | Tasa de exito (%) | Posicion |
|---|---|---|---|---|
| Nesih (impreso/caligrafico) | Gemini 3.1 Pro | no disponible | 82,82 | 1 |
| Nesih (impreso/caligrafico) | Azra 1-Mini 0.8b | 0,8B | 80,23 | 2 |
| Nesih (impreso/caligrafico) | Qwen 3.8 Max | no disponible | 74,26 | 3 |
| Rika (manuscrito) | Azra 1-Mini 0.8b | 0,8B | 67,08 | 1 |
| Rika (manuscrito) | Gemini 3.1 Pro | no disponible | 58,46 | 2 |
| Rika (manuscrito) | Qwen 3.8 Max | no disponible | 54,99 | 3 |

La ficha tambien incluye ejemplos cualitativos con CER por linea que van del 0,00% a valores del entorno del 2%, aunque no se especifica si corresponden a muestras del mismo conjunto de evaluacion. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otras pruebas genericas, lo cual es coherente con un modelo OCR especializado. Tampoco se ofrece informacion sobre el tamano de los conjuntos de test ni sobre intervalos de confianza.

## Requisitos de hardware
- Inferencia en BF16/FP16: el repo pesa 1,7 GB, de modo que la carga requiere del orden de 2 a 3 GB de VRAM incluyendo activaciones y el codificador visual, aunque no hay cifras oficiales publicadas.
- Cabe holgadamente en GPUs de consumo: tarjetas con 6-8 GB (RTX 3060, 4060 Laptop) y superiores (RTX 4070, 4080, 4090) deberian ser suficientes en precision reducida; el detalle exacto por cuantizacion no esta publicado.
- En GPUs de datacenter (A100, H100) se ejecutaria sin problema, aunque el modelo no las aprovecha en terminos de tamano; su utilidad ahi seria la de procesar lotes grandes.
- Opciones de despliegue: la model card taggea explicitamente `vllm`; por ser un modelo de transformers con pesos safetensors, deberia ser utilizable en TGI y en llama.cpp/Ollama previa conversion a GGUF (no se ha confirmado que existan conversiones oficiales).
- Latencia y throughput: no disponible. Por el tamano, se espera una latencia baja por linea, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nesih (%) | Rika (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Azra 1-Mini 0.8b | 0,8B | no disponible | 80,23 | 67,08 | Apache 2.0 | Abierto en Hugging Face |
| Gemini 3.1 Pro | no disponible | no disponible | 82,82 | 58,46 | Propietaria | API de pago |
| Qwen 3.8 Max | no disponible | no disponible | 74,26 | 54,99 | Propietaria | API de pago |
| Qwen 3.5 (base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Apache 2.0 (según familia) | Abierto en Hugging Face |

Los datos son los de la ficha original, que no indica los parametros ni el contexto de los modelos comparados. No se han encontrado en la informacion disponible otros modelos de OCR de turco otomano comparables.

## Limitaciones y advertencias
- El modelo esta optimizado para lineas individuales; sobre paginas completas sin segmentacion previa su accuracy puede degradarse, tal y como advierte el propio autor.
- La evaluacion se limita a dos conjuntos de test propios y a una metrica (tasa de error de caracter); no hay datos independientes ni de terceros.
- Riesgo de alucinacion en lineas con ruido, manchas o escritura danada: no hay un mecanismo de confianza o abstenction publicado.
- Los pesos son una copia de `OttomanNLP/Azra-1-Mini-0.8b`; para citas academicas debe usarse el repositorio original y la revision `7c1c429e9f3d3bad1d59b6ef802264f694b171be`.
- Licencia Apache 2.0: uso comercial permitido con atribucion; sin embargo, conviene verificar las condiciones del dataset de referencia si se usa para entrenamiento adicional.
- No hay informacion sobre longitud de contexto, cuantizaciones soportadas oficialmente ni rendimiento en idiomas distintos de `ott`, `tr` y `ar`.
- Uso responsable: al operar sobre documentos historicos, la salida debe pasar por revision humana antes de considerarse transcripcion definitiva.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/turkishai/Azra-1-Mini-0.8b
- Repositorio original: https://huggingface.co/OttomanNLP/Azra-1-Mini-0.8b
- Revision original citada: https://huggingface.co/OttomanNLP/Azra-1-Mini-0.8b/tree/7c1c429e9f3d3bad1d59b6ef802264f694b171be
- Dataset de referencia: https://huggingface.co/datasets/OttomanNLP/ottoman-turkish-printed-pages
- Tarjeta de prueba / blog: https://turkishai-blog.static.hf.space/kartlar/azra-1-mini-0-8b.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/belge-ocr-sablon.html
- Listado de modelos del autor: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
