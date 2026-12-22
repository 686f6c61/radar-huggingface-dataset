# netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit

## Resumen

Esta ficha describe una cuantizacion de 2,5 bits del modelo Gemma 4 31B de Google DeepMind, publicada por el usuario netprojects con el nombre `gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit`. Se trata de un modelo denso de 31.000 millones de parametros (31B) que procesa texto e imagenes y genera texto, orientado a razonamiento, programacion y conversacion multimodal. La build emplea un formato propio denominado LayerFit TCQ (trellis-coded quantization), un esquema de cuantizacion con codebook enrejado y decodificador incluido en el propio repositorio, pensado para ejecutarse en Apple Silicon mediante la libreria MLX y MLX-VLM.

El problema que resuelve es el de ejecutar un modelo de 31B en equipos con memoria unificada limitada: el repositorio ocupa 11,2 GB (11,1 GB de descarga) frente a los 14,1 GB de la variante LayerFit de 2,5 bits sin TCQ, y frente al peso en BF16 del modelo original. Segun la model card, la cuantizacion mantiene el 89,7 % de coincidencia en el siguiente token sobre las propias respuestas del modelo BF16 y obtiene 195/200 en GSM8K con decodificacion greedy, con un pico de memoria medido de 13,3 GB en las pruebas del autor.

Su relevancia actual es doble: por un lado, demuestra un metodo de compresion agresiva (2,5 bits por peso) con decodificador propio en GPU; por otro, es un ejemplo de build experimental con muy poca adopcion (2 descargas, 0 likes en el momento de la consulta) y que exige `--trust-remote-code`, lo que obliga a evaluar con cautela su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4, texto + vision) |
| Parametros totales | 31B (modelo base `google/gemma-4-31B-it`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona pruebas con prompts de 4.096 tokens) |
| Tipos de cuantizacion | 2,5 bits por peso en las capas de lenguaje (LayerFit TCQ, trellis-coded quantization); embeddings y cabeza de salida en 3 bits; torre de vision en bfloat16 |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 (segun el campo `license` del repo y la model card, con enlace a la licencia de Gemma 4) |
| Formato de pesos | MLX safetensors con codigo personalizado (`gemma_trellis.py`), libreria `mlx` / `mlx-vlm` |
| Tamano del repositorio | 11,2 GB |
| Pipeline | image-text-to-text |
| Requiere `trust_remote_code` | Si |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B, un transformer denso de 31.000 millones de parametros desarrollado por Google DeepMind, con capacidad multimodal de entrada (texto e imagen) y salida de texto. La model card indica que esta pensado para generacion de texto, programacion y razonamiento, y remite a la model card original para el modo de razonamiento (etiquetas think), los ajustes de muestreo y los benchmarks publicados.

La innovacion de esta build es el esquema de cuantizacion LayerFit TCQ. Segun el autor, se parte de la revision `842da379` de los pesos de Google y se codifican conjuntamente los pesos de todas las capas de lenguaje a lo largo de un trellis (codebook enrejado) a 2,5 bits por peso; despues se ajustan las escalas (fine-tuning de scales) contra las respuestas del modelo original. El decodificador descomprime los pesos en la GPU dentro de la propia multiplicacion matricial. Los embeddings y la cabeza de salida se mantienen en 3 bits y la torre de vision permanece en bfloat16. El formato trellis y su herramienta de redondeo provienen del proyecto Sushi (licencia MIT); el decodificador MLX, el texto de muestra y el ajuste son del autor. Los detalles del procedimiento estan en `layerfit-recipe.json` del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card original de Gemma 4 y no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento y resolucion de problemas matematicos: la model card reporta 195/200 en GSM8K (200 preguntas, decodificacion greedy) para esta build.
- Generacion de codigo: el ejemplo de uso de la model card pide una funcion Python que fusione dos listas ordenadas.
- Entrada de imagenes (pipeline `image-text-to-text`): la torre de vision se conserva en bfloat16 y el autor indica que la entrada de imagen funciona.
- Soporte de tool calling / function calling, segun los tags del repositorio y la model card.
- Modo de razonamiento (etiquetas think) heredado del modelo base; la model card remite a la original para su configuracion.
- Capacidades multilingues: no detalladas en la informacion proporcionada; la model card menciona que el conjunto de evaluacion de documentos incluye "otros idiomas".
- Ejecucion local en Apple Silicon mediante MLX y MLX-VLM, con servidor compatible con OpenAI (`python -m mlx_vlm server`).

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un flujo conversacional usando MLX-VLM, con un pico de memoria medido de 11,7 GB para prompts de 64 tokens, lo que permite trabajar en equipos Apple Silicon de memoria unificada alta sin depender de la nube.
- Analisis de documentos e imagenes en local: al aceptar entrada de imagen y texto, sirve para extraer informacion de capturas, diagramas o documentos escaneados en un entorno sin conexion. Conviene tener en cuenta que el autor advierte de que la fidelidad frente al modelo original baja en documentos (69,1 % de coincidencia en el siguiente token, KL de 0,928) respecto a las respuestas de chat.
- Razonamiento matematico asistido: con 195/200 en GSM8K en las pruebas del autor, es adecuado para resolver problemas aritmeticos de varios pasos en un asistente educativo o de validacion de calculos, siempre con verificacion posterior.
- Agente con tool calling en un servidor local compatible con OpenAI: el servidor de MLX-VLM expone una API compatible con OpenAI, lo que facilita integrar el modelo en pipelines de automatizacion que invocan funciones o herramientas externas.
- Prototipado de aplicaciones multimodales en Apple Silicon: para desarrolladores que quieran probar flujos image-text-to-text en Mac antes de pasar a un despliegue en servidor, esta build reduce el espacio en disco a 11,1 GB frente a los 14,1 GB de la variante LayerFit 2,5 bits.
- Evaluacion de tecnicas de cuantizacion: investigadores interesados en trellis-coded quantization y en el ajuste de escalas contra las respuestas del modelo original pueden reproducir el procedimiento a partir de `layerfit-recipe.json` y del repositorio del autor.
- Chat conversacional con contexto moderado: el autor midio 15,1 GB de pico de memoria con un prompt de 4.096 tokens y un rendimiento de 28 a 32 tokens por segundo en un MacBook Pro M5 Max, cifras compatibles con sesiones de chat de longitud media.

## Benchmarks y rendimiento

La model card incluye una comparativa interna entre dos builds del mismo autor, medida en un MacBook Pro M5 Max (128 GB) el 21 y 22 de diciembre de 2026 contra la version BF16 de Google ejecutada en MLX. "Propias respuestas" son 4.955 tokens escritos por el modelo BF16 para prompts de chat; "documentos" son 16.409 posiciones de tokens de prosa, codigo, matematicas y otros idiomas no usados para construir la build. Menor KL indica mayor cercania al original.

| Metrica | 2.5-bit LayerFit TCQ (esta build) | 2.5-bit LayerFit |
|---|---|---|
| Tamano | 11,1 GB | 14,1 GB |
| Coincidencia de siguiente token, propias respuestas | 89,7 % | 88,4 % |
| KL, propias respuestas | 0,243 | 0,289 |
| Coincidencia de siguiente token, documentos | 69,1 % | 64,8 % |
| KL, documentos | 0,928 | 1,087 |
| GSM8K (200 preguntas, greedy) | 195/200 | 194/200 |
| Pico de memoria en las pruebas | 13,3 GB | 16,1 GB |

Rendimiento medido en el mismo MacBook Pro M5 Max: 28 a 32 tokens por segundo de generacion y 400 a 640 tokens por segundo de lectura de prompt. Pico de memoria de 11,7 GB con un prompt de 64 tokens y de 15,1 GB con un prompt de 4.096 tokens.

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) para esta build; la model card remite a la original de Gemma 4 para las puntuaciones publicadas del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta un pico de 13,3 GB en sus pruebas; 11,7 GB con un prompt de 64 tokens y 15,1 GB con un prompt de 4.096 tokens. El repositorio ocupa 11,2 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; las mediciones se hicieron en un MacBook Pro M5 Max con 128 GB. No se proporcionan datos para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos unos 16 GB de memoria unificada segun los picos medidos, aunque el margen con 16 GB es ajustado para prompts largos.
- Opciones de despliegue: MLX-VLM (libreria `mlx_vlm`, con `trust_remote_code=True`) y servidor compatible con OpenAI mediante `python -m mlx_vlm server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 28 a 32 tokens por segundo de generacion y 400 a 640 tokens por segundo de lectura de prompt en un MacBook Pro M5 Max (128 GB).
- Dependencias: version concreta de MLX-VLM desde el commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf` de `Blaizzy/mlx-vlm`, mas `torch` y `torchvision` para el procesador de imagen.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con otras builds del mismo autor sobre el mismo modelo base. No hay datos de modelos de terceros en la informacion proporcionada.

| Build | Tamano | Coincidencia (propias respuestas) | KL (propias respuestas) | Coincidencia (documentos) | KL (documentos) | GSM8K | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 2.5-bit LayerFit TCQ (esta build) | 11,1 GB | 89,7 % | 0,243 | 69,1 % | 0,928 | 195/200 | 13,3 GB |
| 2.5-bit LayerFit | 14,1 GB | 88,4 % | 0,289 | 64,8 % | 1,087 | 194/200 | 16,1 GB |
| 3-bit LayerFit | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| 4-bit LayerFit | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card indica que, para la mayor fidelidad frente al original, conviene usar las builds de 3 o 4 bits del mismo autor, enlazadas en el repositorio. No se dispone de comparativas con otros modelos de 31B ni con otras tecnicas de cuantizacion.

## Limitaciones y advertencias

- Requiere `--trust-remote-code`: la carga ejecuta `gemma_trellis.py`, codigo del autor incluido en el repositorio. Es un riesgo de seguridad que debe evaluarse antes de usar en produccion.
- Dependencia de una version concreta de MLX-VLM (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`); otras versiones pueden no ser compatibles.
- Fidelidad reducida en documentos: el autor advierte de que en documentos la build se aleja claramente mas del original que en respuestas de chat (69,1 % de coincidencia y KL de 0,928). Para tareas sobre texto existente, recomienda las builds de 3 o 4 bits.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion en la informacion disponible; al tratarse de una cuantizacion de 2,5 bits, la desviacion respecto al modelo original es medible y debe tenerse en cuenta.
- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del modelo base Gemma 4.
- Idiomas soportados: no detallados; la model card solo menciona que el conjunto de evaluacion de documentos incluye otros idiomas.
- Longitud de contexto: no se especifica en la informacion disponible; las pruebas del autor cubren hasta 4.096 tokens de prompt.
- Adopcion muy baja: 2 descargas y 0 likes en el momento de la consulta; es una build experimental sin validacion comunitaria.
- Licencia: Apache 2.0 segun el repositorio, con enlace a la licencia de Gemma 4; deben revisarse `NOTICE` y `THIRD_PARTY_NOTICE.md` para las atribuciones de Sushi (MIT) y los cambios respecto al modelo original.
- "LayerFit" es una marca registrada de NetProjects; el autor declara no estar afiliado a Google ni a Sushi.
- Solo Apple Silicon: el formato MLX no es portable a GPU NVIDIA sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 2.5-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Variante 3-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Variante 4-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Proyecto Sushi (formato trellis): https://github.com/beamivalice/sushi
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio del autor: https://netprojects.com
