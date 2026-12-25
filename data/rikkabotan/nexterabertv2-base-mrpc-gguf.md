# RikkaBotan/NexteraBERTv2-base-mrpc-gguf

## Resumen
NexteraBERTv2-base-mrpc-gguf es la conversion a formato GGUF de NexteraBERTv2-base-mrpc, un modelo encoder de arquitectura NexteraBERTv2 afinado para clasificacion de secuencias (tarea MRPC, tarea de parafraseo de GLUE). Lo publica el investigador independiente RikkaBotan dentro del ecosistema de su propio runtime C++ (NexteraBERTv2.cpp), que ejecuta estos ficheros en CPU sin dependencias de PyTorch.

El paquete quirurgico de este repositorio no es el modelo base sino la distribucion empaquetada: cada fichero GGUF incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion, en seis variantes de precision (F32 a Q4_K_M). Con 128.751.832 parametros y un repo de 1,2 GB, esta pensado para quien necesita inferencia de clasificacion con huella minima (hasta 90,6 MiB en Q4_K_M) y baja latencia en CPU.

Es relevante porque demuestra un caso atipico en GGUF: los ficheros son compatibles con el contenedor de llama.cpp pero no con su runtime, lo que exige un ejecutable propio. Ademas de despliegue embebido o en maquinas sin GPU, sirve como muestra para quien quiera construir pipelines de cuantizacion con GGML para arquitecturas custom.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT; arquitectura custom) |
| Parametros totales | 128.751.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

Tamanos por fichero: F32 494,6 MiB; F16 250,1 MiB; Q8_0 135,4 MiB; Q6_K 111,9 MiB; Q5_K_M 101,0 MiB; Q4_K_M 90,6 MiB. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas multiplo de 256 pesos; el resto usan el tipo uniforme mas cercano (regla de llama.cpp).

## Arquitectura y entrenamiento
Se trata de un encoder de tipo BERT con cabeza de clasificacion de secuencias, afinado sobre la tarea MRPC. El modelo original es NexteraBERTv2-base-mrpc; este repositorio es su conversion cuantizada a GGUF generado con NexteraBERTv2.cpp, por lo que no aporta un entrenamiento nuevo: el proceso se limita a cuantizar pesos y empaquetarlos en GGUF junto con hiperparametros, tokenizador y cabeza.

No hay detalles en la model card sobre datos de entrenamiento originales, numero de tokens, composicion del corpus, ni sobre si se aplico RLHF o DPO en el afinado. La unica informacion evaluativa disponible es la fidelidad de cuantizacion frente al modelo en fp32, medida en 408 ejemplos de validacion mediante F1, porcentaje de acuerdo y similitud coseno.

## Capacidades
- Clasificacion de pares de oraciones y clasificacion de secuencias individuales (tarea MRPC / parafraseo).
- Devuelve logits bruto sobre la cabeza de clasificacion (`model.logits("frase 1", "frase 2")`).
- Ejecucion en CPU con runtime C++ propio, sin PyTorch.
- Kernels int8 para los tipos cuantizados.
- Inferencia con cuantizacion de activaciones a 8 bits en los tipos cuantizados (segun la model card, desviacion de hasta 0,4 puntos F1 en Q8_0 y 1,3 en Q4_K_M frente a fp32).
- Modelo monolingue en ingles; no soporta generacion de texto, chat, tool calling, agentes ni razonamiento multi-paso.
- No hay modo thinking ni capacidades de vision o audio.

## Casos de uso
- Deteccion de parafraseo en un pipeline de deduplicacion de textos: clasificar pares de frases y umbrales de logits para descartar duplicados, con 90,6 MiB en Q4_K_M y sin GPU.
- Filtro de preguntas repetidas en un foro o documentacion: clasificacion binaria de pares (pregunta entrante frente a FAQ), con inferencia en CPU.
- Normalizacion de pares en un sistema de QA: verificar si la pregunta reformulada mantiene la misma intencion que la original antes de consultar el indice.
- Servicio de clasificacion embebido en un contenedor pequeno o en una Raspberry/edge: el runtime C++ no precisa PyTorch y consume poca memoria, util para deployments con restricciones de imagen.
- Clasificacion por lotes offline (batch de 8 y superiores): los datos de la model card indican que Q4_K_M en C++ es 2,0x-3,5x mas rapido que PyTorch fp32 con lote de 8, adecuado para reprocesar corpus.
- Modulo de validacion de de-dup en un pipeline de ingesta de datos de entrenamiento: inferencia local para marcar pares casi duplicados antes de pasar el dataset a entrenamiento.
- Prototipado de investigacion sobre cuantizacion GGML: servir como referencia para validar cuantizaciones con F1, acuerdo y coseno frente a fp32.

## Benchmarks y rendimiento
Fidelidad de cuantizacion frente a PyTorch fp32 (408 ejemplos de validacion; F1 multiplicado por 100; coseno y acuerdo en escala 0-100):

| Fichero | F1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 94,04 | - | - |
| F32 | 94,04 | 100,00 | 1,0000 |
| F16 | 94,04 | 100,00 | 1,0000 |
| Q8_0 | 94,20 | 99,75 | 0,9998 |
| Q6_K | 94,20 | 99,75 | 0,9979 |
| Q5_K_M | 94,04 | 99,02 | 0,9980 |
| Q4_K_M | 94,01 | 99,51 | 0,9961 |

Velocidad: en una Core Ultra 7 265K a 18 hilos, Q4_K_M en el runtime C++ es 2,3x-5,0x mas rapido que el modelo fp32 en PyTorch (secuencia individual) y 2,0x-3,5x para lote de 8. Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8; el tipo solo cambia tamano y precision. No se han publicado resultados de benchmarks en la informacion disponible (no consta MMLU, GLUE global ni HumanEval).

## Requisitos de hardware
- Memoria: el fichero Q4_K_M ocupa 90,6 MiB; F32 ocupa 494,6 MiB. El pico de memoria en ejecucion es ligeramente superior al tamano del fichero por activaciones y buffers.
- CPU: disenado para CPU; el rendimiento reportado es en Core Ultra 7 265K a 18 hilos. No hay mediciones publicadas de GPU.
- GPU: no se han documentado kernels CUDA/Metal para este runtime; no hay GPUs recomendadas.
- Cabe en cualquier equipo consumer, incluso en un portatil modesto o en un contenedor de memoria pequeña, dado el tamano en Q4_K_M.
- Despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o binding Python `nexterabertv2_cpp`). No carga en `llama-server` ni `llama-embedding`, porque llama.cpp no conoce esta arquitectura. Tambien hay un script `python/nexterabert_v2_gguf.py` para cargar en PyTorch (decuantizando, sin ganancia de velocidad).
- Latencia: la model card incluye una grafica de latencia (enlace de asset en el repositorio de NexteraBERTv2.cpp); no se proporcionan cifras absolutas en el texto.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye alternativas comparables en la misma categoria (clasificadores encoder MRPC cuantizados a GGUF con runtime custom). Las metricas de la model card solo comparan sus propios formatos entre si frente a fp32.

## Limitaciones y advertencias
- Solo ingles; no hay soporte multilingue ni castellano.
- Ventana de contexto no documentada en la informacion disponible.
- Tareanfocada aclasificacion de pares (MRPC); no se puede usar como generador ni como modelo de embeddings general.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios fuera del parafraseo de MRPC.
- No es compatible con llama.cpp ni con runtimes GGUF genericos; requiere NexteraBERTv2.cpp.
- La cuantizacion de activaciones a 8 bits en el runtime C++ puede introducir desviaciones de hasta 1,3 puntos de F1 en Q4_K_M.
- Licencia MIT: permite uso comercial, pero conviene revisar los terminos del modelo base (NexteraBERTv2-base-mrpc, tambien MIT) y del runtime (NexteraBERTv2.cpp) para el despliegue en productos.
- Sin descargas masivas ni comunidad: 475 descargas y 0 likes en el momento de la ficha; soporte y mantenimiento limitados.
- El repo tiene 1,2 GB para 128 millones de parametros porque incluye seis variantes; no hay que descargar el repo completo si solo se usa una.

## Enlaces
- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-mrpc-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-mrpc
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
