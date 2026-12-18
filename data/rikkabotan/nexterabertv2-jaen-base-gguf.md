# RikkaBotan/NexteraBERTv2-JaEn-base-gguf

## Resumen

NexteraBERTv2-JaEn-base-gguf es la versión cuantizada en formato GGUF del encoder NexteraBERTv2-JaEn-base, un modelo de tipo BERT con cabeza de masked language modeling (fill-mask) desarrollado por RikkaBotan, investigador independiente japones. El modelo cubre japones e ingles y esta pensado para tareas de representacion y prediccion de tokens enmascarados, no para generacion autoregresiva.

El repositorio contiene seis ficheros GGUF con distintos niveles de cuantizacion (de F32 sin cuantizar hasta Q4_K_M de 4 bits), cada uno autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza del modelo. La relevancia practica radica en que reduce el peso de 633,8 MiB (F32) a 112,7 MiB (Q4_K_M) manteniendo una precision muy cercana al modelo original en fp32, lo que facilita el despliegue en entornos con recursos limitados.

Un detalle critico: aunque los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. Deben cargarse a traves del script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desquantiza los pesos hacia el modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT con cabeza de masked LM (nexterabert_v2) |
| Parametros totales | no disponible (el fichero F32 pesa 633,8 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), autocontenido con tokenizador e hiperparametros |

## Arquitectura y entrenamiento

Se trata de un encoder transformer con cabeza de masked language modeling, heredado del modelo base `RikkaBotan/NexteraBERTv2-JaEn-base`. La model card no detalla el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni el volumen o composicion de los datos de entrenamiento; tampoco indica si hubo fases de ajuste con RLHF o DPO, algo poco habitual en un encoder de este tipo. La unica informacion cuantitativa disponible sobre el entrenamiento es la evaluacion del modelo en 2333 ejemplos de validacion sobre posiciones enmascaradas.

La innovacion tecnica destacable de este repositorio no esta en la arquitectura sino en el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero se desquantiza y ejecuta en el mismo modelo PyTorch que los pesos originales, de modo que la unica diferencia medida es la derivada de la cuantizacion.

## Capacidades

- Masked language modeling (fill-mask): prediccion de tokens enmascarados en textos en japones e ingles.
- Extraccion de representaciones y embeddings de texto, aprovechando la naturaleza de encoder.
- Procesamiento bilingue japones-ingles en la misma ventana de entrada.
- Cabeza de masked LM incluida en el propio fichero GGUF, junto con tokenizador e hiperparametros.
- No dispone de generacion autoregresiva de texto, tool calling, function calling, modo de razonamiento, vision ni audio.
- No esta documentado soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Rellenado de huecos en textos japoneses e ingleses: dado un texto con un token enmascarado, el modelo predice el token mas probable; util en correctores ortograficos, autocompletado de plantillas o generacion de ejercicios de idiomas.
- Clasificacion de texto y analisis de sentimiento: usando las representaciones del encoder como entrada a una cabeza de clasificacion ajustada, con la ventaja de procesar contenido bilingue ja-en sin cambiar de modelo.
- Busqueda semantica y recuperacion de informacion: los embeddings del encoder permiten construir indices vectoriales para documentos en japones e ingles, con un coste de almacenamiento reducido al usar Q4_K_M (112,7 MiB).
- Sistemas de puntuacion de probabilidad de tokens: el modelo puede puntuar la verosimilitud de una palabra en contexto, util para filtros de calidad, deteccion de anomalias textuales o seleccion de candidatos en pipelines de traduccion.
- Evaluacion de calidad de corpus y data cleaning: calcular la probabilidad de tokens enmascarados sobre grandes volumenes de texto para detectar fragmentos incoherentes o ruido en datasets ja-en.
- Prototipado en entornos con recursos limitados: al caber en 112,7 MiB en Q4_K_M y cargarse desde Python con el script de NexteraBERTv2.cpp, es adecuado para experimentos en portatiles o contenedores pequenos sin GPU dedicada.
- Extraccion de caracteristicas para modelos downstream: usar las representaciones del encoder como entrada a clasificadores, NER o sistemas de ranking en aplicaciones ja-en.

## Benchmarks y rendimiento

La model card proporciona una tabla de precision frente al modelo fp32, evaluada sobre 2333 ejemplos de validacion en posiciones enmascaradas. Las puntuaciones distintas de la coseno estan multiplicadas por 100.

| Tipo de fichero | MLM top-1 | Coincidencia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 65,15 | - | - |
| F32 | 65,11 | 99,96 | 1,0000 |
| F16 | 65,15 | 100,00 | 1,0000 |
| Q8_0 | 65,15 | 99,23 | 1,0000 |
| Q6_K | 65,20 | 97,26 | 0,9996 |
| Q5_K_M | 65,32 | 96,06 | 0,9995 |
| Q4_K_M | 64,64 | 93,36 | 0,9984 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de aproximadamente 633,8 MiB en F32, cabe holgadamente en cualquier GPU consumer; en Q4_K_M (112,7 MiB) el consumo es minimo. El modelo se desquantiza a PyTorch, por lo que el pico de memoria corresponde a los pesos en fp32 mas el overhead del runtime.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX, RTX) es suficiente y sobra.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual.
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding`) ni, por extension, con Ollama o TGI en tanto no reconozcan la arquitectura. La via soportada es el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que carga el GGUF y lo convierte al modelo PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros encoders en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se situa en la categoria de encoders BERT bilingues ja-en con cabeza de masked LM, pero no hay cifras publicadas que permitan contrastarlo con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-gguf | no disponible (F32: 633,8 MiB) | no disponible | MIT | GGUF | solo MLM top-1 interno (65,15 fp32) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo realiza fill-mask y extraccion de representaciones; no debe usarse para generacion de texto libre, chat ni tool calling.
- Incompatibilidad con llama.cpp: pese a usar el contenedor GGUF y los formatos de cuantizacion de ggml, la arquitectura no es reconocida por llama.cpp, por lo que no carga en `llama-server`, `llama-embedding`, Ollama ni otras herramientas basadas en llama.cpp. Requiere el script de carga especifico de NexteraBERTv2.cpp.
- Cobertura linguistica limitada a japones e ingles; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion Q4_K_M reduce la coincidencia con fp32 al 93,36 % y el MLM top-1 a 64,64, por lo que en tareas sensibles a la precision conviene usar Q8_0, F16 o F32.
- No hay informacion sobre sesgos del modelo, datos de entrenamiento ni evaluaciones de seguridad; la ausencia de documentacion sobre la composicion del dataset impide valorar riesgos de sesgo.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.
- La model card no documenta la longitud maxima de contexto ni el numero de parametros, datos relevantes para planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
