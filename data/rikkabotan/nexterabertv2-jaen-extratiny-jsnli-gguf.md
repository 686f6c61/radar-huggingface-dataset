# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jsnli-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias `RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli`, un encoder bilingue japones-ingles afinado sobre la tarea JSNLI (inferencia de lenguaje natural en japones). Lo publica RikkaBotan, un investigador independiente japones que mantiene la familia NexteraBERTv2 y su runtime propio en C++. El modelo resuelve tareas de clasificacion de texto y pares de frases (por ejemplo, entailment, contradiccion y neutralidad) en entornos donde no se quiere depender de PyTorch.

La relevancia practica de esta publicacion es que permite ejecutar un encoder de clasificacion en CPU con un runtime C++ ligero (`NexteraBERTv2.cpp`), sin necesidad de GPU ni de framework de deep learning, y con ficheros autocontenidos de entre 24,4 MiB y 126,0 MiB que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion. El repositorio ocupa 0,3 GB y acumula 415 descargas en apenas una semana desde su creacion el 18 de diciembre de 2026.

Hay que destacar una caveat importante: los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. La ejecucion depende del runtime C++ de NexteraBERTv2.cpp o de su binding de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT, `nexterabert_v2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (`ja`), ingles (`en`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (autocontenido: pesos, hiperparametros, tokenizador y cabeza) |

Tabla de ficheros publicados:

| Fichero | Tipo | Peso | Tamano |
|---|---|---|---|
| `NexteraBERTv2-JaEn-extratiny-jsnli-F32.gguf` | F32 | sin cuantizar | 126,0 MiB |
| `NexteraBERTv2-JaEn-extratiny-jsnli-F16.gguf` | F16 | media precision | 66,2 MiB |
| `NexteraBERTv2-JaEn-extratiny-jsnli-Q8_0.gguf` | Q8_0 | 8 bits | 38,2 MiB |
| `NexteraBERTv2-JaEn-extratiny-jsnli-Q6_K.gguf` | Q6_K | 6 bits | 31,4 MiB |
| `NexteraBERTv2-JaEn-extratiny-jsnli-Q5_K_M.gguf` | Q5_K_M | 5 bits (proyecciones de salida a 6 bits) | 27,8 MiB |
| `NexteraBERTv2-JaEn-extratiny-jsnli-Q4_K_M.gguf` | Q4_K_M | 4 bits (proyecciones de salida a 6 bits) | 24,4 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2 en su variante "extratiny", afinado especificamente para clasificacion de secuencias (`sequence-classification`) sobre la tarea JSNLI. El modelo base es `RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli` y esta publicacion es exclusivamente una cuantizacion del mismo: segun la model card, cuantizar los pesos no altera sus terminos de licencia.

En la cuantizacion solo se comprimen los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K exigen filas con un numero de pesos multiplo de 256, y las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. El runtime C++ anade su propia cuantizacion de activaciones a 8 bits para los tipos cuantizados. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles mediante la tarea `text-classification`.
- Tareas de NLI (inferencia de lenguaje natural en japones, JSNLI) con pares de frases, incluida la comparacion de una o dos frases segun la API `model.logits(frase1, frase2)`.
- Ejecucion en CPU sin PyTorch: el runtime C++ `nexterabertv2-cli` y su binding de Python ejecutan los tipos cuantizados sobre un kernel int8.
- Ficheros autocontenidos que integran pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico GGUF.
- Carga en PyTorch previa des-cuantizacion mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de comentarios y resenas en japones e ingles: el modelo clasifica frases cortas con un fichero Q4_K_M de 24,4 MiB ejecutable en CPU, lo que permite desplegarlo en servidores sin GPU y procesar lotes en segundo plano.
- Deteccion de implicacion y contradiccion en pares de frases: la API admite dos frases de entrada (`logits(frase1, frase2)`), idonea para sistemas de verificacion de afirmaciones o deteccion de duplicados semanticos en corpus japoneses.
- Moderacion en pipelines de ingesta de contenido: al ser un encoder pequeno y determinista, se puede insertar delante de un modelo generativo para descartar texto irrelevante antes de invocar un LLM, reduciendo coste por peticion.
- Clasificacion en entornos embebidos o de borde: con 24,4 MiB en Q4_K_M y sin dependencia de PyTorch, cabe en dispositivos con memoria limitada y en contenedores minimos donde instalar un framework completo no es viable.
- Etiquetado masivo de datasets bilingues: el binario `nexterabertv2-cli` permite ejecutar clasificacion por lotes sobre grandes colecciones de documentos en CPU, util para construir conjuntos de entrenamiento o evaluacion en japones.
- Analisis de latencia critica en servicios web de texto: el rendimiento del runtime C++ con Q4_K_M es de 2,3x a 5,0x superior al modelo fp32 en PyTorch (2,0x a 3,5x con lotes de 8) en un Core Ultra 7 265K con 18 hilos, lo que lo hace adecuado para endpoints de clasificacion en tiempo real sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, GLUE, JSNLI accuracy, etc.) en la informacion disponible. La model card solo ofrece fidelidad frente al modelo fp32 tras des-cuantizar y ejecutar en el mismo modelo PyTorch, evaluada sobre 500 ejemplos de validacion:

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9999 |
| Q6_K | 99,60 | 0,9985 |
| Q5_K_M | 99,00 | 0,9977 |
| Q4_K_M | 96,80 | 0,9904 |

Segun la model card, con la cuantizacion de activaciones del runtime C++ a 8 bits, Q8_0 se mantiene a menos de 0,4 puntos del fp32 y Q4_K_M a menos de 1,3 puntos en los modelos comprobados. Todos los tipos cuantizados corren a la misma velocidad en el runtime C++, porque comparten el kernel int8; el tipo solo cambia el tamano y la precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el runtime C++ de NexteraBERTv2.cpp esta disenado para ejecucion en CPU. No se documenta ejecucion en GPU.
- Memoria en disco: entre 24,4 MiB (Q4_K_M) y 126,0 MiB (F32) por fichero.
- GPU recomendadas: no disponible; el modelo no requiere GPU.
- Compatibilidad con GPU de consumo: no aplica en el runtime oficial; la via PyTorch des-cuantizada podria ejecutarse en GPU, pero la model card no documenta requisitos ni rendimiento en ese escenario.
- Opciones de despliegue: runtime C++ `nexterabertv2-cli` y su binding de Python (`nexterabertv2_cpp.NexteraBERTv2`), mas `python/nexterabert_v2_gguf.py` para carga en PyTorch des-cuantizada. No es compatible con vLLM, TGI, Ollama, `llama-server` ni `llama-embedding`, ya que llama.cpp no reconoce la arquitectura.
- Latencia y throughput: en un Intel Core Ultra 7 265K con 18 hilos, Q4_K_M en el runtime C++ es 2,3x a 5,0x mas rapido que el modelo fp32 en PyTorch para una secuencia, y 2,0x a 3,5x para lotes de 8. Las cifras concretas estan en la grafica `assets/speed.png` del repositorio NexteraBERTv2.cpp.
- Compilacion: `cmake -B build && cmake --build build --config Release -j`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jsnli-gguf | Encoder de clasificacion (GGUF cuantizado) | no disponible | no disponible | GGUF (6 variantes) | CC-BY-SA-4.0 | Hugging Face, 415 descargas |
| NexteraBERTv2-JaEn-extratiny-jsnli | Encoder de clasificacion (original) | no disponible | no disponible | no disponible en la informacion | CC-BY-SA-4.0 | Hugging Face, modelo base |
| Encoders JSNLI tipo BERT / DeBERTa ja-en | Encoder de clasificacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No hay datos suficientes en la informacion proporcionada para comparar metricas de rendimiento con alternativas de la misma categoria; se recomienda consultar la model card del modelo base para conocer el detalle de la tarea JSNLI.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en el sentido generativo, pero la cabeza de clasificacion puede asignar etiquetas incorrectas con alta confianza; no se documentan umbrales ni calibracion.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible; el modelo esta afinado sobre JSNLI, por lo que su distribucion de dominio queda limitada a ese corpus.
- Idiomas: solo japones e ingles. El comportamiento fuera de esos idiomas es desconocido.
- Longitud de contexto: no se especifica la maxima secuencia soportada; no se debe asumir una ventana concreta sin consultar el modelo base.
- Licencia: CC-BY-SA-4.0, que exige atribucion y compartir bajo la misma licencia las obras derivadas, incluido el propio modelo cuantizado. Es una restriccion relevante para uso comercial propietario.
- Compatibilidad de runtime: los ficheros GGUF no cargan en llama.cpp, `llama-server`, `llama-embedding`, Ollama ni herramientas derivadas de llama.cpp; requiere el runtime NexteraBERTv2.cpp.
- La carga en PyTorch via `python/nexterabert_v2_gguf.py` des-cuantiza los pesos: ocupa menos en disco, pero no acelera la inferencia.
- Repositorio recien publicado (creado el 18 de diciembre de 2026, actualizado el 24 de diciembre de 2026) y con poca traccion (0 likes, 415 descargas): conviene validar su comportamiento en el caso concreto antes de llevarlo a produccion.
- No se documenta cuantizacion especifica para latencia ni soporte de procesamiento por lotes en el binario CLI mas alla de las cifras reportadas para lotes de 8.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
