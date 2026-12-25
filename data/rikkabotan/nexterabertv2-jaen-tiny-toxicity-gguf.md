# RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-toxicity-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-JaEn-tiny-toxicity, un modelo encoder de clasificacion de secuencias fine-tuneado para deteccion de toxicidad en japones e ingles. Lo publica RikkaBotan, un investigador independiente japones, y se distribuye bajo licencia MIT.

El modelo resuelve una tarea concreta: clasificar texto (y pares de frases, dado que la API expone logits para dos sentencias) en la categoria de toxicidad, en un unico paso de encoder sin generacion autoregresiva. Su relevancia practica esta en el despliegue: los ficheros GGUF pesan entre 43,1 MiB y 204,6 MiB y se ejecutan en CPU con el runtime C++ propio del autor, sin PyTorch, lo que permite integrar un filtro de contenido en servicios de bajo coste.

Conviene senalar que estos GGUF no son compatibles con `llama.cpp`: la arquitectura NexteraBERTv2 es desconocida para `llama-server` y `llama-embedding`, y solo se cargan con `nexterabertv2-cli` o su binding de Python. El tamano de parametros del modelo base no esta publicado en la informacion disponible; el sufijo "tiny" indica una variante compacta de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2) para clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF con pesos ggml; tokenizer, hiperparametros y cabeza incluidos) |

Ficheros publicados:

| Fichero | Tipo | Peso | Tamano |
|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-toxicity-F32.gguf | F32 | sin cuantizar | 204,6 MiB |
| NexteraBERTv2-JaEn-tiny-toxicity-F16.gguf | F16 | media precision | 105,6 MiB |
| NexteraBERTv2-JaEn-tiny-toxicity-Q8_0.gguf | Q8_0 | 8 bits | 59,2 MiB |
| NexteraBERTv2-JaEn-tiny-toxicity-Q6_K.gguf | Q6_K | 6 bits | 59,2 MiB |
| NexteraBERTv2-JaEn-tiny-toxicity-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 45,8 MiB |
| NexteraBERTv2-JaEn-tiny-toxicity-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 43,1 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2 con cabeza de clasificacion de secuencias (`pipeline_tag: text-classification`). Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

El proceso de cuantizacion se valido desquantizando cada fichero y ejecutandolo en el mismo modelo de PyTorch que los pesos originales, con 500 ejemplos de validacion. La concordancia con fp32 es del 100,00 para F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M, con coseno entre 1,0000 y 0,9999. El runtime C++ cuantiza tambien las activaciones de los tipos cuantizados a 8 bits; en los modelos comprobados, Q8_0 se mantiene a 0,4 puntos de fp32 y Q4_K_M a 1,3. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas de atencion.

## Capacidades

- Clasificacion de texto y de pares de frases mediante logits (`model.logits("first sentence", "second sentence (or omit)")`).
- Deteccion de toxicidad en japones e ingles, tarea para la que el modelo fue fine-tuneado.
- Inferencia en CPU sin dependencias de PyTorch, usando el runtime C++ de NexteraBERTv2.cpp o su binding de Python.
- Ejecucion con kernel int8 para todos los tipos cuantizados.
- Carga directa desde Hugging Face con `hf_hub_download`.
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py` (desquantiza; menor en disco, no mas rapido).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder de clasificacion.
- Capacidades multilingues limitadas a ja y en.

## Casos de uso

- Moderacion de comentarios en comunidades bilingues japones-ingles: el modelo clasifica cada mensaje o par de mensajes y se integra como filtro previo a la publicacion, ejecutandose en CPU a coste marginal.
- Moderacion de chat en tiempo real: con Q4_K_M (43,1 MiB) cabe en cualquier servidor y el runtime C++ ofrece 2,3x a 5,0x la velocidad del modelo PyTorch fp32 en CPU (Core Ultra 7 265K, 18 hilos) para una secuencia.
- Clasificacion por lotes de grandes volumenes de resenas o titulos de noticia: el batching de 8 mantiene una ventaja de 2,0x a 3,5x frente a PyTorch fp32.
- Filtrado en pipelines de datos de entrenamiento: discriminar textos toxicos antes de alimentar un corpus de LLM, con el fichero Q8_0 (59,2 MiB) como compromiso de precision y tamano.
- Servicio de API ligero en contenedor: al no requerir PyTorch ni GPU, se empaqueta el binario `nexterabertv2-cli` en imagenes pequenas para funciones serverless.
- Evaluacion comparativa y reproducibilidad: usar el fichero F32 o F16 como referencia de precision para validar que una cuantizacion concreta no degrada el clasificador en un dominio propio.
- Despliegue en dispositivos de recursos limitados o entornos sin GPU: los ficheros de 43-59 MiB son adecuados para inferencia en CPU multihilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de clasificacion (por ejemplo, accuracy o F1 en conjuntos de toxicidad) en la informacion disponible. El autor solo publica metricas de concordancia de la cuantizacion frente al modelo fp32:

| Tipo | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 1,0000 |
| Q5_K_M | 100,00 | 0,9999 |
| Q4_K_M | 100,00 | 1,0000 |

Rendimiento declarado (encoder en ingles, extratiny / small / base, Core Ultra 7 265K, 18 hilos): Q4_K_M en el runtime C++ es 2,3x a 5,0x mas rapido que el modelo PyTorch fp32 (2,0x a 3,5x con lote de 8). Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8; el tipo solo cambia tamano y precision.

## Requisitos de hardware

- VRAM: no requiere GPU; el runtime C++ corre en CPU. El fichero mas grande ocupa 204,6 MiB en memoria (F32); Q4_K_M ocupa 43,1 MiB.
- GPU recomendadas: no aplica; no se documenta ejecucion acelerada por GPU.
- GPU de consumo: irrelevante, cabe en cualquier equipo, incluido Raspberry Pi o portatiles antiguos, por tamano.
- Opciones de despliegue: `nexterabertv2-cli`, binding de Python de NexteraBERTv2.cpp, `python/nexterabert_v2_gguf.py` para carga en PyTorch. No compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible de forma numerica; solo ratios relativos (2,3x-5,0x frente a PyTorch fp32 con una secuencia; 2,0x-3,5x con lote de 8, en los encoders extratiny/small/base en ingles).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma tarea (clasificacion de toxicidad ja-en en encoder pequeno) en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-toxicity-gguf | no disponible | no disponible | sin benchmarks de tarea publicados | MIT | GGUF en HF, runtime C++ propio |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los GGUF no cargan en llama.cpp: ni `llama-server` ni `llama-embedding` reconocen la arquitectura NexteraBERTv2. Es necesario compilar NexteraBERTv2.cpp o usar su binding de Python.
- Requiere compilar el runtime C++ (`cmake -B build && cmake --build build --config Release -j`); no es despliegue de un solo comando con ecosistemas habituales.
- Solo japones e ingles; no hay soporte declarado de otros idiomas.
- Al ser un clasificador de toxicidad, y sin benchmarks de tarea publicados, no se conoce su precision real ni sus sesgos; se recomienda validar en un conjunto propio antes de produccion.
- La cuantizacion introduce una degradacion acotada: hasta 0,4 puntos (Q8_0) y hasta 1,3 puntos (Q4_K_M) respecto a fp32 cuando el runtime C++ cuantiza tambien las activaciones a 8 bits.
- La longitud maxima de secuencia no se documenta; secuencias largas podrian requerir truncado o un preprocesamiento propio.
- El modelo no genera texto y no puede usarse como LLM; su unica salida son logits de clasificacion.
- Licencia MIT: uso comercial permitido, con la obligacion de conservar el aviso de copyright y la licencia.
- El modelo base es de un autor independiente: no hay soporte empresarial ni garantia de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X (Twitter) del autor: https://twitter.com/peony__snow
