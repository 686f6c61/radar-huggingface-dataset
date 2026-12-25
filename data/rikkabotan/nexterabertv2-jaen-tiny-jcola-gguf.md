# RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jcola-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola, un encoder de arquitectura NexteraBERTv2 afinado para clasificacion de secuencias en japones e ingles. Lo desarrolla RikkaBotan, un investigador independiente japones, y se publica bajo licencia cc-by-sa-4.0. El modelo base es un encoder pequeno (variante "tiny") orientado a tareas de text-classification, y esta version ofrece los pesos en seis formatos de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con ficheros autocontenidos de entre 43,1 MiB y 204,6 MiB.

Su relevancia practica reside en que permite ejecutar el encoder en CPU sin PyTorch ni GPU, mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), con kernels int8. Esto reduce drasticamente los requisitos de despliegue para tareas de clasificacion bilingue ja/en en entornos con recursos limitados. Es importante senalar que, aunque el contenedor es GGUF y usa los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura, por lo que los ficheros no cargan en `llama-server` ni en `llama-embedding`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder, segun tags de la model card); detalles internos no disponibles |
| Parametros totales | no disponible (variante "tiny"; el fichero F32 ocupa 204,6 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml); runtime propio NexteraBERTv2.cpp |
| Pipeline | text-classification |
| Tamano del repo | 0,5 GB |
| Libreria | gguf |

Tabla de ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jcola-F32.gguf | F32 | sin cuantizar | 204,6 MiB |
| NexteraBERTv2-JaEn-tiny-jcola-F16.gguf | F16 | media precision | 105,6 MiB |
| NexteraBERTv2-JaEn-tiny-jcola-Q8_0.gguf | Q8_0 | 8 bits | 59,2 MiB |
| NexteraBERTv2-JaEn-tiny-jcola-Q6_K.gguf | Q6_K | 6 bits | 59,2 MiB |
| NexteraBERTv2-JaEn-tiny-jcola-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 45,8 MiB |
| NexteraBERTv2-JaEn-tiny-jcola-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 43,1 MiB |

## Arquitectura y entrenamiento

La model card identifica el modelo como un encoder de la familia NexteraBERTv2, afinado para clasificacion de secuencias y con el head incluido en cada fichero GGUF (junto con pesos, hiperparametros y tokenizer). No se detallan en la informacion disponible el numero de capas, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento o del afinado. Tampoco se indica si hubo tecnicas de ajuste como RLHF o DPO, algo poco habitual en modelos encoder de clasificacion.

El detalle tecnico mas relevante es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos y, en caso contrario, se usa el tipo uniforme mas cercano (regla de llama.cpp). Además, el runtime C++ cuantiza las activaciones a 8 bits, lo que introduce una pequena diferencia adicional frente a PyTorch fp32.

## Capacidades

- Clasificacion de secuencias de texto (pipeline text-classification) en japones e ingles.
- Clasificacion de pares de frases: la API `model.logits("first sentence", "second sentence")` permite pasar una o dos secuencias, util para tareas de similitud o entailment.
- Inferencia en CPU sin PyTorch ni GPU mediante el runtime C++ NexteraBERTv2.cpp.
- Ejecucion con kernels int8 para todos los tipos cuantizados, con la misma velocidad independientemente del tipo (solo cambia tamano y precision).
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py`, que descomprime el fichero GGUF al modelo original.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision (es un encoder de clasificacion).

## Casos de uso

- Clasificacion de resenas o comentarios bilingues (ja/en) en pipelines de backend: el modelo procesa una secuencia y devuelve logits con los que asignar etiquetas de sentimiento o categoria, ejecutandose en CPU con ficheros Q4_K_M de 43,1 MiB sin dependencia de PyTorch.
- Filtrado de contenido en foros o chats japoneses e ingleses: se integra en un servicio C++ o Python que clasifica cada mensaje antes de publicarse, con una huella de memoria baja apta para contenedores pequenos.
- Deteccion de similitud o duplicados de frases: la API de dos secuencias permite comparar titulares o preguntas y agrupar candidatos por puntuacion, tarea para la que un encoder afinado tiny resulta adecuada por coste.
- Moderacion en tiempo real en entornos edge o servidores sin GPU: los kernels int8 y la ausencia de PyTorch permiten desplegar el modelo en un VPS modesto con latencias de decenas de milisegundos por secuencia.
- Prototipado rapido de clasificadores con Python: el binding `nexterabertv2_cpp` permite cargar el GGUF con `hf_hub_download` y evaluar logits sin montar un entorno de entrenamiento completo.
- Validacion y comparacion de cuantizaciones: el publicador reporta acuerdo y coseno frente a fp32 sobre 500 ejemplos de validacion (por ejemplo, Q8_0 con 99,60 de acuerdo y 0,9999 de coseno; Q4_K_M con 98,00 y 0,9919), lo que facilita elegir el fichero segun presupuesto de memoria y tolerancia de precision.

## Benchmarks y rendimiento

La model card incluye la siguiente tabla de acuerdo con el modelo fp32 (puntuaciones multiplicadas por 100 salvo el coseno; 500 ejemplos de validacion con posiciones enmascaradas):

| Fichero | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9999 |
| Q6_K | 99,60 | 0,9999 |
| Q5_K_M | 98,40 | 0,9917 |
| Q4_K_M | 98,00 | 0,9919 |

Segun el autor, con la cuantizacion de activaciones del runtime C++ a 8 bits, Q8_0 se mantiene a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3.

Respecto a rendimiento, la model card reporta latencias de CPU con un Core Ultra 7 265K (18 hilos) sobre encoders ingleses extratiny, small y base: Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 en una secuencia, y entre 2,0 y 3,5 veces mas rapido para un batch de 8. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- Huella en disco: entre 43,1 MiB (Q4_K_M) y 204,6 MiB (F32) segun el fichero elegido.
- Inferencia en CPU: no requiere GPU; ejecuta con el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o binding de Python) usando kernels int8.
- GPU: no aplica para el runtime C++; la carga descomprimida en PyTorch (via `nexterabert_v2_gguf.py`) podria ejecutarse en GPU consumer, aunque la model card no aporta datos especificos de VRAM.
- Cabe en cualquier equipo, incluido mini-PC o contenedor sin GPU.
- Despliegue: NexteraBERTv2.cpp debe compilarse (`cmake -B build && cmake --build build --config Release -j`). No es compatible con llama.cpp (`llama-server`, `llama-embedding`), vLLM, Ollama ni TGI.
- Latencia: referencia del autor en Core Ultra 7 265K (18 hilos, encoder extratiny/small/base): Q4_K_M es 2,3 a 5,0 veces mas rapido que PyTorch fp32 en una secuencia; no se publica latencia absoluta en milisegundos para este modelo concreto.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (mismo tamano, misma tarea o misma arquitectura) con parametros, contexto o benchmarks que permitan una comparativa rigurosa. Como referencias genericas del ecosistema, la propia model card menciona los encoders extratiny/small/base de la familia NexteraBERTv2 usados en las mediciones de velocidad, y el modelo base sin cuantizar `RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola`, del que esta version es una cuantizacion con la misma licencia.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jcola-gguf | no disponible (tiny) | no disponible | cc-by-sa-4.0 | GGUF |
| NexteraBERTv2-JaEn-tiny-jcola (base) | no disponible (tiny) | no disponible | cc-by-sa-4.0 | no disponible |
| Otros similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es compatible con llama.cpp ni con sus herramientas (`llama-server`, `llama-embedding`), a pesar de usar el contenedor GGUF: requiere el runtime propio NexteraBERTv2.cpp.
- El alcance linguistico se limita a japones e ingles; no hay datos de rendimiento en otros idiomas.
- Es un modelo de clasificacion de secuencias: no genera texto y no se le deben atribuir capacidades de razonamiento conversacional, tool calling ni agentes.
- La cuantizacion introduce perdida de precision medible: Q4_K_M tiene un acuerdo del 98,00 frente a fp32 en los 500 ejemplos de validacion, y el runtime C++ anade la cuantizacion de activaciones a 8 bits.
- La licencia cc-by-sa-4.0 impone atribucion y comparticion bajo la misma licencia (propagacion de copyleft compatible con Creative Commons); debe revisarse antes de uso comercial o en productos derivados.
- Los sesgos y riesgos de alucinacion de la tarea de clasificacion dependen del dataset de afinado, cuya composicion no se detalla en la informacion disponible.
- El proyecto tiene pocas descargas (202) y cero likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jcola
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia (assets del repositorio): https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
