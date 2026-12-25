# RikkaBotan/NexteraBERTv2-small-mrpc-gguf

## Resumen

NexteraBERTv2-small-mrpc-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-small-mrpc, un modelo encoder de clasificacion de secuencias afinado sobre la tarea MRPC (parafraseo de frases en ingles). Lo publica RikkaBotan, un investigador independiente japones, y cuenta con 62.002.200 parametros totales, coherentes con la variante "small" de la familia NexteraBERTv2.

El problema que resuelve es el de ejecutar clasificacion de pares de frases en CPU sin dependencias de PyTorch. Para ello se distribuye en seis tipos de cuantizacion ggml (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que contienen pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico archivo autocontenido.

Su relevancia ahora es de nicho pero tecnica: los archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml que emplea llama.cpp, pero la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que no cargan en `llama-server` ni en `llama-embedding`. La ejecucion se realiza con el runtime C++ propio NexteraBERTv2.cpp, con kernel int8 para los tipos cuantizados, lo que permite latencias de CPU entre 2,3x y 5,0x inferiores al modelo en PyTorch fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabeza de clasificacion de secuencias (familia NexteraBERTv2) |
| Parametros totales | 62.002.200 |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings |

Tamanos por archivo, segun la model card:

| Archivo | Tipo | Peso | Tamano |
|---|---|---|---|
| `NexteraBERTv2-small-mrpc-F32.gguf` | F32 | sin cuantizar | 240,0 MiB |
| `NexteraBERTv2-small-mrpc-F16.gguf` | F16 | media precision | 122,3 MiB |
| `NexteraBERTv2-small-mrpc-Q8_0.gguf` | Q8_0 | 8 bits | 67,1 MiB |
| `NexteraBERTv2-small-mrpc-Q6_K.gguf` | Q6_K | 6 bits | 55,3 MiB |
| `NexteraBERTv2-small-mrpc-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 49,6 MiB |
| `NexteraBERTv2-small-mrpc-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 44,2 MiB |

Normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, segun la regla de llama.cpp.

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2, el modelo base RikkaBotan/NexteraBERTv2-small-mrpc, afinado como tarea de clasificacion de secuencias en MRPC (el corpus de parafraseo de Microsoft Research, emparejado como sentence pair). La model card no detalla el numero de capas, dimisiones ocultas, numero de cabezas, vocabulario ni presupuesto de entrenamiento (tokens o epocas), por lo que esos datos quedan como no disponibles.

Lo destacable tecnicamente no esta en el entrenamiento, sino en el proceso de cuantizacion y empaquetado. La conversion se realizo con NexteraBERTv2.cpp, que produce archivos GGUF autocontenidos (pesos, hiperparametros, tokenizador y cabeza incluidos). La validacion de la cuantizacion se hizo descuantizando cada archivo y ejecutandolo en el mismo modelo de PyTorch que los pesos originales, de modo que la unica fuente de diferencia es la cuantizacion. Ademas, el runtime C++ cuantiza las activaciones de los tipos cuantizados a 8 bits, y sobre los modelos comprobados Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 puntos.

## Capacidades

- Clasificacion de pares de frases en ingles (tarea MRPC): predice si dos oraciones son parafrasis, devolviendo logits.
- Clasificacion de una sola oracion cuando se omite el segundo argumento (`model.logits("first sentence", "second sentence (or omit)")`).
- Inferencia solo CPU con el runtime C++ de NexteraBERTv2.cpp, sin PyTorch, mediante el binario `nexterabertv2-cli` o su binding de Python (`nexterabertv2_cpp`).
- Carga en PyTorch con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descuantiza el archivo al cargarlo.
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No soporta vision ni audio.
- Capacidad multilingue: limitada al ingles, unico idioma declarado.

## Casos de uso

- Deteccion de duplicados en un corpus en ingles: clasificar pares de preguntas, titulares o descripciones para marcar parafraseo, con el modelo ejecutandose en CPU y sin GPU.
- Etiquetado de pares de preguntas-respuesta en FAQs: usar MRPC para agrupar preguntas equivalentes y consolidar la base de conocimiento antes de construir un indice de busqueda.
- Deduplicacion de registros en tuberias ETL: filtrar pares de titulares o resumenes casi identicos en un pipeline de limpieza de datos que corre en una maquina sin acelerador.
- Reranker ligero en un buscador en ingles: reordenar candidatos recuperados por un bi-encoder, con coste de inferencia bajo en CPU gracias a los archivos Q4_K_M de 44,2 MiB.
- Enrutado de reclamaciones o entradas de formulario: comprobar si el texto del usuario reenvia el mismo problema que una incidencia previa registrada en ingles.
- Despliegue en entornos restringidos o air-gapped: el archivo GGUF es autocontenido (pesos, tokenizador, hiperparametros y cabeza) y el runtime es C++ sin dependencia de PyTorch, lo que simplifica el empaquetado en entornos con pocas dependencias.
- Experimentacion academica con cuantizacion: comparar la degradacion de F1 y del coseno frente a fp32 entre tipos de cuantizacion ggml en una tarea real de clasificacion.

## Benchmarks y rendimiento

La model card publica la precision de cada archivo frente al modelo fp32, evaluada sobre 408 ejemplos de validacion (posiciones enmascaradas en el encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | F1 | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 92,79 | - | - |
| F32 | 92,79 | 100,00 | 1,0000 |
| F16 | 92,79 | 100,00 | 1,0000 |
| Q8_0 | 92,79 | 100,00 | 0,9996 |
| Q6_K | 92,77 | 99,51 | 0,9958 |
| Q5_K_M | 92,96 | 99,75 | 0,9953 |
| Q4_K_M | 92,44 | 99,02 | 0,9831 |

Rendimiento de velocidad, segun la model card: Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 en una Core Ultra 7 265K con 18 hilos, y entre 2,0x y 3,5x con un lote de 8. Todos los tipos cuantizados van a la misma velocidad, porque comparten kernel int8; el tipo solo cambia tamano y precision.

No se han publicado resultados de benchmarks comparativos del modelo base frente a otros encoders BERT en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica. El runtime C++ de NexteraBERTv2.cpp ejecuta en CPU con kernel int8; el archivo Q4_K_M ocupa 44,2 MiB y el Q8_0, 67,1 MiB.
- Tamano maximo en disco: 240,0 MiB para la version F32 del repositorio, que en total pesa 0,6 GB.
- GPU recomendadas: no disponibles ni necesarias; la model card describe el despliegue como CPU exclusivo.
- GPU consumer: el modelo cabe sobradamente en cualquier GPU consumer, e incluso en memoria de un telefono o una SBC, aunque no es el escenario documentado.
- Opciones de despliegue: runtime C++ `nexterabertv2-cli` o binding de Python `nexterabertv2_cpp`. No es compatible con vLLM, TGI, Ollama ni llama.cpp (`llama-server` y `llama-embedding` no reconocen esta arquitectura). Para PyTorch existe `python/nexterabert_v2_gguf.py`, que descuantiza el archivo (menor en disco, no mas rapido).
- Latencia y throughput: mediciones publicadas sobre una Core Ultra 7 265K con 18 hilos; Q4_K_M 2,3x-5,0x mas rapido que fp32 en una secuencia y 2,0x-3,5x con lote de 8. No se publican milisegundos absolutos en la ficha, solo en el grafico de latencia del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad de despliegue | Rendimiento |
|---|---|---|---|---|---|---|
| NexteraBERTv2-small-mrpc-gguf | 62,0 M | No disponible | GGUF + runtime propio | MIT | Solo NexteraBERTv2.cpp y PyTorch con descuantizacion | F1 92,79 en MRPC (408 ejemplos) |
| RikkaBotan/NexteraBERTv2-small-mrpc | 62,0 M | No disponible | Pesos PyTorch | MIT | PyTorch | F1 92,79, referencia de la cuantizacion |
| Modelos BERT-base/small en MRPC (p. ej. variantes de bert-base-uncased) | No disponible en la informacion | No disponible | Safetensors / GGUF | No disponible en la informacion | PyTorch, transformers | No disponible en la informacion |

En la informacion disponible no hay datos de otros encoders comparables (por ejemplo, BERT-small o DistilBERT afinados a MRPC) con los que contrastar parametros, F1 ni tamaño, por lo que la comparativa queda limitada al propio modelo base y a sus archivos cuantizados.

## Limitaciones y advertencias

- Solo idioma ingles: la model card declara exclusivamente `en`; cualquier uso en castellano requerira otro modelo.
- Tarea muy especifica: es un clasificador MRPC, no un generador. Cualquier prompt, pregunta abierta o instruccion no se atendera como tal.
- No compatible con llama.cpp: pese al contenedor GGUF, `llama-server`, `llama-embedding` y los clientes basados en llama.cpp no cargan el archivo. Requiere el runtime de NexteraBERTv2.cpp, lo que limita la portabilidad frente al ecosistema llama.cpp.
- Dependencia de un runtime no estandar: NexteraBERTv2.cpp es un proyecto de un autor independiente; no hay garantias de mantenimiento ni de compatibilidad de bindings en produccion.
- Riesgo de alucinacion: irrelevante en sentido generativo, pero persiste el riesgo de falsos positivos y falsos negativos en la clasificacion de pares de frases, con F1 de 92,79 en validacion de 408 ejemplos.
- Degradacion por cuantizacion: Q4_K_M cae a F1 92,44 (99,02 de concordancia y coseno 0,9831 frente a fp32); Q8_0 apenas pierde precision.
- Sesgos: no se documentan sesgos de genero, raciales ni de dominio en la model card; el entrenamiento y los datos de MRPC no se describen, por lo que no hay informacion sobre su distribucion.
- Licencia MIT, permisiva para uso comercial; los terminos no cambian al cuantizar los pesos.
- Caveat de produccion: los archivos GGUF del modelo incluyen tokenizador y cabeza, pero el resto de hiperparametros de arquitectura (longitud de contexto, dimension de embeddings) no se publican, lo que dificulta auditar el modelo sin revisar el codigo del runtime.
- Rendimiento medido en un unico hardware (Core Ultra 7 265K, 18 hilos); no hay datos de latencia en otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mrpc-gguf
- Modelo base en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mrpc
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil en X (Twitter) del autor: https://twitter.com/peony__snow
