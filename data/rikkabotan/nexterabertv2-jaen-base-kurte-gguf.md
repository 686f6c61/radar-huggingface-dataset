# RikkaBotan/NexteraBERTv2-JaEn-base-kurte-gguf

## Resumen

NexteraBERTv2-JaEn-base-kurte-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-base-kurte, desarrollado por el investigador independiente RikkaBotan. Se trata de un encoder bilingue japones-ingles derivado de la arquitectura NexteraBERTv2, pensado para tareas de clasificacion de texto (pipeline `text-classification`) y publicado con licencia MIT.

El paquete ofrece seis ficheros GGUF autocontenidos (de F32 a Q4_K_M) que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico contenedor. La particularidad principal es que estos ficheros no se cargan en llama.cpp: requieren el runtime C++ propio NexteraBERTv2.cpp, que ejecuta la inferencia en CPU sobre un kernel int8 sin depender de PyTorch.

Su relevancia practica radica en el despliegue ligero: el fichero Q4_K_M ocupa 112,4 MiB y, segun el autor, es entre 2,3 y 5,0 veces mas rapido que el modelo fp32 en PyTorch sobre CPU, con una perdida de acuerdo frente a fp32 de 4 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | No disponible (el fichero F32 pesa 633,5 MiB; no se indica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); no compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, afinado para clasificacion de secuencias. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K exigen filas multiplo de 256 pesos; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion se genero con NexteraBERTv2.cpp y se valido descuantizando cada fichero y ejecutandolo en el mismo modelo PyTorch del original, de modo que la unica diferencia medida es la cuantizacion de los pesos. El autor indica que el runtime C++ cuantiza ademas las activaciones a 8 bits en los tipos cuantizados.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), con salida de logits por ejemplo.
- Procesamiento bilingue japones-ingles.
- Ejecucion en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python).
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py` (descuantiza el fichero: reduce el tamano en disco, no acelera).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales, al tratarse de un encoder de clasificacion.

## Casos de uso

- Clasificacion de resenas o comentarios en japones e ingles: el modelo expone logits de secuencia que se pueden mapear a etiquetas de sentimiento o toxicidad, ejecutandose en CPU con un fichero de 112 MiB.
- Filtrado de contenido en pipelines de ingestion: como encoder ligero, puede puntuar documentos antes de indexarlos o almacenarlos, con una latencia baja gracias al kernel int8.
- Enrutamiento de tickets de soporte bilingues: clasificar la categoria de un ticket en ja/en y dirigirlo al equipo correspondiente en entornos sin GPU.
- Deteccion de idioma o relevancia en buscadores internos: usar la cabeza de clasificacion para descartar documentos irrelevantes antes de etapas costosas.
- Moderacion en foros o chats japoneses: desplegar en servidores modestos con el runtime C++ y el fichero Q4_K_M, sin dependencias de PyTorch.
- Validacion de pares de frases: la API de ejemplo acepta dos frases (`model.logits("first sentence", "second sentence")`), lo que permite tareas de similitud o entailment segun el afinado del modelo base.
- Prototipado e investigacion en NLP japones: comparar variantes de cuantizacion (Q8_0 frente a Q4_K_M) midiendo el compromiso entre tamano y acuerdo con fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a la fp32 original, evaluadas sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder):

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9999 |
| Q6_K | 99,20 | 0,9994 |
| Q5_K_M | 98,20 | 0,9964 |
| Q4_K_M | 96,00 | 0,9894 |

En el runtime C++, las activaciones de los tipos cuantizados se cuantizan a 8 bits: segun el autor, Q8_0 se mantiene a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3.

## Requisitos de hardware

- Inferencia en CPU: todos los ficheros GGUF de este repositorio estan disenados para ejecutarse en CPU con NexteraBERTv2.cpp; no requieren GPU.
- Memoria: el fichero Q4_K_M ocupa 112,4 MiB y Q8_0 174,2 MiB en disco; la RAM necesaria para cargar el modelo es del orden del tamano del fichero, aunque no se especifica el pico exacto.
- GPU: no se documenta soporte de GPU ni requisitos de VRAM. No se puede confirmar que el modelo se ejecute en consumer GPU (RTX 4090, etc.) con este runtime.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o el binding Python `nexterabertv2_cpp`), compilado con `cmake -B build && cmake --build build --config Release -j`; alternativamente, carga descuantizada en PyTorch con `python/nexterabert_v2_gguf.py`. llama.cpp no es compatible: los ficheros no cargan en `llama-server` ni en `llama-embedding`.
- Latencia y rendimiento: el autor reporta, para un Core Ultra 7 265K con 18 hilos en encoders ingleses extratiny/small/base, que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que PyTorch fp32 (entre 2,0 y 3,5 veces para un batch de 8). Todos los tipos cuantizados corren a la misma velocidad al compartir el kernel int8; el tipo solo cambia tamano y precision.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-kurte-gguf (este) | Encoder clasificacion, GGUF cuantizado | ja, en | No disponible | MIT | Hugging Face, runtime NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-JaEn-base-kurte | Encoder clasificacion, pesos originales | ja, en | No disponible | MIT | Hugging Face (modelo base) |
| Otros encoders bilingues ja/en del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparacion con modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp: aunque el contenedor es GGUF, la arquitectura no la conoce llama.cpp y estos ficheros no se cargan en `llama-server` ni en `llama-embedding`; es obligatorio usar NexteraBERTv2.cpp.
- Alcance funcional: es un modelo de clasificacion de secuencias afina­do; no genera texto ni conversa, y no debe esperarse razonamiento generativo.
- Idiomas: solo japones e ingles; su comportamiento fuera de esos idiomas no esta documentado.
- Contexto: la longitud maxima de secuencia no figura en la informacion disponible, por lo que no se puede verificar su aptitud para entradas largas.
- Cuantizacion: Q4_K_M pierde un 4 % de acuerdo con fp32 en la evaluacion del autor; para tareas sensibles conviene usar Q8_0 o Q6_K.
- Sesgos y alucinacion: no se publica analisis de sesgos ni tasas de error especificas; en tareas de clasificacion el riesgo se traduce en errores de etiqueta, no en alucinacion textual.
- Licencia: MIT, sin restriccion conocida para uso comercial; hereda los terminos del modelo base.
- Estado del repositorio: 197 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada; conviene probarlo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-kurte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-kurte
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
