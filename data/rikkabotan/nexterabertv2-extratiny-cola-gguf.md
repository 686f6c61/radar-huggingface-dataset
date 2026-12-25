# RikkaBotan/NexteraBERTv2-extratiny-cola-gguf

## Resumen

NexteraBERTv2-extratiny-cola-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-extratiny-cola, un modelo encoder de clasificacion de secuencias ajustado por RikkaBotan sobre la arquitectura propietaria NexteraBERTv2. Con 19.558.420 parametros, es un encoder muy pequeno pensado para tareas de clasificacion de texto en ingles, distribuido en seis variantes de cuantizacion que van de F32 (78 MiB) a Q4_K_M (15,5 MiB).

Su relevancia tecnica no esta en el rendimiento bruto sino en el runtime: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no conoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. En su lugar se ejecutan en CPU mediante el runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin necesidad de PyTorch, con kernels int8 que reportan entre 2,3x y 5,0x menos latencia que PyTorch fp32 para una secuencia.

Es un caso pratico de despliegue de encoders ligeros en entornos sin GPU y sin stack de Python pesado, con precision documentada frente al modelo original (MCC de 60,90 en fp32 y 57,08 en Q4_K_M sobre 500 ejemplos de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder, tarea de clasificacion de secuencias) |
| Parametros totales | 19.558.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; pesos, hiperparametros, tokenizer y cabeza en un unico fichero) |

Tabla de ficheros publicados:

| Fichero | Tipo | Peso | Tamano |
|---|---|---:|---:|
| `NexteraBERTv2-extratiny-cola-F32.gguf` | F32 | sin cuantizar | 78,0 MiB |
| `NexteraBERTv2-extratiny-cola-F16.gguf` | F16 | media precision | 40,9 MiB |
| `NexteraBERTv2-extratiny-cola-Q8_0.gguf` | Q8_0 | 8 bits | 23,6 MiB |
| `NexteraBERTv2-extratiny-cola-Q6_K.gguf` | Q6_K | 6 bits | 19,5 MiB |
| `NexteraBERTv2-extratiny-cola-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 17,4 MiB |
| `NexteraBERTv2-extratiny-cola-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 15,5 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, ajustado para clasificacion de secuencias. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en coma flotante de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se documenta la longitud de contexto ni innovaciones como decodificacion especulativa o atencion lineal. El elemento tecnico distintivo es el runtime: las activaciones de los tipos cuantizados se cuantizan tambien a 8 bits en el runtime C++, y todos los tipos cuantizados comparten el mismo kernel int8, de modo que la variante elegida solo afecta al tamano en disco y a la precision, no a la velocidad.

## Capacidades

- Clasificacion de texto y de secuencias en ingles (clasificacion de una o dos frases: la firma `logits("first sentence", "second sentence")` admite la segunda frase u omitirla).
- Inferencia en CPU sin PyTorch mediante el runtime C++ de NexteraBERTv2.cpp o su binding de Python.
- Carga autocontenida en un solo fichero: pesos, hiperparametros, tokenizer y cabeza del modelo.
- Ejecucion con precision configurable segun la variante GGUF elegida (de F32 a Q4_K_M).
- No dispone de generacion de texto: es un encoder con cabeza de clasificacion.
- No se documentan tool calling, capacidades de agente, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multilingues fuera del ingles ni capacidades de vision o audio.

## Casos de uso

- Clasificacion de texto en microservicios sin GPU: el modelo ocupa entre 15,5 y 23,6 MiB en Q4_K_M o Q8_0, cabe comodamente en CPU y se sirve con `nexterabertv2-cli` o el binding de Python sin arrastrar un stack de PyTorch.
- Moderacion de contenido y filtrado de comentarios en aplicaciones web: un encoder de 19,5 M de parametros con latencia baja en CPU permite evaluar cada mensaje entrante dentro del propio ciclo peticion-respuesta del servidor.
- Enrutado y clasificacion de intenciones en pipelines de atencion al cliente: la firma de logits sobre pares de frases encaja con tareas de similitud y deteccion de duplicados para decidir a que cola deriva una consulta.
- Etiquetado masivo de corpus en investigacion: procesar grandes volumenes de texto en ingles en una maquina sin GPU usando Q8_0, que segun el autor se mantiene a 0,4 puntos de MCC del fp32.
- Integracion en aplicaciones de escritorio o embebidas: el binario C++ y un fichero de 15-24 MiB permiten incluir clasificacion de texto en herramientas locales sin dependencias de Python.
- Deteccion de duplicados y comparacion de pares de frases: la clasificacion sobre pares de frases (p. ej. tareas tipo Cola/CoLA) sirve para deduplicacion de catalogos o de tickets de soporte.
- Despliegue en entornos con restricciones de memoria o sin acceso a red: los ficheros se descargan una vez y la inferencia es completamente local y determinista respecto del runtime.

## Benchmarks y rendimiento

Precision frente al modelo fp32, con los ficheros descuantizados y ejecutados en el mismo modelo PyTorch que los pesos originales (500 ejemplos de validacion; la puntuacion distinta del coseno esta multiplicada por 100):

| Tipo de fichero | MCC | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 60,90 | - | - |
| F32 | 60,90 | 100,00 | 1,0000 |
| F16 | 60,35 | 99,80 | 1,0000 |
| Q8_0 | 60,46 | 99,80 | 0,9984 |
| Q6_K | 60,14 | 98,00 | 0,9839 |
| Q5_K_M | 60,57 | 97,00 | 0,9710 |
| Q4_K_M | 57,08 | 95,60 | 0,9373 |

En el runtime C++ las activaciones se cuantizan a 8 bits: en los modelos comprobados, Q8_0 se mantiene a menos de 0,4 puntos del fp32 y Q4_K_M a menos de 1,3 puntos.

Rendimiento: latencia de CPU para una secuencia en un Core Ultra 7 265K con 18 hilos, medida sobre los encoders extratiny, small y base en ingles. Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 (entre 2,0x y 3,5x para lotes de 8).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU segun el autor; no hay soporte documentado para GPU con este runtime.
- Memoria requerida muy baja: entre 15,5 MiB (Q4_K_M) y 78,0 MiB (F32) para los pesos, mas el overhead del tokenizer y el proceso.
- Cabe en cualquier CPU moderna y en la practica totalidad de dispositivos, incluidos sistemas con pocos centenares de megabytes libres; no requiere GPU dedicada.
- Opciones de despliegue: `nexterabertv2-cli` (compilado con `cmake -B build && cmake --build build --config Release -j`), binding de Python del mismo repositorio (`nexterabertv2_cpp`) y carga en PyTorch con descuantizacion mediante `python/nexterabert_v2_gguf.py`. No es compatible con vLLM, TGI, Ollama, `llama-server` ni `llama-embedding`, porque llama.cpp no conoce esta arquitectura.
- Latencia y throughput: el grafico del repositorio reporta una mejora de 2,3x a 5,0x frente a PyTorch fp32 a una secuencia y de 2,0x a 3,5x con lote de 8, en Core Ultra 7 265K a 18 hilos. Los valores absolutos en milisegundos no estan disponibles en la informacion proporcionada.
- Todos los tipos cuantizados se ejecutan a la misma velocidad al compartir kernel int8; el tipo solo cambia tamano y precision.

## Comparativa con modelos similares

No hay datos de rendimiento de modelos de referencia (por ejemplo, encoders BERT o DistilBERT cuantizados en GGUF) en la informacion proporcionada, por lo que la comparativa numerica no esta disponible. La comparacion se limita a atributos verificables del propio paquete:

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-cola-gguf | 19.558.420 | no disponible | MIT | NexteraBERTv2.cpp (CPU, sin PyTorch) | GGUF de uso especifico; no carga en llama.cpp |
| NexteraBERTv2-extratiny-cola (base) | no disponible | no disponible | MIT | PyTorch | Modelo original sin cuantizar |
| Otros encoders pequenos en GGUF | no disponible | no disponible | no disponible | llama.cpp | Comparativa numerica no disponible |

## Limitaciones y advertencias

- Incompatibilidad con el ecosistema llama.cpp: aunque el contenedor es GGUF y la cuantizacion es la de ggml, el modelo no carga en `llama-server` ni en `llama-embedding`. Quien espere un flujo estandar de llama.cpp debe usar el runtime NexteraBERTv2.cpp o descuantizar a PyTorch.
- Solo ingles: no hay soporte documentado de otros idiomas, lo que invalida su uso en textos en castellano u otras lenguas.
- Es un encoder de clasificacion, no un modelo generativo: no produce texto libre, no hace tool calling y no ejecuta agentes.
- Perdida de precision en cuantizaciones bajas: Q4_K_M baja el MCC a 57,08 frente a 60,90 del fp32 (concordancia 95,60 y coseno 0,9373). Para tareas sensibles conviene Q8_0 o Q5_K_M, que se mantienen por encima de 60,4 y 60,5 respectivamente.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el de clasificaciones erroneas fuera de la distribucion de entrenamiento; no se documenta el dominio del ajuste.
- No se documenta la longitud de maxima de entrada, un dato critico para produccion con secuencias largas.
- Licencia MIT: permite uso comercial y modificaciones; el autor indica que cuantizar los pesos no cambia los terminos, aunque remite a la model card del modelo base para el razonamiento.
- La documentacion y el repositorio son de un investigador individual, con 198 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion amplia ni garantias de mantenimiento.
- El repositorio de runtime y los benchmarks son responsabilidad del autor; conviene validar la precision en el propio conjunto de datos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-cola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-cola
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Modelo relacionado del mismo autor (logo): https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
