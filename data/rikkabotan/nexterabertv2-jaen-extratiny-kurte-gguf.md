# RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-kurte-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (sequence classification) en japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y el proceso de cuantizacion se ha realizado con su propio runtime C++, NexteraBERTv2.cpp.

El modelo resuelve tareas de clasificacion de texto y puntuacion de pares de frases (por ejemplo, inferencia de texto o similitud semantica) con un coste computacional minimo: el fichero cuantizado en Q4_K_M ocupa 24,4 MiB y corre en CPU sin PyTorch, con un kernel int8 que segun el autor es entre 2,3 y 5 veces mas rapido que la version fp32 en PyTorch para una secuencia. Es relevante ahora porque permite desplegar un encoder bilingue ja/en en entornos sin GPU, con dependencias minimas y un peso en disco inferior a 40 MiB en las variantes de 6 y 8 bits.

Una advertencia importante: aunque el contenedor es GGUF y usa los formatos de cuantizacion de ggml, llama.cpp no conoce esta arquitectura, por lo que estos ficheros no cargan en `llama-server` ni en `llama-embedding`. La ejecucion requiere el runtime especifico de NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | No disponible (el nombre indica variante "extratiny"; no se publica el conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), con tokenizer, hiperparametros y cabeza incluidos en cada fichero |

Tamano de los ficheros publicados:

| Fichero | Tipo | Peso | Tamano |
|---|---|---:|---:|
| NexteraBERTv2-JaEn-extratiny-kurte-F32.gguf | F32 | sin cuantizar | 126,0 MiB |
| NexteraBERTv2-JaEn-extratiny-kurte-F16.gguf | F16 | media precision | 66,2 MiB |
| NexteraBERTv2-JaEn-extratiny-kurte-Q8_0.gguf | Q8_0 | 8 bits | 38,2 MiB |
| NexteraBERTv2-JaEn-extratiny-kurte-Q6_K.gguf | Q6_K | 6 bits | 31,4 MiB |
| NexteraBERTv2-JaEn-extratiny-kurte-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 27,8 MiB |
| NexteraBERTv2-JaEn-extratiny-kurte-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 24,4 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder tipo BERT (familia NexteraBERTv2) con cabeza de clasificacion de secuencias, derivado del checkpoint RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte. El modelo original esta afinado para clasificacion de secuencias en japones e ingles; esta publicacion es exclusivamente el proceso de cuantizacion de esos pesos, no un reentrenamiento.

La cuantizacion afecta solo a los pesos bidimensionales de las capas lineales y a la matriz de embeddings. Las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles (pipeline `text-classification`).
- Puntuacion de pares de frases: la API de ejemplo (`model.logits("first sentence", "second sentence")`) acepta una o dos frases, lo que permite tareas de inferencia textual y similitud semantica.
- Extraccion de logits por secuencia, util como base para clasificadores personalizados.
- Ejecucion en CPU con un kernel int8 especializado, sin PyTorch ni GPU.
- Ficheros autocontenidos: pesos, hiperparametros, tokenizer y cabeza en un unico GGUF.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un encoder discriminativo.

## Casos de uso

- Filtrado de comentarios y moderacion en japones e ingles: el modelo devuelve logits de clasificacion que se pueden mapear a categorias de toxicidad o spam, con inferencia en CPU y un fichero de 24 MiB desplegable en cualquier servidor.
- Deduplicacion de contenidos y busqueda de similitud: puntuando pares de frases con `logits(frase1, frase2)` se pueden detectar duplicados o articulos relacionados en un corpus bilingue ja/en sin infraestructura GPU.
- Enrutado de consultas en sistemas de atencion al cliente: clasificar una consulta entrante como una de N categorias antes de enviarla a un modelo generativo mayor, reduciendo coste y latencia del pipeline completo.
- Clasificacion de tickets de soporte en entornos con recursos limitados: al ejecutarse en CPU con el runtime C++, encaja en contenedores pequenos o dispositivos edge donde no se puede instalar PyTorch ni reservar VRAM.
- Analisis de sentimiento o intencion en encuestas y resenas bilingues: el modelo base esta afinado para clasificacion de secuencias y la cuantizacion Q8_0 mantiene el 99,20 de acuerdo con fp32, adecuado para pipelines de etiquetado a gran escala.
- Prototipado rapido de clasificadores: la variante F16 (66,2 MiB) o Q8_0 (38,2 MiB) permite validar la tarea con precision casi identica a fp32 antes de decidir el despliegue en produccion.
- Tareas de inferencia entre frases (NLI) en japones e ingles: la interfaz de dos frases del runtime esta pensada para este tipo de clasificacion por pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican datos de fidelidad de la cuantizacion frente al modelo fp32, medidos desnormalizando cada fichero y ejecutandolo en el mismo modelo PyTorch que los pesos originales (500 ejemplos de validacion, posiciones enmascaradas para un encoder; las puntuaciones distintas del coseno se multiplican por 100):

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,20 | 0,9998 |
| Q6_K | 98,80 | 0,9988 |
| Q5_K_M | 96,40 | 0,9958 |
| Q4_K_M | 97,00 | 0,9915 |

El runtime C++ cuantiza tambien las activaciones de los tipos cuantizados a 8 bits: en los modelos comprobados, Q8_0 se mantuvo dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3. En cuanto a velocidad, con un Core Ultra 7 265K a 18 hilos, Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 para una secuencia (y entre 2,0 y 3,5 veces para un lote de 8), medido en los encoders extratiny, small y base en ingles. Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8; el tipo solo cambia el tamano y la precision.

## Requisitos de hardware

- VRAM: no aplica, el runtime es de CPU. El fichero Q4_K_M ocupa 24,4 MiB en disco; Q8_0, 38,2 MiB; F16, 66,2 MiB; F32, 126,0 MiB.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: sin datos de soporte GPU; la ejecucion documentada es con `nexterabertv2-cli` o el binding de Python en CPU.
- Opciones de despliegue: solo NexteraBERTv2.cpp (binario C++ `nexterabertv2-cli` o el binding de Python `nexterabertv2_cpp`). No es compatible con llama.cpp (`llama-server`, `llama-embedding`), ni hay soporte documentado para vLLM, Ollama ni TGI. Existe ademas `python/nexterabert_v2_gguf.py`, que desnormaliza el fichero y lo carga en PyTorch (ocupa menos en disco, pero no es mas rapido).
- Latencia y throughput: con Core Ultra 7 265K a 18 hilos, Q4_K_M en C++ es 2,3x a 5,0x mas rapido que PyTorch fp32 con una secuencia y 2,0x a 3,5x con lote de 8. No se publican valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para este modelo ni para sus alternativas en la informacion proporcionada. Comparativa a nivel de ficha y disponibilidad:

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-kurte-gguf | Encoder clasificacion, cuantizado | ja, en | GGUF (runtime propio) | MIT | 24,4-126 MiB segun cuantizacion; solo CPU |
| RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte | Encoder clasificacion, pesos originales | ja, en | No disponible en la informacion | MIT | Modelo base del anterior |
| Otros encoders BERT multilingues (p. ej. variantes multilingues de BERT/RoBERTa) | Encoder clasificacion | multilingue | safetensors/PyTorch | MIT o Apache 2.0 segun variante | No se dispone de datos comparativos en la informacion proporcionada |

El dato diferencial verificable es el tamano: las variantes Q4_K_M y Q8_0 de este modelo quedan por debajo de 40 MiB y no requieren PyTorch ni GPU, algo que no se documenta en la informacion disponible para las alternativas.

## Limitaciones y advertencias

- No es generativo: no puede usarse para generacion de texto, razonamiento conversacional, agentes ni tool calling.
- Incompatibilidad con llama.cpp: el contenedor es GGUF, pero la arquitectura no es conocida por llama.cpp, por lo que `llama-server`, `llama-embedding` y cualquier herramienta basada en llama.cpp fallaran al cargar los ficheros.
- Dependencia de un runtime especifico: es necesario compilar NexteraBERTv2.cpp o usar su binding de Python; el ecosistema de despliegue es mucho mas reducido que el de llama.cpp.
- Idiomas limitados a japones e ingles: el rendimiento fuera de esos idiomas no esta documentado.
- Longitud de contexto y numero de parametros no publicados: no se puede planificar el coste por secuencia ni el maximo de tokens de entrada a partir de la ficha.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion puede producir etiquetas erroneas en dominios fuera del entrenamiento del modelo base; no hay datos de benchmarks de tarea para acotar el error.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; la cuantizacion no cambia los terminos del modelo base.
- El runtime C++ cuantiza las activaciones a 8 bits en los tipos cuantizados, lo que introduce una perdida adicional de precision (hasta 0,4 puntos en Q8_0 y 1,3 en Q4_K_M segun el autor).

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
