# RikkaBotan/NexteraBERTv2-tiny-mrpc-gguf

## Resumen

NexteraBERTv2-tiny-mrpc-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-tiny-mrpc, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline text-classification). Lo publica RikkaBotan, investigador independiente japones, y el modelo base deriva de una tarea de clasificacion de pares de frases del estilo MRPC (Microsoft Research Paraphrase Corpus), lo que sugiere un uso principal de deteccion de parafrasis o similitud textual en ingles.

El modelo cuenta con 34.191.124 parametros en pesos completos y se distribuye en seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) con cuantizaciones desde F32 hasta Q4_K_M, ocupando entre 133,9 MiB y 28,8 MiB. La relevancia practica es que permite ejecutar un encoder de clasificacion en entornos con recursos muy limitados, aunque con una advertencia importante: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`.

El modelo esta pensado para inferencia en PyTorch tras descomprimir los pesos mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp. Su licencia MIT y su tamano reducido lo hacen adecuado para prototipos, clasificacion ligera y despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 34.191.124 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); carga via NexteraBERTv2.cpp, no compatible con llama.cpp |

## Arquitectura y entrenamiento

NexteraBERTv2-tiny-mrpc es un encoder transformer de la familia NexteraBERTv2, afinado para clasificacion de secuencias. El pipeline declarado es `text-classification` y la tarea de referencia (MRPC) corresponde a clasificacion de pares de frases para determinar si son parafrasis. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no detalla el procedimiento de ajuste fino mas alla de indicar que es un modelo afinado de clasificacion de secuencias.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizador y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias en ingles (pipeline text-classification), orientada a tareas de pares de frases como deteccion de parafrasis.
- Inferencia sobre pares de frases o frases individuales, segun el tokenizador del modelo base.
- Ejecucion en CPU o GPU mediante PyTorch tras descomprimir los pesos GGUF con el script de NexteraBERTv2.cpp.
- No es un modelo generativo: no produce texto libre, no razona de forma multi-paso y no soporta tool calling ni function calling.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Deteccion de parafrasis en ingles: el modelo clasifica pares de frases para determinar si expresan la misma idea, aprovechando su ajuste sobre la tarea MRPC. Es adecuado por su tamano reducido y su F1 cercano al 93 % en validacion.
- Deduplicacion de contenidos: en pipelines de ingestion de datos (noticias, foros, tickets), el modelo puede comparar pares de textos y marcar duplicados semanticos antes de almacenarlos.
- Filtrado de preguntas frecuentes: en un sistema de soporte, se comparan las consultas entrantes con una base de FAQ para enrutarlas a la respuesta existente mas similar.
- Clasificacion ligera en el borde: con ficheros de 28,8 MiB (Q4_K_M) y 34 M de parametros, puede ejecutarse en dispositivos con poca memoria o en CPU sin GPU dedicada.
- Validacion de calidad de traducciones o reescrituras: comparar la frase original con su version reescrita para detectar si se ha preservado el significado.
- Prototipado rapido de tareas de clasificacion binaria de texto: al ser un encoder pequeno con licencia MIT, sirve como linea base antes de invertir en modelos mayores.
- Moderacion de similitud entre titulares o resumenes: comparar titulares con resumenes para detectar coincidencia semantica en sistemas de recomendacion de noticias.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo en fp32, evaluadas sobre 408 ejemplos de validacion (posiciones enmascaradas para un encoder). No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

| Fichero | Tipo | F1 | Concordancia con fp32 (%) | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | fp32 | 92,98 | - | - |
| F32 | F32 | 92,98 | 100,00 | 1,0000 |
| F16 | F16 | 92,98 | 100,00 | 1,0000 |
| Q8_0 | Q8_0 | 92,98 | 100,00 | 1,0000 |
| Q6_K | Q6_K | 92,98 | 100,00 | 1,0000 |
| Q5_K_M | Q5_K_M | 93,71 | 99,02 | 0,9779 |
| Q4_K_M | Q4_K_M | 92,44 | 98,77 | 0,9741 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en todas las cuantizaciones; el fichero Q4_K_M ocupa 28,8 MiB y el F32 133,9 MiB, a lo que se suma el overhead de PyTorch y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no necesita GPU dedicada.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: carga mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch. No es compatible con llama.cpp, `llama-server`, `llama-embedding`, vLLM, TGI ni Ollama, ya que estas herramientas no reconocen la arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo es un encoder de 34 M de parametros afinado para clasificacion de pares de frases en ingles, categoria en la que habitualmente se emplean modelos como MiniLM, DistilBERT o DeBERTa-v3-small, pero no se han aportado metricas que permitan una comparacion directa.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Es un modelo de clasificacion, no generativo: no puede usarse para generacion de texto, razonamiento abierto ni tareas de agentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en pares de frases fuera de la distribucion de entrenamiento.
- Los ficheros GGUF no cargan en llama.cpp ni en herramientas derivadas; es necesario usar el script de NexteraBERTv2.cpp para descomprimir los pesos a PyTorch.
- La cuantizacion Q4_K_M reduce ligeramente la concordancia con fp32 (98,77 %) y el coseno (0,9741); para maxima fidelidad conviene usar F32, F16, Q8_0 o Q6_K, que mantienen F1 identico al modelo original.
- La licencia MIT permite uso comercial, pero el modelo base y sus datos de entrenamiento no estan documentados en la informacion disponible, por lo que conviene revisar el repositorio original antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se dispone de informacion sobre sesgos conocidos ni sobre la longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mrpc-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mrpc
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
