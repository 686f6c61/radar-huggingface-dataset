# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jsnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli, un encoder de arquitectura NexteraBERTv2 afinado para clasificacion de secuencias (sequence classification) en japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y esta pensado como una alternativa ligera y ejecutable en CPU sin dependencias de PyTorch.

El modelo resuelve el problema de desplegar clasificadores tipo BERT en entornos donde PyTorch no es viable o resulta demasiado pesado: los ficheros GGUF son autocontenidos (pesos, hiperparametros, tokenizer y cabeza de clasificacion) y se ejecutan con el runtime en C++ NexteraBERTv2.cpp mediante un kernel int8. El repositorio ocupa 0,5 GB y las cuantizaciones van desde 204,6 MiB en F32 hasta 43,1 MiB en Q4_K_M.

Es relevante ahora porque demuestra que los formatos GGUF y ggml pueden aplicarse fuera del ecosistema llama.cpp a encoders de clasificacion puros, manteniendo precision casi identica a fp32 (Q8_0 a 0,4 puntos y Q4_K_M a 1,3 puntos) y acelerando la inferencia entre 2,3x y 5,0x frente a PyTorch fp32 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT, sequence classification) |
| Parametros totales | no disponible (variante "tiny"; el repo del modelo cuantizado pesa 0,5 GB) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

La arquitectura es NexteraBERTv2, un encoder tipo BERT con cabeza de clasificacion de secuencias; el modelo base fue afinado sobre la tarea jsnli (inferencia de lenguaje natural en japones). El proceso de cuantizacion se realizo con NexteraBERTv2.cpp y afecta unicamente a las matrices bidimensionales de las capas lineales y a la matriz de embeddings: los parametros de normalizacion, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float32. En las cuantizaciones de tipo K, las filas deben ser multiplo de 256 pesos; las restantes usan el tipo uniforme mas cercano siguiendo la regla de llama.cpp.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible. La innovacion tecnica destacable es el runtime propio: cada fichero GGUF es autocontenido y se ejecuta en CPU con el runtime C++ de NexteraBERTv2.cpp (CLI `nexterabertv2-cli` o su binding de Python), que ademas cuantiza las activaciones a 8 bits en los tipos cuantizados. Todos los tipos cuantizados comparten el mismo kernel int8, por lo que la velocidad es identica y el tipo solo cambia tamano y precision.

## Capacidades

- Clasificacion de secuencias de texto (pipeline text-classification), incluida la inferencia de lenguaje natural en japones e ingles.
- Gestion de pares de frases mediante la API `logits(primera_frase, segunda_frase)`, con opcion de omitir la segunda frase.
- Inferencia en CPU sin PyTorch, mediante el runtime C++ NexteraBERTv2.cpp o su binding de Python.
- Carga descomprimida en PyTorch mediante `python/nexterabert_v2_gguf.py` (mas pequeno en disco, no mas rapido).
- No dispone de generacion de texto, tool calling, capacidades agenticas, vision ni audio: es un encoder de clasificacion.
- Compatibilidad con formatos de cuantizacion ggml/llama.cpp a nivel de fichero (F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M).

## Casos de uso

- Clasificacion de pares de frases japon-ingles en tiempo real: permite determinar si dos frases se implican, se contradicen o son neutras, util para sistemas de preguntas y respuestas o verificacion de hechos.
- Deteccion de duplicados y near-duplicates en catalogos bilingues: el modelo compara cadenas y devuelve logits de similitud, ideal para deduplicar registros en japones e ingles.
- Filtrado de contenido en pipelines de datos de entrenamiento: se puede integrar en un script de preprocesado en Python con el binding `nexterabertv2_cpp` para etiquetar pares de oraciones a bajo coste en CPU.
- Despliegue en entornos edge o servidores sin GPU: al no requerir PyTorch y ejecutarse con un runtime C++ de 43 MiB en Q4_K_M, cabe en contenedores minimos o dispositivos con poca memoria.
- Moderacion y enrutado de peticiones en servicios backend con CPU exclusiva: la latencia reducida (2,3x-5,0x frente a PyTorch fp32) permite procesar lotes en pipelines de microservicios.
- Clasificacion de tickets o formularios bilingues: el encoder etiqueta categorias a partir de pares de texto (consulta/respuesta) sin necesidad de infraestructura GPU.
- Evaluacion offline de modelos NLI en investigacion: permite reproducir mediciones de agreement con fp32 y comparar cuantizaciones en un entorno CPU determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reporta la concordancia de cada cuantizacion con el modelo fp32 sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder):

| Tipo | Concordancia con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9999 |
| Q6_K | 99,60 | 0,9999 |
| Q5_K_M | 99,00 | 0,9983 |
| Q4_K_M | 97,80 | 0,9977 |

En cuanto a velocidad, se indica que Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 (2,0x a 3,5x con batch de 8), medido con un Core Ultra 7 265K a 18 hilos sobre encoders en ingles extratiny/small/base.

## Requisitos de hardware

- VRAM estimada: no aplica para el runtime C++, que ejecuta en CPU. En caso de usarse el script de carga en PyTorch, el modelo descomprimido en fp32 ocupa ~204,6 MiB de pesos mas overhead de PyTorch.
- GPU recomendadas: no especificadas por el autor; el runtime C++ esta orientado a CPU.
- Cabe en cualquier equipo consumer: el fichero Q4_K_M son 43,1 MiB, el Q8_0 59,2 MiB y el F32 completo 204,6 MiB.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o binding `nexterabertv2_cpp`), o carga descomprimida en PyTorch con `nexterabert_v2_gguf.py`. Los ficheros NO se cargan en `llama-server` ni en `llama-embedding` de llama.cpp porque llama.cpp no conoce esta arquitectura.
- Latencia y throughput: Q4_K_M entre 2,3x y 5,0x mas rapido que PyTorch fp32 en CPU (2,0x-3,5x con batch de 8) sobre Core Ultra 7 265K a 18 hilos. Todos los tipos cuantizados tienen la misma velocidad por compartir kernel int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jsnli-gguf | no disponible (variante tiny) | no disponible | GGUF | CC-BY-SA-4.0 | Encoder NLI ja/en, runtime C++ propio |
| RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli | no disponible | no disponible | PyTorch | CC-BY-SA-4.0 | Modelo base sin cuantizar |
| Otros encoders NLI ja/en (p. ej. BERT de Hugging Face) | no disponible en esta ficha | no disponible | safetensors/GGUF via llama.cpp | variable | Requieren PyTorch o soporte especifico de la arquitectura en llama.cpp |

No se dispone de datos comparativos de terceros en la informacion proporcionada. El principal diferencial frente al modelo base es el formato y runtime (GGUF + C++ frente a PyTorch).

## Limitaciones y advertencias

- Es un modelo de clasificacion de secuencias estrictamente acotado: no genera texto, no soporta tool calling ni capacidades agenticas.
- Compatibilidad: los GGUF generados no cargan en llama.cpp (`llama-server` ni `llama-embedding`), pese a usar el contenedor y los tipos ggml; obliga a dependerse de NexteraBERTv2.cpp.
- La cuantizacion Q4_K_M pierde 2,2 puntos de concordancia con fp32 frente a F32/F16; en aplicaciones sensibles conviene Q8_0 o Q6_K.
- Riesgo de sesgos y alucinacion no esta documentado por el autor en la informacion disponible; al ser un clasificador, el riesgo de alucinacion no aplica igual que en un modelo generativo, pero si el posible sesgo en las etiquetas NLI.
- Idiomas limitados a japones e ingles: no se garantiza rendimiento con otras lenguas.
- Licencia CC-BY-SA-4.0: uso comercial permitido con atribucion, pero con obligacion de compartir obras derivadas bajo la misma licencia (share-alike), lo que puede resultar restrictivo en productizacion.
- Longitud de contexto no declarada: no se puede planificar con un limite fiable.
- La informacion sobre datos de entrenamiento y composicion del dataset del modelo base no esta disponible en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
