# RikkaBotan/NexteraBERTv2-tiny-sst2-gguf

## Resumen

NexteraBERTv2-tiny-sst2-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-tiny-sst2, un encoder afinado sobre SST-2 (analisis de sentimiento en ingles). Lo publica RikkaBotan, investigador independiente, y el proceso de cuantizacion se realiza con su propio runtime, NexteraBERTv2.cpp.

El modelo tiene 34.191.124 parametros en pesos completos y se distribuye en seis ficheros autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) con cuantizaciones desde F32 (133.9 MiB) hasta Q4_K_M (28.8 MiB). Su relevancia practica esta en que permite ejecutar inferencia de un encoder de clasificacion en CPU sin PyTorch, con un kernel int8 que acelera entre 2,3x y 5,0x respecto a PyTorch fp32 en una sola secuencia.

Un detalle critico: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no conoce esta arquitectura, por lo que no cargan en `llama-server` ni `llama-embedding`; solo funcionan con el runtime C++ de NexteraBERTv2.cpp o su binding de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NexteraBERTv2), modelo de clasificacion de secuencias |
| Parametros totales | 34.191.124 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor propio con pesos, hiperparametros, tokenizador y cabeza) |

## Arquitectura y entrenamiento

NexteraBERTv2-tiny es un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias. La model card no detalla la profundidad, el numero de cabezas, la dimension oculta ni el regimen de preentrenamiento. Si se indica que el modelo base es RikkaBotan/NexteraBERTv2-tiny-sst2 y que la version GGUF es una cuantizacion directa de sus pesos, sin reentrenamiento.

En la cuantizacion solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings. Norms, kernels de convolucion, biases y otros tensores pequenos permanecen en float32. Las cuantizaciones K requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano (regla de llama.cpp). El runtime C++ ademas cuantiza las activaciones a 8 bits para los tipos cuantizados, y todos los tipos comparten el mismo kernel int8, por lo que el tipo solo cambia tamano y precision, no velocidad.

## Capacidades

- Clasificacion de texto en ingles, en particular analisis de sentimiento binario al estar afinado sobre SST-2.
- Inferencia exclusivamente en CPU mediante el runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin necesidad de PyTorch.
- Carga de ficheros autocontenidos: pesos, hiperparametros, tokenizador y cabeza en un unico `.gguf`.
- Posibilidad de descuantizar y cargar en el modelo PyTorch original mediante `python/nexterabert_v2_gguf.py`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder discriminativo.

## Casos de uso

- Analisis de sentimiento de resenas y opiniones en ingles: el modelo devuelve logits de clasificacion binaria directamente sobre cada texto, con 92,6-92,8 de accuracy en validacion segun la cuantizacion.
- Moderacion de contenido ligera en CPU: al ocupar entre 28,8 MiB (Q4_K_M) y 133,9 MiB (F32), puede desplegarse en servidores sin GPU para filtrar comentarios o titulares en tiempo real.
- Etiquetado masivo de corpus: con inferencia por lotes (2,0x-3,5x mas rapida que PyTorch fp32 con batch 8 en Q4_K_M) resulta adecuado para clasificar grandes volumenes de texto en pipelines offline.
- Servicio de inferencia embebido en aplicaciones de escritorio o edge: el runtime C++ no requiere PyTorch y puede integrarse como libreria binaria en herramientas locales.
- Clasificacion previa en pipelines de NLP mas complejos: filtrar o enrutar textos por polaridad antes de pasarlos a un LLM generativo, reduciendo coste computacional.
- Prototipado de investigacion sobre cuantizacion de encoders: los ficheros permiten comparar precision frente a fp32 (acuerdo del 99,6% en Q4_K_M y 100% en Q8_0) y medir latencia con el kernel int8.

## Benchmarks y rendimiento

Accuracy de validacion sobre SST-2 (500 ejemplos, posiciones enmascaradas para el encoder) y fidelidad frente a fp32:

| Fichero | Accuracy | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 92,60 | - | - |
| F32 | 92,60 | 100,00 | 1,0000 |
| F16 | 92,60 | 100,00 | 1,0000 |
| Q8_0 | 92,60 | 100,00 | 0,9999 |
| Q6_K | 92,60 | 100,00 | 0,9999 |
| Q5_K_M | 92,80 | 99,80 | 0,9955 |
| Q4_K_M | 92,60 | 99,60 | 0,9951 |

Latencia en CPU (Core Ultra 7 265K, 18 hilos) medida sobre encoders en ingles extratiny/small/base: Q4_K_M en el runtime C++ es 2,3x-5,0x mas rapido que PyTorch fp32 con una sola secuencia y 2,0x-3,5x con batch 8. La model card no publica resultados de MMLU, HumanEval ni GSM8K, que no aplican a un encoder de clasificacion.

## Requisitos de hardware

- VRAM: no aplica; el runtime C++ ejecuta en CPU. El peso en disco va de 28,8 MiB (Q4_K_M) a 133,9 MiB (F32).
- GPU recomendadas: no disponible; el soporte documentado es unicamente CPU.
- Cabe en cualquier equipo consumer: cualquier CPU x86 con soporte int8 puede ejecutar los ficheros cuantizados; la medicion de referencia usa un Core Ultra 7 265K con 18 hilos.
- Opciones de despliegue: `nexterabertv2-cli` o el binding Python `nexterabertv2_cpp` de NexteraBERTv2.cpp; tambien carga en PyTorch tras descurantizar con `nexterabert_v2_gguf.py` (mas lento). No funciona en llama.cpp, `llama-server` ni `llama-embedding`.
- Latencia y throughput: Q4_K_M en C++ es 2,3x-5,0x mas rapido que PyTorch fp32 en una secuencia y 2,0x-3,5x con batch 8; todos los tipos cuantizados corren a la misma velocidad por compartir kernel int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-sst2-gguf | 34,2 M | No disponible | 92,6-92,8 | MIT | GGUF, runtime NexteraBERTv2.cpp (CPU) |
| RikkaBotan/NexteraBERTv2-tiny-sst2 | 34,2 M | No disponible | No disponible en la informacion proporcionada | MIT | PyTorch |
| DistilBERT-base finetuned SST-2 (referencia de la categoria) | ~66 M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 | PyTorch / ONNX |
| BERT-tiny finetuned SST-2 (referencia de la categoria) | ~4,4 M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 | PyTorch |

La comparativa con alternativas externas no puede completarse con datos verificados: la informacion disponible solo proporciona cifras del modelo base y de sus cuantizaciones.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- Es un modelo de clasificacion binaria afinado en SST-2; no genera texto ni responde instrucciones, y no debe usarse fuera de tareas de clasificacion.
- Riesgo de alucinacion no aplica como tal, pero si de predicciones erroneas fuera de la distribucion de SST-2 (resenas de cine); generalizacion a otros dominios no documentada.
- Los ficheros GGUF no cargan en llama.cpp ni en sus servidores; intentar usarlos con esas herramientas falla silenciosamente o con error de arquitectura.
- La cuantizacion Q4_K_M introduce una perdida medible de fidelidad (coseno 0,9951, acuerdo 99,6%), aceptable para clasificacion pero no despreciable en tareas sensibles.
- Licencia MIT permite uso comercial, pero conviene revisar la model card del modelo base para condicionamientos adicionales sobre los datos de entrenamiento.
- No hay informacion sobre sesgos, longitud maxima de contexto ni soporte de lotes grandes en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-sst2-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-sst2
- Runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Twitter del autor: https://twitter.com/peony__snow
