# RikkaBotan/NexteraBERTv2-base-sst2-gguf

## Resumen

NexteraBERTv2-base-sst2-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-base-sst2, un encoder basado en la arquitectura NexteraBERTv2 afinado sobre SST-2 (Sentiment Treebank de Stanford) para analisis de sentimiento en ingles. Lo publica RikkaBotan, investigador independiente japones, y esta pensado para ejecutarse en CPU mediante el runtime C++ propio NexteraBERTv2.cpp, sin dependencias de PyTorch.

El modelo cuenta con 128.751.832 parametros en pesos completos y se distribuye en seis ficheros autocontenidos (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico contenedor GGUF. La variante Q4_K_M ocupa 90,6 MiB en disco, lo que permite desplegar clasificacion de sentimiento con precision cercana a fp32 (95,40 frente a 95,80 de accuracy) en hardware muy modesto.

Su relevancia actual radica en dos factores: la compresion agresiva con degradacion minima (acuerdo del 99,60% con fp32 en Q4_K_M) y el hecho de que, aunque usa el contenedor GGUF y los formatos de cuantizacion de ggml, no es compatible con llama.cpp, sino con el runtime especifico NexteraBERTv2.cpp, que ejecuta los tipos cuantizados sobre un kernel int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NexteraBERTv2), clasificacion de secuencias |
| Parametros totales | 128.751.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor con pesos, hiperparametros, tokenizador y cabeza) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias sobre el conjunto SST-2, una tarea de analisis de sentimiento binario en ingles. Los ficheros GGUF solo cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos; las filas restantes usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO en la model card proporcionada. La innovacion tecnica principal de esta publicacion es el propio pipeline de cuantizacion y el runtime C++ NexteraBERTv2.cpp: los tipos cuantizados se ejecutan sobre un kernel int8 que, ademas, cuantiza las activaciones a 8 bits, de modo que todos los tipos cuantizados corren a la misma velocidad y solo cambian el tamano en disco y la precision.

## Capacidades

- Clasificacion de texto binaria (analisis de sentimiento) en ingles, tarea para la que fue afinado sobre SST-2.
- Clasificacion de pares de frases: la API `logits("first sentence", "second sentence")` admite dos secuencias, con la segunda opcional.
- Inferencia en CPU sin PyTorch mediante el runtime C++ `nexterabertv2-cli` o su binding de Python.
- Carga alternativa en el modelo PyTorch original mediante `python/nexterabert_v2_gguf.py`, que descomprime los pesos (menor en disco, no mas rapido).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, vision ni audio: es un modelo exclusivamente de clasificacion de secuencias.

## Casos de uso

- Analisis de sentimiento en resenas de producto: clasificar resenas en ingles como positivas o negativas con 90,6 MiB de modelo en Q4_K_M, viable en servidores sin GPU o en dispositivos embebidos.
- Moderacion de comentarios en foros y redes: filtrar mensajes negativos o toxicos en tiempo real en CPU, aprovechando que todos los tipos cuantizados comparten kernel int8 y latencia estable.
- Monitorizacion de marca en redes sociales: procesar volumenes altos de menciones en ingles por lotes (batch de 8) con un throughput 2,0x a 3,5x superior al modelo PyTorch fp32.
- Clasificacion de encuestas y feedback de clientes: etiquetar respuestas abiertas en ingles en pipelines de analitica, sin necesidad de infraestructura GPU.
- Clasificacion de pares de frases para tareas de parafrasis o similitud: usando la firma de dos secuencias de la API, evaluar relaciones entre frases en pipelines de deduplicacion o busqueda.
- Inferencia en el borde (edge) o en contenedores ligeros: desplegar el runtime C++ junto con el fichero Q4_K_M de 90,6 MiB en entornos con restricciones de memoria y sin PyTorch.
- Prototipado rapido de clasificadores: usar el fichero F32 (494,6 MiB) como referencia exacta en PyTorch y pasar a Q4_K_M en produccion con una perdida de 0,40 puntos de accuracy.

## Benchmarks y rendimiento

La model card publica una comparativa de precision de cada cuantizacion frente al modelo fp32, evaluada sobre 500 ejemplos de validacion tras descomprimir cada fichero y ejecutarlo en el mismo modelo PyTorch:

| Tipo | Accuracy | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 95,80 | - | - |
| F32 | 95,80 | 100,00 | 1,0000 |
| F16 | 95,80 | 100,00 | 1,0000 |
| Q8_0 | 95,80 | 100,00 | 1,0000 |
| Q6_K | 95,80 | 100,00 | 1,0000 |
| Q5_K_M | 95,80 | 100,00 | 0,9999 |
| Q4_K_M | 95,40 | 99,60 | 0,9994 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

En cuanto a velocidad, la model card indica que el runtime C++ cuantiza tambien las activaciones a 8 bits: en los modelos comprobados, Q8_0 se mantuvo a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3. Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 (2,0x a 3,5x para un lote de 8), medido en una CPU Core Ultra 7 265K con 18 hilos sobre los encoders ingleses extratiny, small y base.

## Requisitos de hardware

- VRAM: no requiere GPU; la ejecucion es en CPU con el runtime C++ NexteraBERTv2.cpp.
- Memoria en disco por fichero: F32 494,6 MiB, F16 250,1 MiB, Q8_0 135,4 MiB, Q6_K 111,9 MiB, Q5_K_M 101,0 MiB, Q4_K_M 90,6 MiB.
- GPU recomendadas: no disponible; el modelo no esta pensado para inferencia en GPU.
- Cabe en cualquier CPU moderna, incluidos portatiles y dispositivos embebidos con el fichero Q4_K_M.
- Opciones de despliegue: `nexterabertv2-cli` o binding de Python de NexteraBERTv2.cpp (compilado con `cmake -B build && cmake --build build --config Release -j`), o carga en PyTorch mediante `python/nexterabert_v2_gguf.py` del mismo repositorio.
- No es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI: llama.cpp no reconoce esta arquitectura.
- Latencia y throughput: medidos en Core Ultra 7 265K con 18 hilos; Q4_K_M es de 2,3x a 5,0x mas rapido que PyTorch fp32 en una secuencia y de 2,0x a 3,5x en lote de 8. Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| NexteraBERTv2-base-sst2-gguf | 128,75 M | no disponible | 95,80 (fp32) / 95,40 (Q4_K_M) | GGUF | MIT | CPU, runtime C++ propio |
| NexteraBERTv2-base-sst2 | 128,75 M | no disponible | 95,80 | PyTorch | MIT | PyTorch (CPU/GPU) |
| Alternativas de clasificacion de sentimiento en ingles | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no proporciona comparativas con otros modelos de clasificacion de sentimiento (por ejemplo, variantes de BERT o RoBERTa afinadas sobre SST-2), por lo que no se dispone de datos objetivos frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no esta disenado para otros idiomas.
- Es un clasificador de sentimiento binario afinado sobre SST-2; no genera texto ni razona, y su salida se limita a logits de clasificacion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de clasificacion erronea en dominios distintos al de las resenas de peliculas de SST-2 (por ejemplo, jerga, sarcasmo o dominios tecnicos).
- No es compatible con llama.cpp, vLLM, Ollama ni TGI; requiere el runtime NexteraBERTv2.cpp o la carga en PyTorch con el script del repositorio.
- La cuantizacion Q4_K_M introduce una perdida de 0,40 puntos de accuracy y un acuerdo del 99,60% con fp32; para aplicaciones sensibles puede ser preferible Q8_0 o F16, que mantienen el 95,80 exacto.
- El runtime C++ cuantiza las activaciones a 8 bits, lo que anade una diferencia adicional frente a fp32 (documentada como inferior a 0,4 puntos en Q8_0 y 1,3 en Q4_K_M).
- La licencia MIT permite uso comercial y modificacion, pero se recomienda revisar los terminos del modelo base RikkaBotan/NexteraBERTv2-base-sst2, que la model card indica como identica.
- No se dispone de informacion sobre sesgos conocidos, longitud maxima de contexto ni datos de entrenamiento; conviene validar el comportamiento en el dominio de produccion antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-sst2-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-sst2
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
