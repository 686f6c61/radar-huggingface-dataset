# RikkaBotan/NexteraBERTv2-JaEn-base-jsnli-gguf

## Resumen

NexteraBERTv2-JaEn-base-jsnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-base-jsnli, un encoder transformer ajustado para clasificacion de secuencias (text-classification) en japones e ingles. Lo publica RikkaBotan, un investigador independiente japones, y esta pensado para tareas de inferencia de similitud de frases (JSNLI) y clasificacion de pares de textos.

La relevancia de esta publicacion no esta tanto en el modelo base como en el formato: los ficheros GGUF incluyen pesos, hiperparametros, tokenizer y cabeza de clasificacion en un unico contenedor y se ejecutan en CPU mediante el runtime C++ propio del autor (NexteraBERTv2.cpp), sin necesidad de PyTorch. Sin embargo, no son compatibles con llama.cpp: la arquitectura no es conocida por `llama-server` ni `llama-embedding`.

El repositorio ocupa 1.6 GB y ofrece seis niveles de cuantizacion, desde F32 sin cuantizar (633.5 MiB) hasta Q4_K_M (112.4 MiB), con una perdida de precision frente al modelo fp32 de apenas 1.3 puntos en el caso mas agresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (el tamano del checkpoint F32 es de 633.5 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con formatos de cuantizacion ggml) |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia NexteraBERTv2 especializado en clasificacion de secuencias, ajustado sobre el dataset JSNLI (inferencia de lenguaje natural en japones) y con soporte bilingue japones-ingles. La arquitectura concreta del backbone (numero de capas, dimension oculta, cabezas de atencion) no se detalla en la informacion disponible; solo se indica que es un encoder y que el modelo ha sido ajustado para tareas de classification.

La cuantizacion se aplica unicamente a los pesos bidimensionales de las capas lineales y a la matriz de embeddings. Las normas, kernels de convolucion, sesgos y otros tensores pequenos se mantienen en float32. Para los tipos K (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se sigue la regla de llama.cpp: las filas deben ser multiplos de 256 pesos y, en caso contrario, se usa el tipo uniforme mas cercano. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Clasificacion de pares de frases (sequence classification) en japones e ingles.
- Inferencia de relacion textual (JSNLI: entailment, contradiction, neutral).
- Similitud semantica entre oraciones.
- Inferencia en CPU sin dependencias de PyTorch mediante el runtime C++.
- Carga directa de pesos, tokenizer, hiperparametros y cabeza en un unico fichero GGUF.
- Ejecucion con kernel int8 para todos los tipos cuantizados.
- Carga alternativa en PyTorch mediante desquantizacion.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Clasificacion de pares de frases en produccion: para sistemas de deteccion de duplicados o relacion entre consultas de usuarios en japones e ingles, usando los ficheros Q4_K_M o Q5_K_M con el runtime C++ y sin GPU.
- Busqueda semantica en corpus japones: integrar el modelo como componente de extraccion de similitud para ordenar resultados de un motor de busqueda en CPU.
- Filtrado de datos en pipelines de NLP: clasificar pares (premisa, hipotesis) en datasets de entrenamiento o validacion de modelos mas grandes, aprovechando que el modelo es ligero (112 MiB en Q4_K_M).
- Servicio de inferencia en entornos sin GPU: desplegar el modelo en contenedores CPU con el binding de Python de NexteraBERTv2.cpp para tareas de clasificacion de baja latencia.
- Moderacion y triaje de contenido textual: usar el modelo para clasificar relaciones entre mensajes en sistemas de atencion al cliente o foros bilingues.
- Prototipado de investigacion: cuantizar y evaluar el modelo en local sobre un portatil con CPU, gracias a que todos los tipos cuantizados corren a la misma velocidad con el kernel int8.
- Validacion comparativa de cuantizaciones: comparar precision de F32 frente a Q4_K_M con la metrica de acuerdo y coseno proporcionada por el autor.

## Benchmarks y rendimiento

Tabla de precision frente al modelo fp32 original (cada fichero desquantizado y ejecutado en el mismo modelo PyTorch; puntuaciones multiplicadas por 100; 500 ejemplos de validacion):

| Tipo | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100.00 | 1.0000 |
| F16 | 100.00 | 1.0000 |
| Q8_0 | 99.80 | 1.0000 |
| Q6_K | 100.00 | 0.9998 |
| Q5_K_M | 99.40 | 0.9994 |
| Q4_K_M | 99.00 | 0.9984 |

En cuanto a velocidad: con el runtime C++ (Core Ultra 7 265K, 18 hilos) Q4_K_M es 2.3x a 5.0x mas rapido que el modelo PyTorch fp32 para una secuencia, y 2.0x a 3.5x para un batch de 8. Todos los tipos cuantizados comparten el kernel int8, por lo que la velocidad es practicamente identica y el tipo solo afecta al tamano y a la precision.

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JSNLI accuracy, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 (el modelo se ejecuta en CPU con el runtime C++; los ficheros van de 112.4 MiB en Q4_K_M a 633.5 MiB en F32).
- GPU: no requiere GPU. El autor no documenta version CUDA u opciones de aceleracion por GPU.
- Cabe en cualquier equipo de consumo: incluso en un portatil sin GPU dedicada; el fichero Q4_K_M es de 112.4 MiB.
- Opciones de despliegue: CLI `nexterabertv2-cli`, binding de Python `nexterabertv2_cpp` y el script `python/nexterabert_v2_gguf.py` para cargar en PyTorch. No compatible con llama.cpp, `llama-server` ni `llama-embedding`.
- Latencia y throughput: no disponibles como cifras absolutas; el unico dato publico es la comparativa 2.3x-5.0x (una secuencia) y 2.0x-3.5x (batch de 8) frente a PyTorch fp32 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jsnli-gguf (este) | no disponible | no disponible | GGUF | cc-by-sa-4.0 | Hugging Face |
| RikkaBotan/NexteraBERTv2-JaEn-base-jsnli | no disponible | no disponible | no disponible | cc-by-sa-4.0 | Hugging Face (modelo base) |
| Modelos de la familia NexteraBERTv2 (otros tamanos y ajustes) | no disponible | no disponible | no disponible | no disponible | Repositorio RikkaBotan |
| Encoders BERT bilingue ja-en comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a alternativas en la misma tarea.

## Limitaciones y advertencias

- Modelo de clasificacion de secuencias: no es un modelo generativo y no produce texto libre.
- Solo soporta japones e ingles; el rendimiento en otros idiomas no esta documentado.
- No funcionan en llama.cpp pese al formato GGUF: los ficheros no se cargan en herramientas como `llama-server` o `llama-embedding`.
- La informacion sobre arquitectura (numero de capas, dimensiones, contexto maximo) no esta publicada en la informacion disponible.
- La cuantizacion Q4_K_M introduce una diferencia de 1.3 puntos de acuerdo frente al modelo fp32 y un coseno de 0.9984, por lo que en tareas sensibles conviene evaluar el impacto.
- Licencia cc-by-sa-4.0: permite uso comercial y modificaciones bajo atribucion y share-alike de la obra derivada. Cualquier peso reentrenado o redistribuido debe conservar la misma licencia.
- Riesgo de alucinacion no aplica del mismo modo que en modelos generativos, pero el modelo puede producir clasificaciones erroneas en pares fuera de dominio o en textos con ruido.
- No se ofrece soporte oficial ni documentacion de rendimiento en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsnli
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X (Twitter) del autor: https://twitter.com/peony__snow
