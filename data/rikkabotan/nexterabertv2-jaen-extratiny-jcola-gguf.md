# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jcola-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola, un encoder bilingue japones-ingles afinado por el investigador independiente RikkaBotan. El modelo original se ha convertido al contenedor GGUF con la herramienta propia NexteraBERTv2.cpp, que empaqueta pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico archivo autocontenido.

La relevancia de esta publicacion no esta en la arquitectura (un encoder tipo BERT de tamano extratiny), sino en la via de despliegue: permite ejecutar la inferencia en CPU sin PyTorch, con tipos de cuantizacion heredados de ggml (Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 y F32) y kernels int8. El archivo mas pequeno ocupa 24,4 MiB y el mayor 126,0 MiB, lo que lo situa en el rango de modelos desplegables en entornos sin GPU y con huella de memoria muy reducida.

El modelo esta pensado para tareas de clasificacion de texto (pipeline `text-classification`) en japones e ingles, con licencia CC BY-SA 4.0. El modelo base es `RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola`, y esta ficha describe exclusivamente los artefactos GGUF derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (el autor no publica el recuento; el modelo se etiqueta como "extratiny" y los pesos en F32 pesan 126,0 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no se indica en la model card) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml), con pesos cuantizados en capas lineales y matriz de embeddings |

Tamano por archivo segun la model card:

| Archivo | Tipo | Peso | Tamano |
|---|---|---|---:|
| NexteraBERTv2-JaEn-extratiny-jcola-F32.gguf | F32 | sin cuantizar | 126,0 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-F16.gguf | F16 | media precision | 66,2 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-Q8_0.gguf | Q8_0 | 8 bits | 38,2 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-Q6_K.gguf | Q6_K | 6 bits | 31,4 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 27,8 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 24,4 MiB |

Detalle de la cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings. Las normalizaciones, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float32 de 32 bits. Los tipos K exigen filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia NexteraBERTv2, afinado para clasificacion de secuencias (`pipeline_tag: text-classification`), segun indica el autor. La model card no documenta la arquitectura interna (numero de capas, dimension del estado oculto, atencion), el numero de tokens de entrenamiento ni la composicion del dataset de afinado. Tampoco se especifica si se emplearon tecnicas de RLHF o DPO, algo poco habitual en modelos encoder de clasificacion.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion: NexteraBERTv2.cpp exporta el modelo a GGUF con los formatos de cuantizacion de ggml que usa llama.cpp, pero la arquitectura no es reconocida por llama.cpp. Por consiguiente, estos archivos no se cargan en `llama-server` ni en `llama-embedding`: requieren el runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python). El runtime cuantiza tambien las activaciones de los tipos cuantizados a 8 bits y ejecuta todo en CPU con un kernel int8, sin PyTorch. Los tipos cuantizados comparten kernel, por lo que rinden a la misma velocidad y solo cambian en tamano y precision.

Fidelidad frente al modelo en fp32 (medida descomprimiendo cada archivo y ejecutandolo en el mismo modelo de PyTorch; 500 ejemplos de validacion, concordancia y coseno):

| Tipo | Concordancia con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 0,9998 |
| Q8_0 | 100,00 | 0,9992 |
| Q6_K | 100,00 | 0,9992 |
| Q5_K_M | 100,00 | 0,9984 |
| Q4_K_M | 99,20 | 0,9836 |

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles (pipeline `text-classification`).
- Procesamiento por pares de frases: la API de ejemplo (`model.logits("first sentence", "second sentence (or omit)")`) acepta una o dos cadenas, lo que sugiere soporte de tareas de tipo NLI, similitud o pares de oraciones, aunque el autor no lo detalla.
- Inferencia en CPU pura mediante el runtime C++ de NexteraBERTv2.cpp, sin dependencia de PyTorch.
- Ejecucion mediante binding de Python (`nexterabertv2_cpp`) o CLI (`nexterabertv2-cli`), y tambien carga descomprimida en el modelo de PyTorch con `python/nexterabert_v2_gguf.py`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes ni modo razonamiento: es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- Clasificacion de textos cortos en japones e ingles en entornos sin GPU: el archivo Q4_K_M ocupa 24,4 MiB y se ejecuta con un kernel int8 en CPU, adecuado para servidores de bajo coste o Raspberry Pi.
- Filtrado y moderacion de contenidos en aplicaciones bilingues ja-en: el modelo puede puntuar documentacion, comentarios o mensajes y descartar los que pertenezcan a una clase no deseada, con latencia reducida por su tamano minimo.
- Clasificacion de pares de oraciones (equivalencia, implicacion, contradictorio) en tareas de busqueda o deduplicacion de registros, dado que la API de logits admite dos cadenas de entrada.
- Procesamiento por lotes en pipelines offline: los datos de velocidad indican que Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 (2,0x a 3,5x con lotes de 8) en Core Ultra 7 265K con 18 hilos, lo que permite clasificar grandes volumenes en CPU.
- Integracion en aplicaciones de escritorio o embebidas: al no requerir PyTorch y empaquetar pesos, tokenizador y cabeza en un solo GGUF de 24,4 MiB, el despliegue se reduce a copiar un archivo y enlazar el runtime C++.
- Prototipado rapido en cuadernos o servicios de Python sin GPU: el binding `nexterabertv2_cpp` permite cargar el archivo con `hf_hub_download` y obtener logits en pocas lineas.
- Etiquetado de datos a gran escala para construir datasets de entrenamiento: la baja huella (38,2 MiB en Q8_0, con 100,00% de concordancia con fp32 segun el autor) permite anotar corpus en maquinas modestas.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GLUE, JGLUE u otros) en la informacion disponible. Los unicos datos numericos son las metricas de fidelidad frente a fp32 (tabla anterior) y las de velocidad:

- Latencia de una secuencia en CPU (Core Ultra 7 265K, 18 hilos), medida sobre los encoders English extratiny, small y base: Q4_K_M en el runtime C++ es 2,3x a 5,0x mas rapido que PyTorch fp32 (2,0x a 3,5x para un lote de 8).
- Todos los tipos cuantizados rinden a la misma velocidad porque comparten kernel int8; el tipo solo afecta a tamano y precision.
- El runtime C++ cuantiza las activaciones de los tipos cuantizados a 8 bits; en los modelos comprobados, Q8_0 se mantuvo dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3.

No se han publicado resultados de benchmarks de tarea (accuracy, F1, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (ejecucion en CPU por diseno); el consumo de memoria en RAM es proporcional al tamano del archivo, entre 24,4 MiB (Q4_K_M) y 126,0 MiB (F32).
- GPU recomendadas: no se indica soporte de GPU en la model card; el runtime descrito es de CPU con kernel int8.
- Compatibilidad con GPU de consumo: no aplica segun la documentacion disponible.
- Opciones de despliegue: runtime C++ de NexteraBERTv2.cpp (`cmake -B build && cmake --build build --config Release -j`, ejecutable `nexterabertv2-cli`), binding de Python `nexterabertv2_cpp` o carga descomprimida en PyTorch con `python/nexterabert_v2_gguf.py`. No compatible con llama.cpp (`llama-server`, `llama-embedding`) ni, por tanto, con las herramientas que dependen de el.
- Latencia y throughput: no se publican cifras absolutas; solo las mejoras relativas citadas (2,3x a 5,0x frente a PyTorch fp32 en una secuencia, 2,0x a 3,5x en lotes de 8, medidos en Core Ultra 7 265K con 18 hilos).

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar rendimiento de tarea con alternativas como distilbert-base-multilingual-cased, multilingual-MiniLM u otros encoders bilingues ja-en. A modo orientativo, esta es la comparativa estructural que puede deducirse de los datos disponibles:

| Aspecto | NexteraBERTv2-JaEn-extratiny (GGUF) | Encoder tipo BERT multilingue estandar | no disponible (otras alternativas) |
|---|---|---|---|
| Parametros | no disponible (etiqueta "extratiny") | cientos de millones en variantes base | no disponible |
| Contexto | no disponible | 512 tokens en la arquitectura original | no disponible |
| Idiomas | ja, en | multilingue | no disponible |
| Licencia | cc-by-sa-4.0 | Apache 2.0 en algunos distilBERT | no disponible |
| Despliegue | CPU sin PyTorch, runtime C++ propio | usualmente PyTorch/ONNX | no disponible |
| Precargado en llama.cpp | no | no | no |

## Limitaciones y advertencias

- No se ha publicado informacion sobre sesgos del modelo, datos de entrenamiento ni evaluaciones de robustez; debe asumirse riesgo de sesgo no documentado.
- Al ser un modelo de clasificacion por encoder, no genera texto con fundamento y no alucina en sentido generativo, pero puede clasificar de forma incorrecta con alta confianza; el autor no reporta calibracion ni curvas de fiabilidad.
- No hay datos sobre longitud de contexto maxima; se desconoce si cumple los 512 tokens habituales de los encoders BERT. Los textos largos pueden truncarse o fallar.
- Solo soporta japones e ingles; no se ha evaluado el comportamiento en castellano ni en otros idiomas.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia cualquier obra derivada; hay que revisar la compatibilidad en productos comerciales o cerrados antes de integrarlo.
- Los archivos GGUF no son compatibles con llama.cpp ni con las herramientas que lo usan (`llama-server`, `llama-embedding`); requieren el runtime de NexteraBERTv2.cpp. El nombre "GGUF" puede inducir a error en despliegues basados en llama.cpp.
- El autor no reporta metricas de calidad de la tarea (accuracy, F1); las unicas cifras de fidelidad comparan los archivos GGUF con el modelo en fp32, no con el estado del arte.
- Posible riesgo de sobrepromesa en la cuantizacion: Q4_K_M baja la concordancia al 99,20% y el coseno a 0,9836 en los 500 ejemplos medidos por el autor; conviene validar el archivo elegido contra el modelo original en el dominio concreto de uso.
- El runtime C++ cuantiza activaciones a 8 bits; segun el autor, Q8_0 se mantuvo dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3, pero solo se comprobaron algunos modelos.
- No se ha documentado soporte de GPU; para inferencia a gran escala el modelo depende exclusivamente de CPU.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
