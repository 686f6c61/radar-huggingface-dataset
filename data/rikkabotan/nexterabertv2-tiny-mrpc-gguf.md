# RikkaBotan/NexteraBERTv2-tiny-mrpc-gguf

## Resumen

NexteraBERTv2-tiny-mrpc-gguf es la version cuantizada en formato GGUF de RikkaBotan/NexteraBERTv2-tiny-mrpc, un modelo encoder de clasificacion de secuencias afinado para la tarea MRPC (deteccion de parafrasis en pares de frases). Lo publica RikkaBotan, investigador independiente japones, y su proposito es ofrecer una inferencia en CPU muy ligera sin dependencias de PyTorch.

El modelo tiene 34.191.124 parametros en 32 bits y se distribuye en seis variantes GGUF que van de 133,9 MiB (F32) a 28,8 MiB (Q4_K_M). Los archivos son autocontenidos: incluyen pesos, hiperparametros, tokenizador y la cabeza de clasificacion, y se ejecutan con el runtime C++ propio NexteraBERTv2.cpp, ya que llama.cpp no reconoce esta arquitectura.

Su relevancia practica reside en el binomio tamano/precision: Q4_K_M se queda dentro de 1,3 puntos de F1 respecto al modelo fp32 original sobre 408 ejemplos de validacion y, segun el autor, es entre 2,3 y 5 veces mas rapido que PyTorch fp32 en CPU con un solo hilo de secuencia y 18 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | 34.191.124 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), con pesos, hiperparametros, tokenizador y cabeza incluidos |
| Pipeline | text-classification |
| Tarea de ajuste | MRPC (parafrasis) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

NexteraBERTv2 es una familia de encoders de tipo BERT con variantes por tamano (en la documentacion se mencionan extratiny, small y base). La variante tiny-mrpc parte de un checkpoint base afinado con la tarea MRPC de deteccion de parafrasis, donde la entrada son dos frases y la salida es una clasificacion binaria. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, algo esperable en un encoder de clasificacion supervisada.

La innovacion principal de esta publicacion no esta en la arquitectura, sino en el proceso de cuantizacion: las matrices bidimensionales de las capas lineales y la matriz de embeddings se cuantizan, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en flotante de 32 bits. Para los tipos K, las filas deben ser multiplos de 256 pesos y, en caso contrario, se aplica el tipo uniforme mas cercano siguiendo la regla de llama.cpp. Ademas, el runtime C++ cuantiza las activaciones a 8 bits para los tipos cuantizados, lo que explica que todos los tipos cuantizados corran a la misma velocidad con el kernel int8.

## Capacidades

- Clasificacion de pares de frases para deteccion de parafrasis (tarea MRPC) en ingles.
- Clasificacion de secuencia unica: la API `logits` acepta una o dos frases.
- Inferencia en CPU con runtime C++ especifico, sin PyTorch.
- Carga en PyTorch mediante un script de deserializacion incluido en el repositorio del runtime.
- Ejecucion autocontenida: cada GGUF lleva tokenizador y cabeza de clasificacion.
- No es un modelo generativo: no soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes.
- No soporta vision, audio ni modo de razonamiento.

## Casos de uso

- Deteccion de duplicados y parafrasis en catalogos de preguntas frecuentes: el modelo clasifica pares de frases y permite agrupar consultas equivalentes antes de indexarlas o enviarlas a un modelo generativo.
- Filtrado de titulares repetidos en agregadores de noticias: ejecutando q4_k_m en CPU por unos pocos megas de peso, se puede procesar cada par de titulares en el momento de la ingesta sin GPU.
- Deduplicacion de registros en pipelines ETL: comparar nombres de producto o descripciones de clientes para reducir falsos duplicados antes de la fusion de entidades.
- Validacion de preguntas duplicadas en foros o plataformas de soporte: al ser un encoder de clasificacion, devuelve una probabilidad de parafrasis util para ordenar resultados o desviar consultas al hilo existente.
- Microservicio de clasificacion en entornos sin GPU: un contenedor con el binario `nexterabertv2-cli` y un GGUF Q4_K_M de 28,8 MiB cubre la inferencia en nodos de CPU y entornos edge.
- Prototipado y evaluacion de datasets de pares de frases: el coste de ejecutar el modelo es minimo, lo que facilita etiquetar o revisar corpus de validacion antes de entrenar un modelo propio.
- Filtro previo a modelos generativos: como etapa de bajo coste, descarta pares obviamente no relacionados antes de pasar los candidatos a un LLM mas grande, reduciendo el consumo de tokens.

## Benchmarks y rendimiento

Resultados del autor sobre 408 ejemplos de validacion (posiciones enmascaradas para un encoder). Los valores distintos de la similitud coseno estan multiplicados por 100.

| Tipo de archivo | F1 | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 92,98 | - | - |
| F32 | 92,98 | 100,00 | 1,0000 |
| F16 | 92,98 | 100,00 | 1,0000 |
| Q8_0 | 92,98 | 100,00 | 1,0000 |
| Q6_K | 92,98 | 100,00 | 1,0000 |
| Q5_K_M | 93,71 | 99,02 | 0,9779 |
| Q4_K_M | 92,44 | 98,77 | 0,9741 |

Rendimiento relativo: segun el autor, Q4_K_M en el runtime C++ es entre 2,3 y 5 veces mas rapido que el modelo PyTorch fp32 con una secuencia, y entre 2,0 y 3,5 veces mas rapido con un lote de 8, medido en un Core Ultra 7 265K con 18 hilos sobre encoders en ingles extratiny, small y base. Todos los tipos cuantizados rinden a la misma velocidad porque comparten kernel int8.

No se han publicado resultados de benchmarks estandar (MMLU, GLUE completo, etc.) en la informacion disponible, mas alla del F1 sobre la validacion de MRPC indicado.

## Requisitos de hardware

- VRAM estimada: el modelo cabe holgadamente en cualquier GPU, pero el runtime oficial es exclusivamente de CPU; con 28,8 MiB de pesos en Q4_K_M, la memoria de trabajo es de decenas de megabytes.
- GPU recomendadas: no disponibles; el runtime C++ documentado no usa GPU. Para la carga en PyTorch, cualquier GPU con unos cientos de MB de VRAM es suficiente.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) sin problema, aunque no es el camino de despliegue documentado.
- Opciones de despliegue: `nexterabertv2-cli` o su binding de Python desde NexteraBERTv2.cpp, compilado con CMake; script `python/nexterabert_v2_gguf.py` para cargar en PyTorch.
- Limitacion importante: los archivos no se cargan en `llama-server` ni `llama-embedding` porque llama.cpp no conoce esta arquitectura.
- Latencia y throughput: el autor publica un grafico de latencia (no reproducido aqui); se reporta la mejora de 2,3x a 5,0x respecto a PyTorch fp32 en un Core Ultra 7 265K con 18 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-mrpc-gguf | 34,1 M | Encoder clasificacion (MRPC) | no disponible | MIT | C++ propio (NexteraBERTv2.cpp) |
| Modelo BERT-tiny de referencia | ~4-18 M | Encoder generico | 512 tokens tipico | Apache 2.0 | PyTorch / ONNX Runtime / llama.cpp |
| DistilBERT base | ~66 M | Encoder generico | 512 tokens tipico | Apache 2.0 | PyTorch / ONNX Runtime |
| RikkaBotan/NexteraBERTv2-tiny-mrpc | 34,1 M | Encoder clasificacion (MRPC) | no disponible | MIT | PyTorch |

Nota: los datos de las filas de modelos de referencia son valores tipicos de conocimiento general de la familia, no extraidos de la ficha; el autor no publica una comparativa formal frente a otras alternativas.

## Limitaciones y advertencias

- El modelo solo esta afinado en ingles y para la tarea MRPC; su uso fuera de la clasificacion de pares de frases no esta respaldado por evaluaciones publicadas.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- No hay datos publicados sobre sesgos; al estar entrenado exclusivamente en MRPC, depende de la distribucion de ese corpus.
- Riesgo de alucinacion no aplica como tal por ser un clasificador, pero si hay riesgo de clasificacion erronea cuando las frases difieren del dominio de MRPC.
- La cuantizacion Q4_K_M introduce una perdida de 1,3 puntos de F1 y una concordancia de 98,77 con fp32; para tareas sensibles conviene usar Q8_0 o F16, que mantienen 92,98 de F1 y concordancia 100,00.
- Los archivos no funcionan en llama.cpp ni en servidores que esperen arquitecturas conocidas; es obligatorio usar el runtime NexteraBERTv2.cpp.
- La licencia MIT permite uso comercial, pero conviene revisar el modelo base RikkaBotan/NexteraBERTv2-tiny-mrpc para confirmar las condiciones del desarrollo original.
- La longitud de contexto no esta publicada en la informacion disponible, lo que complica dimensionar el modelo para pares de frases largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mrpc-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mrpc
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
