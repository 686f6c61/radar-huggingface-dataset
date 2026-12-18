# RikkaBotan/NexteraBERTv2-base-sst2-gguf

## Resumen

NexteraBERTv2-base-sst2-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-base-sst2, un modelo encoder de clasificacion de secuencias afinado sobre SST-2 (analisis de sentimiento en ingles) por el investigador independiente japones RikkaBotan. El modelo cuenta con 128.751.832 parametros y esta derivado de la arquitectura NexteraBERTv2, una familia de encoders disenada por el mismo autor.

El repositorio ofrece seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con la herramienta propia NexteraBERTv2.cpp. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. La relevancia practica radica en que permite ejecutar el modelo con huella de memoria muy reducida (desde 90,6 MiB en Q4_K_M) manteniendo una precision practicamente identica a la del modelo fp32 original.

Es importante senalar que estos GGUF no son compatibles con llama.cpp: la arquitectura NexteraBERTv2 no esta soportada por `llama-server` ni `llama-embedding`, por lo que deben cargarse mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que deserializa los pesos a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), clasificacion de secuencias |
| Parametros totales | 128.751.832 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); modelo base en formato PyTorch/safetensors no confirmado |

Detalle de los archivos GGUF disponibles:

| Archivo | Tipo | Peso | Tamano |
|---|---|---|---:|
| `NexteraBERTv2-base-sst2-F32.gguf` | F32 | Sin cuantizar | 494,6 MiB |
| `NexteraBERTv2-base-sst2-F16.gguf` | F16 | Media precision | 250,1 MiB |
| `NexteraBERTv2-base-sst2-Q8_0.gguf` | Q8_0 | 8 bits | 135,4 MiB |
| `NexteraBERTv2-base-sst2-Q6_K.gguf` | Q6_K | 6 bits | 111,9 MiB |
| `NexteraBERTv2-base-sst2-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 101,0 MiB |
| `NexteraBERTv2-base-sst2-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 90,6 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT (familia NexteraBERTv2) con 128.751.832 parametros, afinado para clasificacion de secuencias sobre el dataset SST-2 (Stanford Sentiment Treebank, analisis de sentimiento binario en ingles). No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni el numero de tokens de preentrenamiento en la informacion proporcionada.

El proceso de cuantizacion emplea los formatos ggml de llama.cpp: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. La evaluacion de la cuantizacion se realizo deserializando cada archivo GGUF y ejecutandolo en el mismo modelo PyTorch que los pesos originales, de modo que la unica variable es la cuantizacion.

## Capacidades

- Clasificacion de texto binaria (analisis de sentimiento) en ingles, tarea para la que fue afinado sobre SST-2.
- Clasificacion de pares de frases: el tokenizador admite dos entradas ("first sentence", "second sentence"), lo que permite tareas de inferencia textual tipo NLI o similitud.
- Salida de logits directamente desde la cabeza de clasificacion incluida en el archivo GGUF.
- Ejecucion autocontenida: cada archivo GGUF incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion.
- No dispone de generacion de texto, razonamiento generativo, tool calling, capacidades de agente ni vision: es un encoder de clasificacion, no un modelo generativo.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas como positivas o negativas en ingles con una precision reportada del 95,80 % en el conjunto de validacion; la variante Q4_K_M (90,6 MiB) es adecuada para entornos con memoria muy restringida.
- Moderacion de contenido basica: clasificacion binaria de comentarios o mensajes en ingles para filtrar polaridad negativa en foros o secciones de comentarios.
- Analisis de encuestas y redes sociales: procesamiento por lotes de miles de textos cortos en ingles para obtener la polaridad de sentimiento, con coste de inferencia minimo gracias al tamano reducido del modelo.
- Clasificacion de pares de frases: la firma del tokenizador admite dos frases, lo que permite su uso en tareas de inferencia textual o deteccion de contradiccion en ingles.
- Integracion en pipelines de NLP ligeros: al pesar entre 90,6 MiB y 135,4 MiB en cuantizaciones de 4 a 8 bits, puede desplegarse en contenedores pequenos o en CPU sin GPU dedicada.
- Prototipado e investigacion de cuantizacion: el repositorio documenta la precision frente a fp32 por cada tipo de cuantizacion, lo que lo convierte en una referencia practica para estudiar el impacto de Q4_K_M, Q5_K_M, Q6_K y Q8_0 en tareas de clasificacion.

## Benchmarks y rendimiento

Precision de cada variante frente al modelo fp32 original, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para el encoder). Las puntuaciones distintas de la coseno estan multiplicadas por 100.

| Archivo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 95,80 | - | - |
| F32 | 95,80 | 100,00 | 1,0000 |
| F16 | 95,80 | 100,00 | 1,0000 |
| Q8_0 | 95,80 | 100,00 | 1,0000 |
| Q6_K | 95,80 | 100,00 | 1,0000 |
| Q5_K_M | 95,80 | 100,00 | 0,9999 |
| Q4_K_M | 95,40 | 99,60 | 0,9994 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, lo cual es coherente con la naturaleza de encoder de clasificacion del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 90,6 MiB (Q4_K_M) y 494,6 MiB (F32) solo para los pesos; el overhead de runtime de PyTorch anade una cantidad no especificada en la documentacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por capacidad de memoria; el modelo cabe holgadamente en GPUs de gama baja y tambien en CPU.
- Cabe en cualquier GPU consumer: si, desde GPUs de gama baja con pocos GB de VRAM hasta RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para este modelo.
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding`), vLLM, TGI ni Ollama, ya que estas herramientas no reconocen la arquitectura NexteraBERTv2. El unico metodo documentado es el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que deserializa los pesos GGUF a un modelo PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un modelo de 128,7 M de parametros, la inferencia en CPU o GPU consumer debe ser del orden de milisegundos por ejemplo, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de encoders BERT de tamano base (~110-130 M de parametros) afinados para clasificacion, donde los referentes habituales son BERT-base y DistilBERT; sin embargo, no hay cifras publicadas en esta ficha para comparar directamente.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-base-sst2-gguf | 128,75 M | No disponible | Clasificacion de sentimiento (SST-2) | MIT | GGUF en HF; carga via NexteraBERTv2.cpp |
| BERT-base (referencia) | ~110 M | 512 tokens (estandar, no confirmado para este modelo) | Clasificacion/generacion de representaciones | Apache 2.0 | Amplia, soporte en llama.cpp y librerias |
| DistilBERT (referencia) | ~66 M | 512 tokens (estandar, no confirmado) | Clasificacion | Apache 2.0 | Amplia, soporte en multiples runtimes |

Los datos de los modelos de referencia son caracteristicas generales de la familia y no resultados medidos contra este modelo concreto; no se dispone de comparativa de rendimiento publicada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificacion de sentimiento binaria en ingles; no es un modelo generativo y no debe usarse para tareas de generacion, razonamiento o codigo.
- Soporte unicamente en ingles: el rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios distintos al de SST-2 (resenas de pelicula); no hay datos de generalizacion fuera de dominio.
- La cuantizacion Q4_K_M reduce la precision del 95,80 % al 95,40 % y la concordancia con fp32 al 99,60 %, por lo que en aplicaciones sensibles a la precision conviene usar Q8_0, Q6_K, Q5_K_M, F16 o F32, que mantienen el 95,80 %.
- Restriccion de licencia: MIT, permisiva para uso comercial, con la obligacion habitual de conservar el aviso de copyright.
- Caveat critico de despliegue: los archivos GGUF no cargan en llama.cpp ni en las herramientas derivadas (llama-server, llama-embedding, Ollama, vLLM, TGI); solo funcionan con el cargador PyTorch de NexteraBERTv2.cpp, lo que limita la portabilidad respecto a GGUF estandar.
- La longitud de contexto del modelo no esta documentada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- La fecha de creacion del repositorio indicada en los metadatos es 2026-12-18, lo que debe tenerse en cuenta al evaluar la madurez del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-sst2-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-sst2
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil X (Twitter) del autor: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
