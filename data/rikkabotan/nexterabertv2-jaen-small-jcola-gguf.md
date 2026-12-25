# RikkaBotan/NexteraBERTv2-JaEn-small-jcola-gguf

## Resumen

NexteraBERTv2-JaEn-small-jcola-gguf es la version cuantizada en formato GGUF del modelo encoder de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-small-jcola, desarrollado por el investigador independiente japones RikkaBotan. Incluye seis ficheros autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) en tipos F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M, generados con el runtime C++ propio NexteraBERTv2.cpp.

Los ficheros emplean el contenedor GGUF y los formatos de cuantizacion de ggml (los mismos de llama.cpp), pero al tratarse de una arquitectura BERT-like de encoder, llama.cpp no la reconoce y no carga en `llama-server` ni `llama-embedding`. La inferencia se realiza en CPU mediante el binario `nexterabertv2-cli` o su binding de Python, sin dependencias de PyTorch, ejecutando los tipos cuantizados sobre un kernel int8.

La relevancia practica radica en que se trata de una familia de modelos pequenos (la variante "small", con ficheros de entre 59,5 y 333,4 MiB) orientada a clasificacion de texto en japones e ingles, pensada para despliegues ligeros en CPU sin GPU. El modelo base declara licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | No disponible en la informacion proporcionada (la variante se denomina "small") |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml, autocontenido con tokenizador y cabeza) |

Tamano de cada fichero publicado:

| Fichero | Tipo | Peso | Tamano |
|---|---|---:|---:|
| `NexteraBERTv2-JaEn-small-jcola-F32.gguf` | F32 | sin cuantizar | 333,4 MiB |
| `NexteraBERTv2-JaEn-small-jcola-F16.gguf` | F16 | media precision | 170,3 MiB |
| `NexteraBERTv2-JaEn-small-jcola-Q8_0.gguf` | Q8_0 | 8 bits | 93,8 MiB |
| `NexteraBERTv2-JaEn-small-jcola-Q6_K.gguf` | Q6_K | 6 bits | 76,5 MiB |
| `NexteraBERTv2-JaEn-small-jcola-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 67,8 MiB |
| `NexteraBERTv2-JaEn-small-jcola-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 59,5 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia NexteraBERTv2, con cabeza de clasificacion de secuencias (pipeline `text-classification`). Los ficheros GGUF incluyen pesos, hiperparametros, tokenizador y cabeza, lo que permite ejecutar clasificacion de extremo a extremo sin componentes adicionales.

En cuanto a la cuantizacion, solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en floats de 32 bits. Los tipos K requieren filas multiplo de 256 pesos, aplicandose la regla de llama.cpp para las filas restantes. Ademas, el runtime C++ cuantiza las activaciones de los tipos cuantizados a 8 bits sobre un kernel int8, de modo que todos los tipos cuantizados se ejecutan a la misma velocidad y solo cambian el tamano en disco y la precision.

La model card no detalla datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF/DPO) ni innovaciones de arquitectura mas alla de lo indicado; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles (cabeza de sequence classification incluida en los ficheros GGUF).
- Clasificacion de pares de frases: la API `logits("first sentence", "second sentence")` admite una segunda frase opcional, por lo que cubre tareas de par (entailment, similitud, deteccion de duplicados).
- Inferencia en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` y binding de Python `nexterabertv2_cpp`).
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py` (descuantiza los pesos; mejor tamano en disco, no mas rapido).
- No se trata de un modelo generativo: no soporta generacion de texto libre, tool calling, funcionamiento como agente ni razonamiento multi-paso.
- Capacidades multilingues limitadas a japones e ingles.
- No se declaran capacidades de vision, audio, modo "thinking" ni etiquetas think.

## Casos de uso

- Moderacion de contenido en japones e ingles: clasificar comentarios o mensajes cortos en categorias predefinidas con los ficheros Q4_K_M o Q5_K_M (59,5-67,8 MiB), con inferencia en CPU dentro de servicios backend sin GPU.
- Filtrado de duplicados y near-duplicates: usar la firma de pares de frases (primera y segunda frase) para puntuar similitud en pipelines de ingesta de datos y deduplicacion de corpus.
- Clasificacion de tickets de soporte: etiquetado de incidencias bilingues (especificamente ja/en) mediante un modelo base ajustado a tareas de secuencia, servido con el binding de Python del runtime C++.
- Analisis de sentimiento en reseñas de producto en japones: integracion del binario `nexterabertv2-cli` en un worker de cola que procesa lotes de textos sin requerir PyTorch ni GPU.
- Enrutado de intenciones en asistentes conversacionales: clasificacion rapida de utterances cortas por categoria para decidir a que componente derivar la conversacion.
- Investigacion en cuantizacion de encoders: usar el dataset de ficheros F32/F16/Q8_0/Q6_K/Q5_K_M/Q4_K_M para evaluar degradacion de precision con un mismo conjunto de pesos, comparando acuerdos con fp32 (100,00 -> 99,00 y coseno 1,0000 -> 0,9862).
- Despliegue edge: el fichero Q4_K_M (59,5 MiB) cabe en entornos con memoria muy restringida y CPU x86-64, con latencia reducida frente a PyTorch fp32 (2,3x a 5,0x mas rapido por secuencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, GLUE, JGLUE, etc.) en la informacion proporcionada. La model card si publica una medida de fidelidad frente al modelo fp32, evaluada descuantizando cada fichero y ejecutandolo en el mismo modelo PyTorch (500 ejemplos de validacion, posiciones enmascaradas):

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 0,9998 |
| Q6_K | 99,80 | 0,9978 |
| Q5_K_M | 99,80 | 0,9969 |
| Q4_K_M | 99,00 | 0,9862 |

Nota: con el runtime C++, que ademas cuantiza activaciones a 8 bits, Q8_0 se mantiene a 0,4 puntos de fp32 y Q4_K_M a 1,3 puntos en los modelos verificados.

## Requisitos de hardware

- VRAM estimada: el modelo esta disenado para ejecucion en CPU; en GPU el fichero Q4_K_M ocupa 59,5 MiB de pesos y el F32 333,4 MiB, a los que habria que sumar activaciones, aunque no se documenta uso con GPU.
- GPU recomendadas: no disponible; el runtime oficial (NexteraBERTv2.cpp) es un runtime C++ de CPU.
- Cabe en GPU consumer: si se cargase en GPU, cualquier tarjeta con unos cientos de MiB libres podria albergar el fichero, pero no se han publicado pruebas de ejecucion en GPU.
- Opciones de despliegue: `nexterabertv2-cli` (compilado con `cmake -B build && cmake --build build --config Release -j`), binding de Python `nexterabertv2_cpp`, y carga en PyTorch via `python/nexterabert_v2_gguf.py`. No es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI.
- Latencia y throughput estimados: en Core Ultra 7 265K con 18 hilos, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 para una secuencia (2,0x a 3,5x para un lote de 8). Se midio sobre los encoders extratiny/small/base en ingles. Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Comentarios |
|---|---|---:|---|---|---|
| NexteraBERTv2-JaEn-small-jcola-gguf | Encoder cuantizado GGUF | 59,5-333,4 MiB segun tipo | ja, en | CC-BY-SA-4.0 | Esta ficha; requiere runtime NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-JaEn-small-jcola (base) | Encoder fine-tuned | No disponible | ja, en | CC-BY-SA-4.0 | Modelo original en pesos PyTorch; los ficheros GGUF son su version cuantizada |
| Otras variantes de NexteraBERTv2 (extratiny/small/base) | Encoder | No disponible | en (segun la model card) | No disponible | Usadas como referencia en las mediciones de velocidad |

No se han identificado en la informacion proporcionada modelos comparables de terceros con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- No es compatible con llama.cpp: aunque usa el formato GGUF y los tipos de cuantizacion de ggml, `llama-server` y `llama-embedding` no reconocen la arquitectura y no cargan el fichero.
- No es un modelo generativo ni de proposito general: no realiza generacion de texto, razonamiento libre, tool calling ni funcionamiento como agente.
- Alcance linguistico restringido a japones e ingles; el rendimiento en otros idiomas no esta cubierto por la documentacion.
- Licencia CC-BY-SA-4.0: exige atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar implicaciones para uso comercial y modelado derivado, ya que las condiciones aplican igual a los pesos cuantizados ("cuantizar los pesos no cambia los terminos").
- La cuantizacion introduce degradacion medida: Q4_K_M presenta acuerdo del 99,00 y coseno de 0,9862 frente a fp32, con diferencias de hasta 1,3 puntos en el runtime C++ (activaciones a 8 bits).
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni tasas de alucinacion en la documentacion proporcionada.
- En produccion, conviene validar el fichero cuantizado elegido sobre el conjunto de validacion propio antes de fijar umbrales de decision, por la perdida de precision indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcola
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime frente a PyTorch: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
