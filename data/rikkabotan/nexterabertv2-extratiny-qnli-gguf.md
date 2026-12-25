# RikkaBotan/NexteraBERTv2-extratiny-qnli-gguf

## Resumen

NexteraBERTv2-extratiny-qnli-gguf es una coleccion de ficheros GGUF cuantizados del modelo RikkaBotan/NexteraBERTv2-extratiny-qnli, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (tarea QNLI, inferencia de relacion textual) en ingles. Lo publica RikkaBotan, investigador independiente, y su relevancia radica en que permite ejecutar un encoder de ~19,6 millones de parametros en CPU sin PyTorch, mediante el runtime C++ propio NexteraBERTv2.cpp.

Los ficheros emplean el contenedor GGUF y los formatos de cuantizacion de ggml (los mismos que usa llama.cpp), pero incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico archivo autocontenido. No son compatibles con `llama-server` ni `llama-embedding`, ya que llama.cpp no reconoce esta arquitectura; se ejecutan con `nexterabertv2-cli` o su binding de Python sobre un kernel int8.

El modelo esta pensado para tareas de clasificacion binaria de pares de frases (QNLI: determinar si una frase responde a una premisa), con un rendimiento en fp32 de 86,60 puntos de exactitud sobre 500 ejemplos de validacion. La licencia es CC-BY-SA-4.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (arquitectura NexteraBERTv2), tarea sequence-classification |
| Parametros totales | 19.558.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; pesos, hiperparametros, tokenizador y cabeza en un solo fichero) |

Tamano de los ficheros: F32 78,0 MiB, F16 40,9 MiB, Q8_0 23,6 MiB, Q6_K 19,5 MiB, Q5_K_M 17,4 MiB, Q4_K_M 15,5 MiB. Tamano total del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El modelo es un encoder de la arquitectura NexteraBERTv2, afinado para clasificacion de secuencias sobre la tarea QNLI. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El runtime C++ cuantiza tambien las activaciones de los tipos cuantizados a 8 bits; en los modelos comprobados, Q8_0 se mantuvo dentro de 0,4 puntos respecto a fp32 y Q4_K_M dentro de 1,3 puntos. Todos los tipos cuantizados se ejecutan a la misma velocidad porque comparten el kernel int8; el tipo solo afecta a tamano y precision.

## Capacidades

- Clasificacion de secuencias (sequence classification), en concreto inferencia de relacion textual en pares de frases (QNLI): dado un par de frases, devuelve logits para tareas binarias.
- Clasificacion de frase unica: la API `logits("first sentence", "second sentence (or omit)")` admite omitir la segunda frase.
- Ejecucion en CPU sin dependencias de PyTorch mediante el runtime C++ NexteraBERTv2.cpp o su binding `nexterabertv2_cpp`.
- Carga en PyTorch de los ficheros GGUF desquantizados mediante `python/nexterabert_v2_gguf.py` del repositorio (menor tamano en disco, no mas rapido).
- Soporte de tipos F32, F16 y cuatro cuantizaciones enteras (Q8_0, Q6_K, Q5_K_M, Q4_K_M).
- Capacidad multilingue: limitada al ingles.
- Tool calling, agentes, vision, audio, generacion de texto abierto: no disponibles (es un modelo de clasificacion, no generativo).

## Casos de uso

- Filtrado de pares pregunta-respuesta en pipelines de datos: el modelo evalua si una respuesta respalda a una premisa, permitiendo descartar automaticamente pares invalidos antes de alimentar un sistema de recuperacion.
- Clasificacion en entornos de baja latencia en CPU: al no depender de GPU ni de PyTorch, puede desplegarse en servidores sin acelerador con ficheros de hasta 15,5 MiB en Q4_K_M.
- Deteccion de preguntas frecuentes duplicadas: comparar preguntas de usuarios contra una base de FAQs y clasificar si son equivalentes para redirigir al articulo existente.
- Moderacion o filtrado previo en aplicaciones de conversacion: etiquetar pares de frases segun su relacion para derivar a revision humana.
- Evaluacion de sistemas de generacion aumentada por recuperacion (RAG): comprobar mediante clasificacion binaria si un fragmento recuperado es relevante para la consulta antes de generar la respuesta.
- Integracion en aplicaciones embebidas o de escritorio: el binding de Python sobre el runtime C++ permite incorporar el clasificador en herramientas ligeras sin instalar la pila de PyTorch.
- Experimentacion academica con cuantizacion: los ficheros permiten estudiar la degradacion de exactitud entre tipos (F32, Q8_0, Q4_K_M) sobre 500 ejemplos de validacion documentados.

## Benchmarks y rendimiento

Exactitud del modelo base fp32 y de cada tipo cuantizado sobre 500 ejemplos de validacion (para el encoder, posiciones enmascaradas). Las puntuaciones salvo el coseno estan multiplicadas por 100.

| Tipo de fichero | Exactitud | Concordanica con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 86,60 | - | - |
| F32 | 86,60 | 100,00 | 1,0000 |
| F16 | 86,60 | 100,00 | 1,0000 |
| Q8_0 | 86,40 | 99,80 | 0,9998 |
| Q6_K | 86,60 | 99,60 | 0,9977 |
| Q5_K_M | 86,20 | 99,20 | 0,9914 |
| Q4_K_M | 87,40 | 98,00 | 0,9851 |

Rendimiento: en CPU (Core Ultra 7 265K, 18 hilos) sobre los encoders ingleses extratiny / small / base, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 (2,0x a 3,5x con lote de 8). Todos los tipos cuantizados se ejecutan a la misma velocidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0; el runtime C++ ejecuta en CPU. Los ficheros ocupan entre 78,0 MiB (F32) y 15,5 MiB (Q4_K_M), con arquitectura de 19,6M de parametros.
- GPU recomendadas: no aplica para el runtime C++ (CPU). La carga en PyTorch desquantizada puede ejecutarse en cualquier GPU o CPU con memoria suficiente para 78 MiB de pesos y activaciones (cualquier GPU consumer actual).
- Cabe en cualquier consumer GPU y en CPU: el cuello de botella es la memoria disponible para el fichero, no el rendimiento.
- Opciones de despliegue: `nexterabertv2-cli` o binding de Python `nexterabertv2_cpp` (repositorio NexteraBERTv2.cpp); `python/nexterabert_v2_gguf.py` para cargar en PyTorch desquantizado. No es compatible con llama.cpp (`llama-server`, `llama-embedding`), vLLM, TGI ni Ollama.
- Latencia y throughput: segun la model card, Q4_K_M en C++ es 2,3x-5,0x mas rapido que PyTorch fp32 por secuencia (2,0x-3,5x con lote de 8) en Core Ultra 7 265K con 18 hilos. No se publican valores absolutos de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia conceptual de la categoria, la comparativa se limita a los datos conocidos del propio modelo y sus variantes:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NexteraBERTv2-extratiny-qnli-gguf | 19.558.420 | no disponible | cc-by-sa-4.0 | GGUF (F32 a Q4_K_M) |
| NexteraBERTv2-extratiny-qnli (base) | 19.558.420 | no disponible | cc-by-sa-4.0 | safetensors/PyTorch (no especificado) |
| Encoders BERT/QNLI de tamano comparable | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar con alternativas externas (por ejemplo, BERT-tiny, DistilBERT o modelos QNLI de la misma categoria); seria necesario consultar sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo afinado en QNLI en ingles, hereda los sesgos de sus datos de entrenamiento no documentados.
- Riesgo de alucinacion: no aplica como generacion abierta, pero los logits de clasificacion pueden ser incorrectos fuera de la distribucion de entrenamiento; la exactitud documentada es de 86,60-87,40 sobre 500 ejemplos de validacion.
- Limitado al idioma ingles: no se ha entrenado ni evaluado para otros idiomas.
- Longitud de contexto no documentada: no se conoce el maximo de tokens por secuencia ni el comportamiento en secuencias muy largas.
- Restricciones de licencia: CC-BY-SA-4.0 (ShareAlike); el uso comercial esta permitido pero obliga a mantener la misma licencia en obras derivadas; la cuantizacion no cambia los terminos del modelo base.
- Incompatibilidad con llama.cpp: los ficheros GGUF no cargan en `llama-server` ni `llama-embedding`; cualquier despliegue debe usar el runtime propio NexteraBERTv2.cpp o cargar desquantizado en PyTorch.
- Los tipos cuantizados en C++ cuantizan las activaciones a 8 bits, con la perdida de precision documentada (hasta 1,3 puntos en Q4_K_M respecto a fp32).
- No es un modelo generativo: no debe usarse para tareas de generacion de texto, codigo o razonamiento abierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qnli
- Repositorio C++ de runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Twitter del autor: https://twitter.com/peony__snow
