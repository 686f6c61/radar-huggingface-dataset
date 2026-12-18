# RikkaBotan/NexteraBERTv2-tiny-cola-gguf

## Resumen

NexteraBERTv2-tiny-cola-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-tiny-cola, un encoder de tipo BERT afinado para clasificacion de secuencias (pipeline text-classification) en ingles. Lo publica RikkaBotan, un investigador independiente japones, y esta pensado para tareas de clasificacion de texto, incluida la comparacion de pares de frases, ya que el ejemplo de uso del tokenizer acepta dos oraciones.

El modelo cuenta con 34.191.124 parametros (aproximadamente 34 millones), lo que lo situa en la categoria de encoders ligeros tipo tiny. Se distribuye en seis ficheros GGUF autoconstruidos que empaquetan pesos, hiperparametros, tokenizer y cabeza de clasificacion en un unico contenedor. La innovacion principal es el formato: usa el contenedor GGUF y los esquemas de cuantizacion de ggml (los mismos de llama.cpp), pero la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que requiere el cargador propio del proyecto NexteraBERTv2.cpp.

Su relevancia practica radica en que permite ejecutar un clasificador BERT de 34 millones de parametros en tan solo 28,8 MiB (cuantizacion Q4_K_M) con una perdida de precision muy pequena respecto al modelo fp32 (coincidencia del 99,20 % y coseno de 0,9856). La licencia MIT facilita su integracion en productos comerciales.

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
| Formato de pesos | GGUF (contenedor propio de NexteraBERTv2.cpp; tambien existe el modelo base en PyTorch) |

## Arquitectura y entrenamiento

NexteraBERTv2-tiny-cola es un encoder de la familia BERT con 34,19 millones de parametros, afinado para clasificacion de secuencias. El modelo base es RikkaBotan/NexteraBERTv2-tiny-cola, y esta version GGUF es una cuantizacion de ese checkpoint. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. El modelo esta orientado a ingles y a tareas de clasificacion, admitiendo entradas de una o dos frases (el ejemplo del tokenizer recibe dos oraciones, lo que sugiere soporte para tareas tipo NLI o similitud de pares).

La innovacion tecnica destacable esta en el proceso de cuantizacion: se cuantizan unicamente los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float32. Las cuantizaciones de tipo K exigen filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizer y cabeza del modelo) y se carga mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline text-classification).
- Procesamiento de pares de frases, segun el ejemplo de uso del tokenizer con dos oraciones.
- Inferencia sobre modelos cuantizados con degradacion minima respecto a fp32 (coincidencia >= 99,20 % en las cuantizaciones Q4_K_M y superiores).
- Ejecucion en entornos con recursos muy limitados gracias al tamano reducido de los ficheros (28,8 MiB en Q4_K_M).
- Carga y ejecucion mediante Python y PyTorch a traves del cargador propio de NexteraBERTv2.cpp.
- No dispone de generacion de texto, tool calling, capacidades de agente, modo de razonamiento, vision ni audio: es un encoder de clasificacion.

## Casos de uso

- Moderacion de contenido en foros o comentarios: el modelo clasifica textos cortos en ingles en una o varias categorias con un coste de memoria de decenas de megabytes, adecuado para ejecutarse en el propio servidor de aplicaciones.
- Deteccion de similitud o contradiccion entre pares de frases: el tokenizer admite dos oraciones, lo que permite tareas tipo NLI o comparacion de enunciados en sistemas de busqueda y deduplicacion.
- Clasificacion de tickets de soporte: asignar categorias o prioridades a mensajes en ingles dentro de un pipeline de atencion al cliente, con latencia baja por el tamano tiny del modelo.
- Analisis de sentimiento en resenas o redes sociales: inferencia por lotes sobre grandes volumenes de texto en CPU, gracias a las cuantizaciones de 4 y 5 bits.
- Filtrado previo en pipelines de datos para entrenamiento: etiquetar o descartar documentos en ingles antes de alimentar modelos mayores, reduciendo el coste computacional.
- Clasificacion de intenciones en asistentes conversacionales: detectar la intencion del usuario en ingles en un primer paso ligero antes de derivar a un modelo generativo.
- Despliegue en dispositivos o entornos embebidos: los ficheros de 28,8 a 38,6 MiB caben en memoria de sistemas con recursos muy restringidos donde no es viable un modelo mayor.

## Benchmarks y rendimiento

La model card publica una evaluacion de precision de las cuantizaciones frente al modelo fp32, medida sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Tipo | MCC | Coincidencia con fp32 (%) | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | fp32 | 58,92 | - | - |
| F32 | F32 | 58,92 | 100,00 | 1,0000 |
| F16 | F16 | 58,92 | 100,00 | 1,0000 |
| Q8_0 | Q8_0 | 58,37 | 99,40 | 0,9957 |
| Q6_K | Q6_K | 58,37 | 99,40 | 0,9957 |
| Q5_K_M | Q5_K_M | 60,46 | 99,40 | 0,9865 |
| Q4_K_M | Q4_K_M | 59,91 | 99,20 | 0,9856 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en todas las cuantizaciones; el fichero mas grande (F32) ocupa 133,9 MiB y el mas pequeno (Q4_K_M) 28,8 MiB.
- GPU recomendadas: cualquier GPU consumer o profesional; el modelo cabe holgadamente en tarjetas como RTX 4090, RTX 3090, A100 o H100, aunque su tamano hace que la CPU sea una opcion igualmente valida.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con memoria compartida suficiente.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI, porque esas herramientas no reconocen la arquitectura NexteraBERTv2. El unico cargador documentado es `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-cola-gguf | 34,19 M | No disponible | GGUF (cargador propio) | MIT | Clasificacion de secuencias en ingles |
| RikkaBotan/NexteraBERTv2-tiny-cola | 34,19 M | No disponible | PyTorch | MIT | Modelo base sin cuantizar |
| No disponible | - | - | - | - | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta soporte multilingue.
- Es un modelo de clasificacion, no un generador: no puede usarse para generacion de texto, razonamiento abierto ni tareas conversacionales.
- La longitud de contexto no esta documentada, lo que dificulta planificar entradas largas.
- Los ficheros GGUF no cargan en llama.cpp, Ollama, vLLM ni TGI; la integracion exige el cargador propio de NexteraBERTv2.cpp y PyTorch, lo que anade dependencias y complejidad al despliegue.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre su comportamiento en produccion.
- No se publican datos sobre sesgos, composicion del dataset de entrenamiento ni riesgo de alucinacion (este ultimo es limitado al tratarse de un clasificador).
- La licencia MIT permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base RikkaBotan/NexteraBERTv2-tiny-cola.
- El rendimiento reportado se basa en 500 ejemplos de validacion; no hay evaluacion en benchmarks publicos que permita comparar con otros clasificadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-cola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-cola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
