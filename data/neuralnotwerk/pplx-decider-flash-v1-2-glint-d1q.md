# NeuralNotwerk/pplx-decider-flash-v1.2-Glint-d1q

## Resumen

`pplx-decider-flash-v1.2-Glint-d1q` es una conversión cuantizada del modelo base `perplexity-ai/pplx-decider-flash-v1.2` de Perplexity AI, publicada por el usuario NeuralNotwerk. No es un modelo nuevo ni un ajuste fino: es un paquete de pesos re-codificados en los formatos propietarios `d1q` (enteros y coma flotante de baja precisión) que consume el Glint Decision Server (`gds`), un servidor ligero orientado a responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado dado.

El interés practico de esta publicacion esta en el empaquetado: incluye 200 matrices del modelo de lenguaje (almacenadas como 208 capas lineales) re-codificadas en formatos de 8 y 4 bits, calibradas con GPTQ sobre estadisticas de activacion de peticiones reales, y deja el torre de vision sin cuantizar. El repositorio ofrece una matriz comparativa de precision, tamano, portabilidad por backend (CPU, SYCL, HIP, CUDA, Vulkan, Metal, NPU Rockchip) y fidelidad frente al modelo en float32.

Es relevante ahora porque permite ejecutar un modelo de decision de gran tamano en hardware de matriz entera de Intel, AMD y NVIDIA, o en CPU, con ficheros de 4,35 a 6,13 GB, aunque el propio autor marca varias de las variantes de 4 bits como fuera de sus limites de tolerancia. El modelo solo funciona dentro de Glint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el modelo base incluye torre de vision, proyector, capas de atencion y bloques `gdn_in`/`gdn_out`; no se detalla el tipo de transformer) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | w8a8 (int8 x int8), w4a8 (int4 x int8), int4 mixto (secciones criticas en int8), int4-all (todo int4), FP8 E4M3 con una escala por fila, MXFP8 (E4M3 con escala potencia de dos cada 32 elementos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formatos `d1q` (enteros y float de baja precision); vision en safetensors sin cuantizar; carpeta `release/` con los ficheros originales que lee `gds` |

Tamano del repositorio completo: 55,5 GB. Tamano por fichero: 4,35 GB (w4a8 e int4-all), 5,80 GB (int4 mixto), 6,13 GB (w8a8 y fp8).

## Arquitectura y entrenamiento

La informacion disponible describe unicamente el proceso de cuantizacion, no la arquitectura interna del modelo base. Todos los ficheros estan calibrados: GPTQ resolvio cada codigo de peso contra estadisticas de activacion procedentes de peticiones reales, y las escalas de peso se obtuvieron mediante busqueda sobre esas mismas estadisticas, sin redondeo directo. En los ficheros enteros se aplica un factor de paso calibrado por matriz para las entradas; en los ficheros de coma flotante el paso de cada fila se toma en tiempo de ejecucion de su valor maximo, y los pesos se resolvieron contando con el ruido que esto introduce.

La cuantizacion afecta a 200 matrices del modelo de lenguaje (208 lineas lineales). El torre de vision y su proyector se copian byte a byte del original, sin cuantizar. La variante `int4` reserva el 81 % del trabajo de multiplicacion y el 50 % del fichero a int8 x int8, dejando int4 x int4 solo en el 19 % del computo (salidas feed-forward de L21 a L30 y entradas feed-forward de L22 a L30); el resto de capas (`gdn_in`, `gdn_out`, atencion de entrada y salida) permanece en 8 bits. No se indican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de texto: el pipeline declarado es `text-classification`.
- Resolucion de preguntas tipadas sobre un estado: `noul`, `choice` y `score`, segun la descripcion del Glint Decision Server.
- Uso como modelo de decision dentro de la arquitectura cliente-servidor de Glint; no esta pensado para generar texto libre.
- Procesamiento de imagenes: disponible solo si se carga `pplx-decider-flash-v1.2.vision.safetensors`, que contiene la torre de vision y el proyector originales sin cuantizar.
- Ejecucion en backends de matriz entera: CPU, SYCL (Intel), HIP (AMD), CUDA (NVIDIA hasta Ada, y Blackwell con formatos nativos), Vulkan (Intel, AMD, NVIDIA), Metal (Apple) y NPU Rockchip RK3588.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, audio y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutado de decisiones con preguntas tipadas: el modelo responde a consultas `choice`, `score` y `noul` sobre un estado, lo que permite construir clasificadores de intencion o selectores de accion dentro del Glint Decision Server sin generar texto libre.
- Despliegue en servidores sin GPU dedicada: la variante w8a8 corre en CPU a 59 tokens/s en la medicion del autor, suficiente para tareas de clasificacion de baja concurrencia en entornos donde no hay acelerador.
- Inferencia de alto rendimiento en GPU de matriz entera: con w8a8 nativo se miden 8.266 tokens/s en CUDA hasta Ada, 6.602 en HIP y 3.804 en SYCL, cifras adecuadas para servir decisiones en linea con latencia baja.
- Integracion en equipos con GPU Intel o AMD: las variantes w8a8 y fp8 son nativas en SYCL y HIP respectivamente (2.516 y 2.636 tokens/s en Vulkan Intel/AMD), lo que evita depender del ecosistema CUDA.
- Clasificacion de documentos con componente visual: cargando la torre de vision sin cuantizar se pueden incorporar imagenes al estado evaluado, manteniendo la precision original en la parte visual.
- Despliegue en borde con NPU Rockchip RK3588: el repositorio documenta ejecucion nativa en esa NPU, aunque marcada como no probada; es una via para clasificacion local en dispositivos embebidos.
- Evaluacion de compromiso precision/tamano: los ficheros de 4,35 GB (w4a8, int4-all) permiten reducir el espacio en disco un 29 % respecto a w8a8, a costa de una degradacion documentada, util para entornos con memoria limitada que acepten ese intercambio.
- Portabilidad multiplataforma con Vulkan: las variantes w8a8 y fp8 se ejecutan mediante shader aritmetico en Vulkan sobre Intel, AMD y NVIDIA (2.516 a 2.790 tokens/s), lo que simplifica un despliegue unico en flotas heterogeneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si aporta una metrica de fidelidad propia: el numero de respuestas cambiadas de 236 y la distancia media, percentil 99 y maxima frente al modelo en float32, por fichero y por backend.

| Fichero | Tamano | Peor ejecucion: media / p99 / max | Respuestas cambiadas de 236 | Estado |
|---|---|---|---|---|
| w8a8 (int8 x int8) | 6,13 GB | 0,0085 / 0,067 / 0,074 | 2 (0,8 %) | Aceptado |
| w4a8 (int4 x int8) | 4,35 GB | 0,0205 / 0,121 / 0,163 | 7 (3,0 %) | Fuera de limites |
| int4 (mixto int4/int8) | 5,80 GB | 0,0120 / 0,079 / 0,102 | 2 (0,8 %) | Fuera de limites |
| int4-all (todo int4) | 4,35 GB | 0,1237 / 0,544 / 0,548 | 32 (13,6 %) | Fuera de limites; no recomendado |
| fp8 (E4M3) | 6,13 GB | 0,0104 / 0,058 / 0,062 | 0 (0,0 %) | Aceptado |

Rendimiento medido en w8a8 por backend: CPU 59 tokens/s (no juzgado), SYCL 3.804 tokens/s (2 cambiadas), HIP 6.602 tokens/s (0 cambiadas), CUDA hasta Ada 8.266 tokens/s (1 cambiada), Vulkan Intel 2.516 tokens/s (2 cambiadas), Vulkan AMD 2.636 tokens/s (1 cambiada), Vulkan NVIDIA 2.790 tokens/s (0 cambiadas). En int4 nativo por SYCL: 2 cambiadas. El resto de combinaciones de backend y fichero aparecen como no probadas en la tabla.

## Requisitos de hardware

- VRAM estimada: no se publica un desglose por VRAM; el tamano en disco de los pesos va de 4,35 GB (w4a8 e int4-all) a 6,13 GB (w8a8 y fp8), cifra que sirve como cota inferior de memoria para los pesos.
- GPU recomendadas: NVIDIA con CUDA hasta Ada para w8a8/int4 nativos; NVIDIA Blackwell para formatos nativos (incluido NVFP4, nunca probado por el autor); AMD con HIP (w8a8 nativo, FP8 nativo); Intel con SYCL (w8a8 nativo); Apple con Metal; NPU Rockchip RK3588.
- Cabe en GPU de consumo: no se especifica que modelos concretos. Los tamanos de 4,35 a 6,13 GB de pesos son compatibles con tarjetas de 8 a 12 GB si se anaden activaciones y el resto del runtime, dato no confirmado por el autor.
- Opciones de despliegue: exclusivamente el Glint Decision Server (`gds`), disponible en https://github.com/NeuralNotwerk/Glint-Decision-Server. La model card indica que el modelo "solo funciona en Glint". No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en w8a8, 8.266 tokens/s en CUDA hasta Ada, 6.602 en HIP, 3.804 en SYCL, 2.790 en Vulkan NVIDIA, 2.636 en Vulkan AMD, 2.516 en Vulkan Intel y 59 en CPU. Latencia en milisegundos no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `perplexity-ai/pplx-decider-flash-v1.2` (original) | Modelo de decision de Perplexity AI | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| `pplx-decider-flash-v1.2-Glint-d1q` (este) | Conversion cuantizada en formatos `d1q` | 4,35-6,13 GB por fichero (repo 55,5 GB) | No disponible | Apache 2.0 | Hugging Face; requiere Glint Decision Server |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria (modelos de decision cuantizados para servidor dedicado).

## Limitaciones y advertencias

- Restriccion de runtime: los pesos solo se cargan en el Glint Decision Server; no son intercambiables con pilas habituales de inferencia.
- Fidelidad documentada: w4a8, int4 mixto e int4-all estan marcados explicitamente como "fuera de nuestros limites" por el autor; int4-all cambia 32 de 236 respuestas (13,6 %) y aparece como "no recomendado".
- Cobertura de pruebas desigual: muchas combinaciones de backend y formato estan sin probar (Blackwell, Metal, NPU RK3588, varios casos de Vulkan e HIP). NVFP4 es nativo solo en Blackwell y el autor declara no haberlo ejecutado nunca alli.
- El torre de vision no esta cuantizada: los ficheros de vision mantienen los bytes originales, por lo que el ahorro de memoria no se aplica a esa parte.
- Idiomas no declarados: los campos de idioma figuran como no disponibles, por lo que no hay garantia de cobertura multilingue.
- Uso en produccion: los datos de fidelidad proceden de 236 respuestas en la peor ejecucion, una muestra pequena; conviene validar en el dominio concreto antes de desplegar.
- Sesgos y riesgo de alucinacion: no se documentan sesgos en la informacion disponible; al ser un modelo de clasificacion y decision, el riesgo principal es la clasificacion erronea, no la generacion de texto.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; es una publicacion de terceros sobre un modelo de Perplexity AI, no oficial del autor original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeuralNotwerk/pplx-decider-flash-v1.2-Glint-d1q
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Glint Decision Server (`gds`): https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de conversion: `RECIPE.md` dentro del repositorio
- Paper, blog y demo: no disponibles en la informacion proporcionada
