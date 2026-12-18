# RikkaBotan/NexteraBERTv2-JaEn-small-gguf

## Resumen

NexteraBERTv2-JaEn-small-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-JaEn-small, un modelo encoder preentrenado con cabeza de masked language modeling (MLM) para japones e ingles, desarrollado por el investigador independiente RikkaBotan. El modelo base es un encoder tipo BERT (arquitectura transformer bidireccional) orientado a tareas de comprension y representacion textual, no a generacion autoregresiva.

Esta publicacion proporciona seis ficheros GGUF autocontenidos (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que incluyen pesos, hiperparametros, tokenizador y cabeza del modelo en un unico contenedor. La particularidad tecnica es que, aunque usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura: la carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.

La relevancia practica es acotada pero clara: ofrece una via de despliegue en muy poco espacio (desde 59,9 MiB en Q4_K_M) para un encoder bilingue ja/en con perdida de precision medida y documentada, util en entornos con memoria limitada o para evaluar el pipeline de cuantizacion de esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional tipo BERT con cabeza MLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; carga via NexteraBERTv2.cpp, no compatible con llama.cpp) |

Tamanos de fichero por cuantizacion:

| Fichero | Tipo | Peso | Tamano |
|---|---|---|---:|
| NexteraBERTv2-JaEn-small-F32.gguf | F32 | sin cuantizar | 333,8 MiB |
| NexteraBERTv2-JaEn-small-F16.gguf | F16 | media precision | 170,6 MiB |
| NexteraBERTv2-JaEn-small-Q8_0.gguf | Q8_0 | 8 bits | 94,1 MiB |
| NexteraBERTv2-JaEn-small-Q6_K.gguf | Q6_K | 6 bits | 76,8 MiB |
| NexteraBERTv2-JaEn-small-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 68,1 MiB |
| NexteraBERTv2-JaEn-small-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 59,9 MiB |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer bidireccional con cabeza de masked language modeling, en la linea de BERT. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el volumen de tokens de entrenamiento, por lo que esos datos figuran como no disponibles. Tampoco se documenta si hubo fases de ajuste con RLHF o DPO, algo poco habitual en encoders de este tipo.

La innovacion destacable de esta publicacion es el pipeline de cuantizacion. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256, y las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza) y se descomprime a PyTorch para su ejecucion.

## Capacidades

- Masked language modeling (fill-mask) en japones e ingles: predice tokens enmascarados en una secuencia.
- Representaciones contextuales bidireccionales aprovechables para tareas downstream de comprension (clasificacion, extraccion, similitud) mediante fine-tuning.
- Procesamiento bilingue ja/en en un mismo modelo.
- No soporta generacion autoregresiva de texto.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito (etiquetas think) ni capacidades de agente multi-paso.
- No dispone de vision ni audio.

## Casos de uso

- Rellenado de huecos en texto japones e ingles: dado un texto con un token enmascarado, el modelo devuelve la distribucion sobre el vocabulario en esa posicion, util para autocompletado asistido o correccion de texto en editores.
- Etiquetado y clasificacion de documentos en entornos con poca memoria: las representaciones del encoder pueden alimentar un clasificador ligero para categorizar tickets, correos o resenas en japones e ingles, desplegando el fichero Q4_K_M de 59,9 MiB.
- Extraccion de informacion en pipelines de bajo recurso: el encoder sirve como base para fine-tuning de NER o extraccion de entidades en corpus bilingues, con la ventaja de que el peso en disco y en memoria es minimo.
- Busqueda semantica y similitud textual: los embeddings contextuales del encoder pueden indexarse para recuperacion de documentos en japones e ingles, aunque la model card no documenta el uso como modelo de embeddings ni el pooling recomendado.
- Evaluacion y validacion del pipeline de cuantizacion: los ficheros permiten comparar la precision de cada tipo de cuantizacion frente al modelo fp32 en un caso real (encoder bilingue) con datos medidos de top-1 y acuerdo.
- Prototipado en entornos sin GPU: al cargarse via PyTorch con pesos descomprimidos, el modelo Q4_K_M o Q6_K puede ejecutarse en CPU para pruebas de concepto de NLP bilingue ja/en.

## Benchmarks y rendimiento

La model card publica una evaluacion de precision de las cuantizaciones frente al modelo fp32, sobre 2333 ejemplos de validacion (posiciones enmascaradas). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | MLM top-1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 63,31 | - | - |
| F32 | 63,31 | 100,00 | 1,0000 |
| F16 | 63,27 | 99,96 | 1,0000 |
| Q8_0 | 63,27 | 99,06 | 0,9999 |
| Q6_K | 63,31 | 96,49 | 0,9995 |
| Q5_K_M | 62,54 | 94,81 | 0,9992 |
| Q4_K_M | 62,49 | 91,90 | 0,9981 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, el fichero en disco va de 59,9 MiB (Q4_K_M) a 333,8 MiB (F32). Al descomprimirse a PyTorch, el consumo en memoria sera mayor que el tamano del fichero GGUF.
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer, e incluso en CPU.
- Cabe en GPU consumer: si, en todas las GPU actuales, dado el reducido tamano de pesos.
- Opciones de despliegue: no es compatible con llama.cpp, `llama-server` ni `llama-embedding`. La carga se realiza con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo se situa en la categoria de encoders BERT bilingues ja/en de tamano pequeno, pero no hay cifras de parametros, contexto ni rendimiento de alternativas en la documentacion facilitada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-gguf | no disponible | no disponible | MIT | GGUF (carga via NexteraBERTv2.cpp) | Encoder MLM ja/en, cuantizaciones F32 a Q4_K_M |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo preentrenado en japones e ingles, cabe esperar sesgos propios de los corpus de entrenamiento, pero no se detallan.
- Riesgo de alucinacion: el modelo no genera texto libre, sino predicciones de token enmascarado; el riesgo se limita a predicciones incorrectas en la posicion enmascarada.
- Limitaciones de contexto o idioma: solo japones e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion habitual de conservar el aviso de copyright y la licencia.
- Caveat critico de despliegue: los ficheros GGUF no cargan en llama.cpp ni en sus servidores; requieren el loader especifico de NexteraBERTv2.cpp. No asumir compatibilidad con el ecosistema llama.cpp.
- Perdida de precision: en Q4_K_M el acuerdo con fp32 baja al 91,90% y el top-1 MLM cae de 63,31 a 62,49; para tareas sensibles a la precision conviene usar Q8_0 o F16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validacion externa ni de uso en produccion.
- No se documenta el uso del modelo como generador de embeddings ni el pooling recomendado, pese a ser un encoder.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
