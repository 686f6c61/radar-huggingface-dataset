# RikkaBotan/NexteraBERTv2-small-mnli-gguf

## Resumen
NexteraBERTv2-small-mnli-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias NexteraBERTv2-small-mnli, desarrollado por RikkaBotan (investigador independiente japones). El modelo original es un encoder afinado sobre la tarea MNLI (inferencia de lenguaje natural multigenero) y este repositorio distribuye seis ficheros GGUF autocontenidos: pesos, hiperparametros, tokenizador y cabeza de clasificacion en un solo contenedor.

La relevancia principal es operativa: los ficheros emplean el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura NexteraBERTv2 no es conocida por llama.cpp, por lo que requieren el runtime C++ propio (NexteraBERTv2.cpp) ejecutandose en CPU. Con 62 millones de parametros totales, la version Q4_K_M ocupa solo 44,2 MiB, lo que permite inferencia de clasificacion en cualquier maquina sin PyTorch ni GPU.

Su uso previsto es la clasificacion de pares de frases (entailment, neutral, contradiction) en ingles, con las mismas condiciones de licencia que el modelo base (cc-by-sa-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (NexteraBERTv2), con cabeza de clasificacion de secuencias (MNLI) |
| Parametros totales | 62.002.713 |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; pesos, hiperparametros, tokenizador y cabeza en un solo fichero) |

Tamano de los ficheros:

| Fichero | Tipo | Tamano |
|---|---|---:|
| NexteraBERTv2-small-mnli-F32.gguf | F32 | 240,0 MiB |
| NexteraBERTv2-small-mnli-F16.gguf | F16 | 122,3 MiB |
| NexteraBERTv2-small-mnli-Q8_0.gguf | Q8_0 | 67,1 MiB |
| NexteraBERTv2-small-mnli-Q6_K.gguf | Q6_K | 55,3 MiB |
| NexteraBERTv2-small-mnli-Q5_K_M.gguf | Q5_K_M | 49,6 MiB |
| NexteraBERTv2-small-mnli-Q4_K_M.gguf | Q4_K_M | 44,2 MiB |

## Arquitectura y entrenamiento
Se trata de un encoder tipo transformer afinado para clasificacion de secuencias sobre la tarea MNLI. En la cuantizacion solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas con un numero de pesos multiplo de 256, y en el resto de filas se aplica el tipo uniforme mas cercano (la misma regla de llama.cpp).

Los detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF/DPO u otras tecnicas) no estan disponibles en la informacion proporcionada. La cuantizacion se realizo con la herramienta NexteraBERTv2.cpp y se evaluo descomprimiendo cada fichero y ejecutandolo en el mismo modelo PyTorch original, de modo que la unica diferencia medida es la cuantizacion de pesos; el runtime C++ aplica ademas cuantizacion de activaciones a 8 bits en los tipos cuantizados.

## Capacidades
- Clasificacion de secuencias de texto en ingles, con la cabeza MNLI del modelo base.
- Entrada de pares de frases: el metodo `logits` acepta dos frases (o una sola si se omite la segunda), permitiendo tareas de inferencia natural (entailment, neutral, contradiction) o clasificacion simple.
- Inferencia en CPU sin PyTorch mediante el runtime C++ `nexterabertv2-cli` o su binding de Python (`nexterabertv2_cpp`).
- Kernel int8 compartido por todos los tipos cuantizados, por lo que todos corren a la misma velocidad y el tipo solo afecta a tamano y precision.
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py` (descomprime los pesos; no acelera la inferencia).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido (es un encoder de clasificacion).

## Casos de uso
- Filtrado de pares de premisa-hipotesis en pipelines de NLI: el modelo evalua si una hipotesis se deduce de una premisa en ingles, util para etapas de preprocesado y anotacion masiva en CPU.
- Deteccion de contradicciones en bases de conocimiento: dado un par de afirmaciones extraidas de documentos, se clasifican como compatibles o contradictorias antes de fusionarlas.
- Moderacion de revisiones y reseyas: clasificar la relacion semantica entre un comentario y una afirmacion de referencia para detectar inconsistencias.
- Deduplicacion semantica de articulos breves: el modelo compara titulares o frases cortas para distinguir duplicados de variantes no equivalentes.
- Evaluacion de consistencia en generacion aumentada (RAG): comprobar si una respuesta candidata es una consecuencia o una contradiccion respecto al fragmento recuperado que respalda la respuesta.
- Despliegue embebido en entornos sin GPU: con 44,2 MiB en Q4_K_M y un kernel int8 en CPU, cabe en contenedores ligeros, servidores modestos o dispositivos edge para clasificar flujos continuos de pares de frases.
- Prototipado rapido en investigacion: usar Q8_0 o Q4_K_M para validar hipotesis de NLI sin instalar el stack de PyTorch, y recurrir a F32 para resultados de referencia sin perdida medible frente al modelo original.

## Benchmarks y rendimiento
Evaluacion de precision frente al modelo fp32 original (500 ejemplos de validacion; precision y acuerdo expresados sobre 100, coseno sin escalar):

| Modelo | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 85,40 | - | - |
| F32 | 85,40 | 100,00 | 1,0000 |
| F16 | 85,40 | 100,00 | 1,0000 |
| Q8_0 | 85,40 | 99,80 | 1,0000 |
| Q6_K | 85,20 | 99,60 | 0,9997 |
| Q5_K_M | 85,40 | 99,20 | 0,9993 |
| Q4_K_M | 84,80 | 99,00 | 0,9979 |

Rendimiento (latencia de una secuencia en CPU, Core Ultra 7 265K con 18 hilos, modelos encoder en ingles de tamano extratiny, small y base): Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32, y entre 2,0 y 3,5 veces mas rapido con un lote de 8. Todos los tipos cuantizados tienen la misma velocidad en el runtime C++ al compartir el kernel int8.

No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a un encoder de clasificacion de 62 millones de parametros.

## Requisitos de hardware
- Inferencia en CPU: no requiere GPU ni PyTorch. Cualquier CPU moderna sirve; las mediciones del autor se hicieron con un Core Ultra 7 265K (18 hilos).
- Huella en disco y memoria: 240,0 MiB (F32), 122,3 MiB (F16), 67,1 MiB (Q8_0), 55,3 MiB (Q6_K), 49,6 MiB (Q5_K_M) y 44,2 MiB (Q4_K_M).
- VRAM estimada: no disponible explicitamente; al ser un modelo de 62 millones de parametros, cualquier GPU consumer (por ejemplo, una RTX 4090) alojaria incluso la version F32 con margen sobrado, segun el tamano de los ficheros.
- GPU recomendadas: no disponibles; el runtime documentado es CPU.
- Compatibilidad de despliegue: el modelo NO carga en `llama-server` ni `llama-embedding` (llama.cpp desconoce la arquitectura). Se ejecuta con `nexterabertv2-cli` o el binding Python `nexterabertv2_cpp` compilados desde el repositorio NexteraBERTv2.cpp. La carga en PyTorch esta disponible via `python/nexterabert_v2_gguf.py` (descomprimiendo pesos).
- Latencia y throughput: el autor reporta las comparativas relativas indicadas en la seccion de benchmarks; no se publican valores absolutos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / runtime | Licencia | Observaciones |
|---|---|---|---|---|---|
| NexteraBERTv2-small-mnli-gguf (este) | 62.002.713 | en | GGUF / runtime C++ NexteraBERTv2.cpp y PyTorch | cc-by-sa-4.0 | Encoder MNLI cuantizado, inferencia CPU int8 |
| RikkaBotan/NexteraBERTv2-small-mnli | 62.002.713 (pesos completos) | en | safetensors / PyTorch | cc-by-sa-4.0 | Modelo base original sin cuantizar; referencia de precision (85,40) |
| Otros encoders NLI en GGUF (por ejemplo, familia BERT small) | No disponible | Ingles | GGUF estandar compatible con llama.cpp | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias
- Solo soporta ingles; no hay cobertura multilingue.
- Al ser un encoder de clasificacion afinado en MNLI, no genera texto ni sigue instrucciones; sus salidas son logits de clasificacion.
- La longitud maxima de contexto no esta documentada en la informacion proporcionada.
- La cuantizacion Q4_K_M reduce la precision 0,60 puntos frente a fp32 (84,80 frente a 85,40) en la validacion reportada; para tareas sensibles conviene Q8_0 o F32.
- La licencia cc-by-sa-4.0 es copyleft de atribucion y comparticion bajo la misma licencia: su uso en productos o derivados requiere cumplir ambas condiciones, lo que puede restringir el uso comercial.
- No funciona con llama.cpp ni con ecosistemas basados en el (llama-server, llama-embedding, Ollama o vLLM); es necesario compilar y usar el runtime especifico NexteraBERTv2.cpp, lo que incrementa el coste de mantenimiento en produccion.
- Los benchmarks corresponden a una evaluacion de validacion de 500 ejemplos; no hay resultados publicados en estandares independientes para esta ficha.
- Fotocopia del autor sobre su persona y red social en la model card; sin impacto tecnico, pero conviene notar que el proyecto es individual, sin gobernanza corporativa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mnli
- Runtime C++ y cuantizador: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil X/Twitter del autor: https://twitter.com/peony__snow
