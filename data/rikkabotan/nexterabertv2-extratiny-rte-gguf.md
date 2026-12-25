# RikkaBotan/NexteraBERTv2-extratiny-rte-gguf

## Resumen

NexteraBERTv2-extratiny-rte-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-extratiny-rte, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (tarea RTE, inferencia textual en ingles) y publicado por el investigador independiente RikkaBotan. El modelo cuenta con 19.558.420 parametros (unos 19,6 millones) y esta orientado a la clasificacion binaria de pares de frases, un caso de uso clasico de NLI (Natural Language Inference).

Su relevancia practica reside en la combinacion de tamano minimo (el repositorio completo ocupa 0,2 GB y el fichero Q4_K_M pesa 15,5 MiB) con un runtime C++ propio, NexteraBERTv2.cpp, que ejecuta la inferencia en CPU con kernel int8 sin necesidad de PyTorch. Aunque los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`; deben ejecutarse con `nexterabertv2-cli` o su binding de Python.

El modelo esta publicado bajo licencia MIT y solo soporta ingles. Es una pieza especializada para pipelines de clasificacion de texto en entornos con recursos muy limitados, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 19.558.420 (aprox. 19,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml; runtime propio NexteraBERTv2.cpp) |

Detalle de ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---:|---:|
| NexteraBERTv2-extratiny-rte-F32.gguf | F32 | sin cuantizar | 78,0 MiB |
| NexteraBERTv2-extratiny-rte-F16.gguf | F16 | media precision | 40,9 MiB |
| NexteraBERTv2-extratiny-rte-Q8_0.gguf | Q8_0 | 8 bits | 23,6 MiB |
| NexteraBERTv2-extratiny-rte-Q6_K.gguf | Q6_K | 6 bits | 19,5 MiB |
| NexteraBERTv2-extratiny-rte-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 17,4 MiB |
| NexteraBERTv2-extratiny-rte-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 15,5 MiB |

Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas multiplo de 256 pesos; en el resto se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Arquitectura y entrenamiento

NexteraBERTv2 es una familia de encoders inspirada en BERT, y esta variante "extratiny" es la de menor tamano de la familia. El modelo base RikkaBotan/NexteraBERTv2-extratiny-rte es un modelo afinado para clasificacion de secuencias, tal y como indica la model card. La informacion disponible no detalla el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni la longitud maxima de secuencia, por lo que esos datos figuran como no disponibles.

Respecto a los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), no hay informacion publicada en la model card. Si se documenta el proceso de cuantizacion: los ficheros GGUF se generaron con NexteraBERTv2.cpp, y cada fichero es autocontenido (incluye pesos, hiperparametros, tokenizer y la cabeza del modelo). La validacion de la cuantizacion se realizo des-cuantizando cada fichero y ejecutandolo en el modelo PyTorch original con 277 ejemplos de validacion (posiciones enmascaradas para un encoder). El runtime C++ ademas cuantiza las activaciones de los tipos cuantizados a 8 bits.

## Capacidades

- Clasificacion de texto en ingles: inferencia textual sobre pares de frases (tarea RTE), con logits de salida para dos clases.
- Inferencia textual (NLI): el API `model.logits("first sentence", "second sentence")` admite una o dos frases, coherente con el formato de tarea RTE.
- Ejecucion en CPU sin PyTorch: el runtime C++ `nexterabertv2-cli` y el binding de Python no requieren PyTorch, y los tipos cuantizados usan un kernel int8.
- Ficheros autocontenidos en GGUF: pesos, hiperparametros, tokenizer y cabeza de clasificacion en un solo fichero.
- No soporta generacion de texto ni tool calling: es un encoder de clasificacion, no un modelo autoregresivo.
- No se documentan capacidades multilingues fuera del ingles, ni modo pensamiento (thinking), vision o audio.

## Casos de uso

- Filtrado de calidad de datasets en pipelines de NLP: clasificar pares de frases como pertenecientes o no a una relacion de inferencia para depurar corpus de entrenamiento, aprovechando los 15,5 MiB del fichero Q4_K_M y su bajo coste de CPU.
- Clasificacion de texto en entornos sin GPU: desplegar en servidores CPU o dispositivos embebidos donde la latencia importa menos que el coste; el runtime C++ con kernel int8 reduce el consumo y evita dependencias de PyTorch.
- Evaluacion rapida de modelos en investigacion: reproducir resultados de la familia NexteraBERTv2 y comparar cuantizaciones (de Q8_0 a Q4_K_M) con una precision verificada de 72,56 a 73,29 puntos sobre 277 ejemplos.
- Servicio de moderacion o enrutamiento basado en relevancia: clasificar en tiempo real pares (consulta, candidato) en aplicaciones de busqueda o soporte, usando los logits de la cabeza de clasificacion.
- Aplicaciones en tiempo real con presupuesto de memoria minimo: integrar la inferencia en procesos ligeros mediante el binding de Python o el binario `nexterabertv2-cli`, con un fichero que ocupa 0,2 GB en el repositorio y 15,5 MiB en la variante de 4 bits.
- Prototipado de clasificadores de secuencias por pares en ingles: usar el modelo como base para pipelines de NLI o clasificacion binaria, cargando el GGUF en el modelo PyTorch equivalente mediante `python/nexterabert_v2_gguf.py` para depuracion.

## Benchmarks y rendimiento

Los benchmarks de clasificacion publicados en la model card corresponden a la validacion de la cuantizacion contra el modelo fp32 (277 ejemplos, posiciones enmascaradas). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Fichero | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 72,56 | - | - |
| F32 | 72,56 | 100,00 | 1,0000 |
| F16 | 72,56 | 100,00 | 1,0000 |
| Q8_0 | 72,56 | 100,00 | 0,9995 |
| Q6_K | 72,92 | 98,92 | 0,9784 |
| Q5_K_M | 73,29 | 99,28 | 0,9843 |
| Q4_K_M | 72,92 | 98,19 | 0,9637 |

Segun la model card, con activaciones cuantizadas a 8 bits en el runtime C++, Q8_0 se mantuvo a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3 puntos en los modelos comprobados.

En cuanto a velocidad, la model card indica que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 (entre 2,0 y 3,5 veces para un lote de 8), medido en latencia de CPU para una secuencia en un Core Ultra 7 265K con 18 hilos sobre los encoders exteratiny, small y base en ingles. Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente; el modelo esta pensado para CPU. En disco, el fichero Q4_K_M ocupa 15,5 MiB, Q5_K_M 17,4 MiB, Q6_K 19,5 MiB, Q8_0 23,6 MiB, F16 40,9 MiB y F32 78,0 MiB; la huella en memoria se aproxima a esos valores mas el overhead del proceso.
- GPU recomendadas: no disponibles; no se documenta despliegue en GPU.
- Consumer GPU: no aplica segun la documentacion; el runtime es de CPU con kernel int8.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli`), binding de Python `nexterabertv2_cpp`, y carga en el modelo PyTorch mediante `python/nexterabert_v2_gguf.py` (des-cuantizado). No carga en llama.cpp (`llama-server` ni `llama-embedding`) porque llama.cpp no reconoce la arquitectura.
- Latencia y throughput: la model card indica que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 en CPU (Core Ultra 7 265K, 18 hilos) y que todos los tipos cuantizados rinden a la misma velocidad; no se publican milisegundos absolutos en el texto.

## Comparativa con modelos similares

No hay datos del modelo en la informacion disponible para comparar con modelos similares (por ejemplo, otros encoders afinados para RTE como Roberta-base o DeBERTa-v3-base), mas alla de los informados en la model card sobre los propios tamanos de la familia NexteraBERTv2 (extratiny, small, base) en el grafico de velocidad. La informacion no proporciona resultados comparativos numericos de accuracy frente a otras familias.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-rte-gguf | 19,6 M | no disponible | 72,56-73,29 (validacion RTE, 277 ejemplos) | MIT | Hugging Face (GGUF) |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ninguna analisis de sesgos en la model card; al estar entrenado solo en ingles, el rendimiento fuera de ese idioma no esta garantizado.
- Riesgo de alucinacion: al ser un encoder de clasificacion no genera texto libre, pero sus logits pueden producir clasificaciones erroneas con frases fuera del dominio RTE; la validacion de cuantizacion usa solo 277 ejemplos, una muestra pequena.
- Limitaciones de contexto o idioma: solo ingles; la longitud maxima de contexto no se documenta, por lo que deben evitarse secuencias largas sin verificacion previa.
- Compatibilidad: los ficheros GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) porque la arquitectura NexteraBERTv2 no es conocida por ese runtime; requieren NexteraBERTv2.cpp.
- Restricciones de licencia: MIT, permite uso comercial y modificacion; la cuantizacion no cambia los terminos del modelo base.
- Caveats de produccion: el modelo base original de 19,6 M parametros esta especializado en la tarea RTE y no es una solucion general de clasificacion; la cuantizacion de activaciones a 8 bits del runtime C++ introduce una pequena variacion (~0,4 puntos en Q8_0, ~1,3 en Q4_K_M segun la model card).

## Enlaces

- Pagina de Hugging Face del modelo: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-rte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-rte
- Repositorio y runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Twitter del autor: https://twitter.com/peony__snow
- Modelo relacionado del autor (logo): https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en
