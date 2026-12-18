# RikkaBotan/NexteraBERTv2-JaEn-small-jnli-gguf

## Resumen

NexteraBERTv2-JaEn-small-jnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-small-jnli, un encoder de la familia NexteraBERTv2 ajustado para clasificacion de secuencias en tareas de inferencia de lenguaje natural (JNLI) en japones e ingles. Lo desarrolla RikkaBotan, un investigador independiente japones especializado en NLP, y se publica bajo licencia CC-BY-SA-4.0.

El modelo resuelve el problema de ejecutar un encoder de clasificacion de textos en entornos con recursos limitados: los ficheros GGUF incluyen pesos, hiperparametros, tokenizer y cabeza de clasificacion en un unico contenedor, con tamanos que van de 59,5 MiB (Q4_K_M) a 333,4 MiB (F32). Es relevante porque permite desplegar un clasificador japones/ingles de forma muy ligera, aunque con una caveat importante: llama.cpp no reconoce esta arquitectura, por lo que los ficheros no cargan en `llama-server` ni en `llama-embedding` y requieren la herramienta propia NexteraBERTv2.cpp.

La informacion disponible no detalla el numero de parametros totales ni la longitud de contexto del modelo base; el repositorio ocupa 0,8 GB en total y la model card solo documenta los ficheros cuantizados, su precision y el procedimiento de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor propio cargado mediante NexteraBERTv2.cpp) |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia NexteraBERTv2 ajustado para clasificacion de secuencias (pipeline `text-classification`), orientado a la tarea JNLI (inferencia de lenguaje natural en japones). La model card no proporciona detalles sobre el numero de capas, dimensiones ocultas, tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO; toda esa informacion queda como no disponible.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: los pesos bidimensionales de las capas lineales y la matriz de embeddings se cuantizan con los formatos ggml que usa llama.cpp, mientras que las normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float de 32 bits. Las filas de los tipos K requieren multiplos de 256 pesos; el resto usa el tipo uniforme mas cercano (regla de llama.cpp). Cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizer y cabeza del modelo) y se carga descomprimiendo los pesos al modelo PyTorch original mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp.

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles (tarea JNLI: inferencia de lenguaje natural).
- Procesamiento de pares de frases (el tokenizer acepta dos sentencias o una sola).
- Ejecucion en CPU o GPU con pesos cuantizados de 4 a 8 bits.
- Carga autocontenida: el fichero GGUF incluye tokenizer y cabeza de clasificacion.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificacion, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de pares de frases en japones para sistemas de inferencia de lenguaje natural: el modelo evalua si una frase implica, contradice o es neutral respecto a otra, tarea para la que fue ajustado en JNLI.
- Filtrado de contenido en aplicaciones japonesas: al ser un encoder ligero (59,5 MiB en Q4_K_M), puede clasificar textos en tiempo real en servidores modestos o incluso en dispositivos.
- Moderacion y triaje de tickets en ingles y japones: permite etiquetar automaticamente la relacion entre mensajes de usuario y respuestas de referencia.
- Pipelines de busqueda semantica ligera: el encoder produce representaciones utiles para comparar frases en ambos idiomas sin necesidad de GPU dedicada.
- Evaluacion de calidad de traduccion o parafraseo: comparar una frase original y su traduccion mediante la cabeza de clasificacion.
- Prototipado e investigacion en NLP japones: el formato GGUF con precisiones desde F32 hasta Q4_K_M permite medir el impacto de la cuantizacion en la precision de clasificacion (acuerdo con fp32 entre 99,40 % y 100,00 %).

## Benchmarks y rendimiento

La model card publica una tabla de precision de la cuantizacion frente al modelo fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| PyTorch fp32 | - | - | - |
| F32 | 100,00 | 1,0000 | 333,4 MiB |
| F16 | 100,00 | 1,0000 | 170,3 MiB |
| Q8_0 | 99,40 | 1,0000 | 93,8 MiB |
| Q6_K | 99,80 | 0,9998 | 76,5 MiB |
| Q5_K_M | 99,80 | 0,9995 | 67,8 MiB |
| Q4_K_M | 99,60 | 0,9986 | 59,5 MiB |

No se han publicado resultados de benchmarks de la tarea JNLI (por ejemplo, precision o F1) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el fichero mas grande (F32) pesa 333,4 MiB y el Q4_K_M solo 59,5 MiB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU y en GPUs de gama baja.
- Cabe en consumer GPU: si, en todas las GPU actuales e incluso en Raspberry Pi o dispositivos embebidos.
- Opciones de despliegue: no funciona en `llama-server` ni `llama-embedding` (llama.cpp no reconoce la arquitectura). La carga se realiza mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Por categoria (encoder de clasificacion japones/ingles de tamano pequeno), alternativas habituales serian modelos BERT multilingues o encoders japoneses, pero no hay datos de parametros, contexto ni rendimiento en la informacion disponible para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La arquitectura no es compatible con llama.cpp estandar: los ficheros GGUF no cargan en `llama-server` ni `llama-embedding`; requieren NexteraBERTv2.cpp y su script de carga en Python.
- Es un encoder de clasificacion, no un modelo generativo: no sirve para chat, generacion de texto, codigo ni agentes.
- Solo soporta japones e ingles; no hay datos sobre otros idiomas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (limitado por ser clasificacion), numero de parametros ni longitud de contexto.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obligacion de compartir derivados bajo la misma licencia (share-alike); conviene revisar los terminos antes de integrarlo en productos propietarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion muy reciente y sin validacion externa conocida.
- La evaluacion de cuantizacion se limita a 500 ejemplos de validacion; el rendimiento en produccion sobre datos reales no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
