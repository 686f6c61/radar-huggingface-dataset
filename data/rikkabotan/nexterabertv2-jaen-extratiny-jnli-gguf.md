# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli, un encoder de arquitectura NexteraBERTv2 (basada en transformer bidireccional tipo BERT) ajustado para clasificacion de secuencias (sequence classification) con la tarea JNLI, un corpus de inferencia en lenguaje natural en japones. Lo publica RikkaBotan, investigador independiente japones especializado en NLP, y el proceso de cuantizacion lo realiza la herramienta NexteraBERTv2.cpp del mismo autor.

El modelo original es un encoder "extratiny" enmarcado como multilingue japones-ingles, lo que lo hace adecuado para tareas ligeras de clasificacion de pares de frases (NLI, similitud textual, scoring de inferencia) en CPU. La relevancia de esta publicacion radica en su empaquetado: cada archivo GGUF incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico contenedor, con variantes desde F32 (126 MiB) hasta Q4_K_M (24,4 MiB).

Es importante senalar que estos GGUF no usan el cargador de llama.cpp: la arquitectura NexteraBERTv2 no esta soportada por `llama-server` ni `llama-embedding`. Se ejecutan mediante el runtime en C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin necesidad de PyTorch, y los tipos cuantizados utilizan un kernel int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (NexteraBERTv2) para clasificacion de secuencias |
| Parametros totales | No disponible (variante "extratiny"; peso F32 de 126 MiB, aproximadamente 33M parametros en fp32, dato no confirmado por el autor) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (los K-quant con filas de 256 pesos; solo se cuantizan pesos 2D de capas lineales y matriz de embeddings; norms, convoluciones, biases y tensores pequenos permanecen en F32) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (un archivo autocontenido con pesos, hiperparametros, tokenizador y cabeza) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de tipo BERT perteneciente a la familia NexteraBERTv2 del autor. Se trata de la variante "extratiny", la mas pequena de la familia, ajustada sobre la tarea JNLI (Japanese Natural Language Inference). La model card del modelo base no esta incluida en la informacion disponible, por lo que no hay datos sobre numero de capas, dimension oculta, numero de cabezas, numero de tokens de entrenamiento, composicion del corpus ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se detallan innovaciones como atencion lineal o decodificacion especulativa.

La innovacion tecnica relevante de esta publicacion es el proceso de cuantizacion mediante NexteraBERTv2.cpp: los pesos bidimensionales se cuantizan con formatos de ggml (los mismos que usa llama.cpp) mientras que los tensores pequenos se mantienen en F32. Cada archivo GGUF es autocontenido y ejecutable en CPU con un kernel int8 compartido por todos los tipos cuantizados. Se conserva la precision casi identica al modelo fp32: Q8_0 llega al 100,00 por ciento de concordancia y coseno 1,0000; Q4_K_M alcanza 98,80 por ciento de concordancia y coseno 0,9962 (500 ejemplos de validacion).

## Capacidades

- Clasificacion de secuencias y de pares de frases: el modelo devuelve logits para tareas de inferencia en lenguaje natural (NLI), similitud textual y scoring por pares.
- Soporte de inferencia tanto de una frase como de dos frases (el metodo `logits` acepta una o dos cadenas; si se omite la segunda, se procesa solo la primera).
- Multilingue limitado a japones e ingles.
- Inferencia en CPU con runtime C++ ligero (nexterabertv2-cli o binding de Python), sin dependencia de PyTorch.
- Precision de cuantizacion documentada por el autor para cada tipo (F16/F32/Q8_0 sin perdida apreciable, Q4_K_M con perdida minima).
- No se documentan capacidades de generacion de texto, razonamiento generativo, tool calling, agentes, vision ni audio; es un modelo exclusivamente de clasificacion.

## Casos de uso

- Clasificacion de inferencia japones en sistemas de validacion de respuestas: usar los logits para determinar si una afirmacion se sigue, contradice o es neutral respecto a otra en aplicaciones de QA sobre documentos en japones.
- Scoring de similitud textual en busqueda semantica ligera: comparar consulta y documento en pares para reordenar resultados en entornos sin GPU.
- Filtrado de contenido en plataformas en japones e ingles: clasificar pares (afirmacion, contenido) para detectar incoherencias o contradicciones antes de publicar.
- Modulo de verificacion en pipelines de datos multilingues: validar pares de frases en tareas de extraccion de hechos en japon y ingles con costo computacional minimo (24,4 MiB en Q4_K_M).
- Deteccion de duplicados y textos parafraseados: aplicar Inferencia en Lenguaje Natural (NLI) para detectar equivalencia o contradiccion entre registros en japones.
- Clasificacion embebida en aplicaciones de escritorio o dispositivos consumer: al ejecutarse en CPU con el kernel int8 de NexteraBERTv2.cpp, puede integrarse en herramientas sin GPU con latencia baja para una secuencia.
- Evaluacion de respuestas de modelos generativos: compare respuestas candidatas con la referencia mediante logits de inferencia para puntuar consistencia en japones (por ejemplo, en validacion de datasets).
- Procesamiento por lotes en servidores sin GPU: el modelo original permite clasificar lotes enteros (hasta un batch de 8 segun la medicion del autor) con una velocidad 2,3 a 5,0 veces superior a PyTorch fp32 en un Core Ultra 7 265K con 18 hilos.

## Benchmarks y rendimiento

Resultados de precision frente al modelo fp32 original (500 ejemplos de validacion, con posiciones enmascaradas para un encoder); los valores distintos del coseno estan multiplicados por 100:

| Tipo de archivo | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 99,80 | 0,9997 |
| Q5_K_M | 99,60 | 0,9995 |
| Q4_K_M | 98,80 | 0,9962 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JNLI accuracy oficial, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; todos los tipos estan disenados para ejecucion en CPU. En tamano de pesos: F32 126,0 MiB; F16 66,2 MiB; Q8_0 38,2 MiB; Q6_K 31,4 MiB; Q5_K_M 27,8 MiB; Q4_K_M 24,4 MiB.
- GPU recomendadas: no disponible (el runtime de NexteraBERTv2.cpp es de CPU; la model card no menciona soporte de GPU).
- GPU consumer: no aplica, aunque el modelo cabe en cualquier equipo por su reducido tamano (<130 MiB).
- Opciones de despliegue: runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli`) o su binding de Python (`nexterabertv2_cpp.NexteraBERTv2`); tambien `python/nexterabert_v2_gguf.py` para cargar los pesos dequantizados en el modelo PyTorch. No es compatible con vLLM, llama.cpp, Ollama, TGI ni llama-server.
- Latencia y throughput: segun el autor, en un Core Ultra 7 265K (18 hilos) con una secuencia, el Q4_K_M en el runtime C++ es 2,3 a 5,0 veces mas rapido que el modelo PyTorch fp32 (2,0 a 3,5 veces con un batch de 8). Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8; el tipo solo cambia tamano y precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jnli-gguf (este) | No disponible (F32 126 MiB) | No disponible | CC-BY-SA-4.0 | GGUF autocontenido (runtime propio) | Publicado |
| NexteraBERTv2-JaEn-extratiny-jnli (base) | No disponible | No disponible | CC-BY-SA-4.0 | pesos PyTorch (no detallado) | Publicado |
| Modelos de NLI similares en ja/en | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de clasificacion, no de generacion: no produce texto ni respuestas conversacionales; solo logits para la tarea.
- Los archivos GGUF no son compatibles con llama.cpp, llama-server ni llama-embedding; requieren el runtime propio de NexteraBERTv2.cpp. Cargarlos en el flujo habitual de llama.cpp fallara.
- Precision reducida en cuantizaciones bajas: Q4_K_M presenta 98,80 de concordancia con fp32 (1,2 puntos de diferencia) y coseno 0,9962; Q8_0 no muestra diferencia.
- Idiomas limitados a japones e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- No hay datos de sesgos, alucinacion, dominio de entrenamiento ni evaluacion externa; al ser una cuantizacion del base, hereda las limitaciones de este sin que se hayan documentado.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir derivados bajo la misma licencia (copyleft), lo que puede ser restrictivo en productos propietarios.
- La model card no indica longitud de contexto, numero de capas ni detalles del entrenamiento del modelo base, lo que limita la evaluacion tecnica precisa.
- El autor no publica resultados de benchmarks estandar, solo la comparativa de precision frente a fp32, por lo que la calidad de la tarea JNLI no es verificable con datos independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
