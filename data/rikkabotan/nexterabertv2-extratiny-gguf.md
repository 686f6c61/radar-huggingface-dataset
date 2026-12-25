# RikkaBotan/NexteraBERTv2-extratiny-gguf

## Resumen
NexteraBERTv2-extratiny-gguf es la version cuantizada en formato GGUF del encoder RikkaBotan/NexteraBERTv2-extratiny, un modelo de tipo BERT preentrenado con cabeza de masked language modeling (MLM) y funcionamiento solo como encoder. Lo publica RikkaBotan, investigador independiente, y esta pensado para ejecucion en CPU sin PyTorch mediante el runtime C++ propietario NexteraBERTv2.cpp.

El modelo tiene 19.607.762 parametros y se distribuye en seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizador y cabeza MLM) que van de 78,2 MiB en F32 a 15,7 MiB en Q4_K_M. Aunque usa el contenedor GGUF y los tipos de cuantizacion de ggml, no es compatible con llama.cpp: no carga en `llama-server` ni `llama-embedding`, y requiere `nexterabertv2-cli` o su binding de Python.

Su relevancia es practica: demuestra un flujo de cuantizacion para encoders pequenos con kernel int8 en CPU, con una perdida de precision medida frente a fp32 (Q8_0 dentro de 0,4 puntos y Q4_K_M dentro de 1,3) y una aceleracion de 2,3x a 5,0x respecto a PyTorch fp32 en una sola secuencia. Es un modelo solo en ingles y de licencia MIT, orientado a tareas de fill-mask y embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabeza MLM (arquitectura propia `nexterabert_v2`); detalles internos de capas y atencion no disponibles |
| Parametros totales | 19.607.762 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), un fichero autocontenido por cuantizacion |

Detalle de los ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---|
| `NexteraBERTv2-extratiny-F32.gguf` | F32 | sin cuantizar | 78,2 MiB |
| `NexteraBERTv2-extratiny-F16.gguf` | F16 | media precision | 41,1 MiB |
| `NexteraBERTv2-extratiny-Q8_0.gguf` | Q8_0 | 8 bits | 23,7 MiB |
| `NexteraBERTv2-extratiny-Q6_K.gguf` | Q6_K | 6 bits | 19,7 MiB |
| `NexteraBERTv2-extratiny-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 17,6 MiB |
| `NexteraBERTv2-extratiny-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 15,7 MiB |

## Arquitectura y entrenamiento
El modelo es un encoder de tipo BERT con cabeza de masked language modeling, derivado de NexteraBERTv2-extratiny y cuantizado con NexteraBERTv2.cpp. El autor no detalla en la model card el numero de capas, dimensiones ocultas, cabezas de atencion ni los datos de preentrenamiento (tokens, composicion del corpus o si hubo RLHF/DPO), por lo que esos datos se consideran no disponibles. El modelo solo trabaja en modo encoder y no genera texto autoregresivamente.

La innovacion tecnica destacable es el pipeline de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normalizaciones, kernels de convolucion, biases y tensores pequenos permanecen en float32. Los tipos K exigen filas multiples de 256 pesos y, en su defecto, se aplica la regla de llama.cpp de usar el tipo uniforme mas cercano. En ejecucion, el runtime C++ cuantiza tambien las activaciones de los tipos cuantizados a 8 bits, y todos los tipos cuantizados comparten kernel int8, por lo que su velocidad es identica y el tipo solo altera tamano en disco y precision. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Relleno de mascaras (fill-mask) con lista de candidatos principales por posicion `[MASK]`.
- Extraccion de embeddings por texto con mean-pooling y normalizacion L2.
- Codificacion de frases para similitud y recuperacion semantica.
- Ejecucion en CPU con el runtime C++ `nexterabertv2-cli` o su binding de Python, sin PyTorch.
- Inferencia con kernel int8 en los tipos cuantizados.
- Aplicaciones de clasificacion derivadas de embeddings o de la cabeza MLM, segun el uso previsto por el desarrollador.
- No soporta generacion autoregresiva, tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de vision, audio ni modo de razonamiento tipo think.
- Multilingue: no, solo ingles.

## Casos de uso
- Relleno de huecos en textos tecnicos en ingles: dado un fragmento como "The capital of France is [MASK].", el modelo devuelve los candidatos mas probables por posicion de mascara; es adecuado por su cabeza MLM nativa y su coste de ejecucion minimo en CPU.
- Busqueda semantica y deduplicacion en corpus pequenos: `encode()` devuelve embeddings mean-pooled y normalizados en L2, utiles para indexar documentos y detectar duplicados sin GPU ni PyTorch.
- Clasificacion de texto mediante embeddings congelados: se usan los embeddings como caracteristicas de entrada para un clasificador ligero (regresion logistica o SVM) en tareas de etiquetado en ingles.
- Inferencia en entornos restringidos sin Python ni PyTorch: los ficheros GGUF de 15,7 a 23,7 MiB, junto a `nexterabertv2-cli`, encajan en contenedores pequenos, sistemas embebidos o CI de CPU donde PyTorch no es viable.
- Prototipado de NLP en investigacion: el formato permite comparar cuantizaciones con control de precision, ya que la model card publica la concordancia frente a fp32 por tipo (de 99,93 en F16 a 82,41 en Q4_K_M).
- Simulacion de eevaluacion rapida de modelos de codificacion: la latencia de Q4_K_M en el runtime C++ es 2,3x a 5,0x menor que PyTorch fp32 en una secuencia y 2,0x a 3,5x en lotes de 8, lo que permite procesar grandes lotes de texto en servidores sin GPU.
- Control de calidad textual: comprobacion de frases con mascara generadas automaticamente para detectar incoherencias en plantillas de generacion de texto en ingles.

## Benchmarks y rendimiento
La model card publica resultados de precision de cuantizacion sobre 1370 ejemplos de validacion (posiciones enmascaradas de un encoder), comparando cada fichero des de cuantizado ejecutado en el mismo modelo PyTorch:

| Modelo / fichero | Tipo | MLM top-1 | Concordancia con fp32 | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | referencia | 37,30 | - | - |
| NexteraBERTv2-extratiny | F32 | 37,30 | 99,85 | 1,0000 |
| NexteraBERTv2-extratiny | F16 | 37,37 | 99,93 | 1,0000 |
| NexteraBERTv2-extratiny | Q8_0 | 37,15 | 98,25 | 0,9998 |
| NexteraBERTv2-extratiny | Q6_K | 37,30 | 92,85 | 0,9980 |
| NexteraBERTv2-extratiny | Q5_K_M | 37,30 | 90,73 | 0,9966 |
| NexteraBERTv2-extratiny | Q4_K_M | 35,84 | 82,41 | 0,9911 |

No se han publicados resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE, SQuAD) en la informacion disponible. Tampoco hay comparativa con modelos de la misma categoria. En velocidad, la model card indica que Q4_K_M en el runtime C++ es 2,3x a 5,0x mas rapido que PyTorch fp32 en una secuencia (Core Ultra 7 265K, 18 hilos) y 2,0x a 3,5x en lotes de 8; todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8.

## Requisitos de hardware
- VRAM: no aplica mientras se use el runtime C++ en CPU; al cargar des de cuantizado en PyTorch, el uso de memoria ronda los 78,2 MiB de F32 mas el overhead de PyTorch.
- GPU recomendadas: no se publican requisitos ni soporte de GPU; el runtime C++ descrito se ejecuta en CPU con int8.
- Consumer GPU: no es necesario este modelo para caber en GPU; el fichero Q4_K_M (15,7 MiB) y el F32 (78,2 MiB) caben en cualquier memoria de sistema o GPU consumer.
- Opciones de despliegue: runtime C++ propio `nexterabertv2-cli` y binding de Python `nexterabertv2_cpp`; tambien `python/nexterabert_v2_gguf.py` para cargar des de cuantizado en PyTorch. No es compatible con vLLM, llama.cpp, `llama-server`, `llama-embedding`, Ollama ni TGI.
- Latencia y throughput: con Q4_K_M en C++ se reporta 2,3x a 5,0x menos latencia que PyTorch fp32 con una secuencia y 2,0x a 3,5x con lote de 8, medido en Core Ultra 7 265K con 18 hilos. No se publican valores absolutos de latencia ni throughput (tokens/s).

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de modelos comparables con los que contrastar este encoder (mismo tamano o misma tarea). Por tanto, la comparativa se marca como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-gguf | 19.607.762 | no disponible | MLM top-1 37,30 en fp32 / 37,15 en Q8_0 / 35,84 en Q4_K_M | MIT | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Compatibilidad: no carga en `llama-server` ni `llama-embedding`; requiere el runtime C++ NexteraBERTv2.cpp. Usar GGUF no implica compatibilidad con llama.cpp.
- Solo ingles: el campo `language` declara unicamente `en`; no hay evidencia de uso correcto en castellano.
- Solo encoder: no genera texto libre ni ejecuta tareas de razonamiento o agentes; la funcionalidad se limita a fill-mask y embeddings.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, lo que no implica ausencia de ellos en un modelo preentrenado con corpus no descrito.
- Alucinacion: el riesgo en fill-mask se traduce en candidatos erroneos; la model card no aporta tasas de error por tipo de texto.
- Precision: Q4_K_M reduce el MLM top-1 de 37,30 a 35,84 y la concordancia con fp32 al 82,41%; Q8_0 mantiene 37,15 con un 98,25% de concordancia.
- Cuantizacion de activaciones: el runtime C++ cuantiza las activaciones de los tipos cuantizados a 8 bits, por lo que los resultados en produccion pueden diferir de la evaluacion solo de pesos.
- Licencia MIT: no se indican restricciones comerciales adicionales; la model card remite a la del modelo base para el razonamiento de la licencia.
- Estabilidad del runtime: el proyecto es un runtime C++ propio del autor y no se documentan pruebas de produccion ni mantenimiento a largo plazo mas alla de las fechas de publicacion y actualizacion del repositorio (18 y 24 de diciembre de 2026).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny
- Repositorio runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Modelo relacionado citado en la model card: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en
