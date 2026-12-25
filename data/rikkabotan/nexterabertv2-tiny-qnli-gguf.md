# RikkaBotan/NexteraBERTv2-tiny-qnli-gguf

## Resumen

NexteraBERTv2-tiny-qnli-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-tiny-qnli, un modelo encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline text-classification) sobre tareas de inferencia de lenguaje natural en ingles (QNLI). Lo publica RikkaBotan, investigador independiente japones especializado en NLP, y el modelo base cuenta con 34.191.124 parametros.

El paquete ofrece seis ficheros autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) en tipos de cuantizacion ggml, desde F32 hasta Q4_K_M con apenas 28,8 MiB en disco. La particularidad relevante es que la arquitectura no es compatible con llama.cpp: los ficheros se ejecutan con el runtime C++ propio NexteraBERTv2.cpp sobre CPU con kernel int8, sin dependencias de PyTorch.

Su interes practico es doble: permite clasificacion de pares de frases en entornos sin GPU con latencia muy reducida (2,3x a 5,0x mas rapido que PyTorch fp32 segun el autor) y mantiene una precision casi identica al modelo original (88,40 frente a 88,60 puntos en Q4_K_M), lo que lo hace util para despliegues de bajo coste en tareas de entailment.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 34.191.124 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (contenedor ggml; no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo transformer de 34,19 millones de parametros, derivado de la arquitectura propietaria NexteraBERTv2 del mismo autor. La variante qnli corresponde a un ajuste supervisado para clasificacion de secuencias sobre la tarea QNLI (inferencia de lenguaje natural), por lo que la salida es una cabeza de clasificacion integrada en el propio fichero GGUF. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica del paquete es el proceso de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas de un multiplo de 256 pesos; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. El runtime C++ NexteraBERTv2.cpp cuantiza ademas las activaciones a 8 bits para los tipos cuantizados, lo que explica que todos los tipos cuantizados corran a la misma velocidad (comparten kernel int8) y que la diferencia entre ellos sea solo de tamano y precision.

## Capacidades

- Clasificacion de secuencias en ingles, concretamente tareas de inferencia de lenguaje natural (entailment/no entailment) entre dos frases.
- Clasificacion de par de frases y de frase unica: la API `logits(sentence_a, sentence_b)` admite omitir la segunda frase.
- Inferencia en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp o su binding de Python.
- Ejecucion con pesos cuantizados a int8 como kernel de calculo, con precision cercana a fp32.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un modelo discriminativo de clasificacion.

## Casos de uso

- Deteccion de duplicados y parafrasis en catalogos: el modelo evalua pares de frases y devuelve probabilidad de relacion logica, adecuado por la cabeza qnli ya entrenada y su bajo coste por inferencia.
- Filtrado de pares en depuracion de datasets de QA: sirve para marcar preguntas y respuestas inconsistentes antes de entrenar modelos mayores, ejecutandose en CPU sin GPU dedicada.
- Enrutado de consultas en sistemas de conocimiento: clasificar si una consulta implica una afirmacion de una base documental permite decidir si se resuelve con recuperacion directa o requiere otro camino.
- Verificacion de coherencia en formularios o declaraciones: comparar afirmaciones de usuario con datos de referencia como tarea de entailment dentro de un pipeline de validacion.
- Despliegue en entornos embebidos o servidores sin GPU: los ficheros Q4_K_M (28,8 MiB) y Q8_0 (38,6 MiB) permiten clasificacion en CPU con el runtime C++ y sin dependencias de PyTorch.
- Prototipado rapido en Python: el binding `nexterabertv2_cpp` y `python/nexterabert_v2_gguf.py` facilitan cargar el modelo en scripts de investigacion sin montar infraestructura de deep learning.
- Servicios de bajo presupuesto con requisitos de licencia compartida: la licencia CC BY-SA 4.0 encaja en proyectos que ya publican derivados con share-alike.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la fidelidad de la cuantizacion frente al modelo fp32 original (500 ejemplos de validacion, accuracy en escala 0-100; el resto de puntuaciones multiplicadas por 100):

| Fichero | Accuracy | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 88,60 | - | - |
| F32 | 88,60 | 100,00 | 1,0000 |
| F16 | 88,60 | 100,00 | 1,0000 |
| Q8_0 | 88,40 | 99,80 | 0,9998 |
| Q6_K | 88,40 | 99,80 | 0,9998 |
| Q5_K_M | 88,80 | 99,00 | 0,9894 |
| Q4_K_M | 88,40 | 98,60 | 0,9878 |

El autor indica que Q8_0 se queda a 0,4 puntos o menos del fp32 y Q4_K_M a 1,3 puntos o menos. No se han publicado resultados de benchmarks estandar (MMLU, GLUE oficial, HumanEval, GSM8K) en la informacion disponible. En velocidad, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 en una secuencia, y entre 2,0x y 3,5x para un lote de 8 (medido en un Core Ultra 7 265K con 18 hilos, sobre los encoders extratiny, small y base).

## Requisitos de hardware

- RAM para inferencia: aproximadamente 29 MiB con Q4_K_M, 31 MiB con Q5_K_M y 39 MiB con Q8_0 o Q6_K; 69 MiB con F16 y 134 MiB con F32.
- GPU recomendada: no requiere GPU; la ejecucion documentada es sobre CPU. No se especifican GPUs compatibles con el runtime C++.
- Cabe en cualquier consumer GPU por tamano, pero el runtime documentado (NexteraBERTv2.cpp) solo ejecuta en CPU; no hay ruta oficial en GPU.
- Opciones de despliegue: `nexterabertv2-cli` o el binding `nexterabertv2_cpp` de NexteraBERTv2.cpp; `python/nexterabert_v2_gguf.py` para cargar los pesos descomprimidos en PyTorch. No es compatible con vLLM, Ollama, TGI ni con `llama-server` / `llama-embedding` de llama.cpp.
- Latencia y throughput: el autor reporta 2,3x-5,0x mas rapido que PyTorch fp32 por secuencia y 2,0x-3,5x con lote de 8, sobre un Core Ultra 7 265K a 18 hilos; no se publican latencias absolutas.

## Comparativa con modelos similares

No se dispone de datos de modelos alternativos en la informacion proporcionada para comparar con cifras. Como referencia estructural, dentro del propio catalogo del autor existen variantes del encoder NexteraBERTv2 de distinto tamano (extratiny, small, base) y el modelo sin cuantizar RikkaBotan/NexteraBERTv2-tiny-qnli, pero no hay benchmarks comparativos publicados frente a otros encoders como DeBERTa o MiniLM.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-qnli-gguf | 34,19 M | No disponible | CC BY-SA 4.0 | GGUF (runtime propio) | Hugging Face |
| NexteraBERTv2-tiny-qnli (base sin cuantizar) | 34,19 M | No disponible | CC BY-SA 4.0 | PyTorch (no disponible en detalle) | Hugging Face |
| Otros encoders comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- Es un modelo discriminativo: no genera texto ni razona de forma general; usarlo fuera de clasificacion de secuencias no produce resultados utiles.
- Riesgo de alucinacion bajo por ser un clasificador, pero las decisiones pueden ser erroneas en pares ambiguos o fuera de dominio; conviene calibrar con datos propios.
- La licencia CC BY-SA 4.0 exige atribucion y compartir igual (share-alike) las obras derivadas; es restrictiva para uso comercial propietario.
- Los ficheros GGUF no cargan en llama.cpp, Ollama, vLLM ni TGI; es obligatorio usar el runtime C++ de NexteraBERTv2.cpp o descomprimir a PyTorch, con las implicaciones de mantenimiento de un proyecto pequeno.
- La longitud de contexto no esta documentada; la documentacion de la cuantizacion indica 500 ejemplos de validacion con posiciones enmascaradas, pero no se especifica la ventana maxima.
- El numero de descargas (410) y la ausencia de likes o de terceros que reporten uso real sugieren un proyecto con validacion externa limitada.
- Los tipos cuantizados comparten kernel int8, por lo que no hay ventaja de velocidad entre ellos: solo cambia el tamano y la precision (Q4_K_M pierde hasta 1,3 puntos frente a fp32).

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qnli
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencias: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X (Twitter) del autor: https://twitter.com/peony__snow
