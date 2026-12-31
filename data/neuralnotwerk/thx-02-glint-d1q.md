# NeuralNotwerk/THX-02-Glint-d1q

## Resumen

THX-02-Glint-d1q es una conversion cuantizada del modelo HAL-X-AI/THX-02 realizada por NeuralNotwerk para su uso exclusivo en Glint Decision Server (`gds`), un servidor especializado en responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El repositorio no contiene un modelo generativo al uso, sino un conjunto de builds calibrados en formatos `d1q` (enteros y float de baja precision) sobre 200 matrices del modelo base (almacenadas como 208 lineares enteros), mas una torre de vision sin cuantizar.

La relevancia de esta publicacion radica en su enfoque de despliegue: en lugar de ofrecer un checkpoint unico, el autor publica seis variantes de cuantizacion (w8a8, w4a8, int4 mixto, int4 completo, FP8 y MXFP8) con informes de desviacion frente al modelo en float32 y velocidades medidas por backend (CPU, SYCL, HIP, CUDA, Vulkan, Metal y NPU Rockchip RK3588). El modelo se entrega con licencia Apache 2.0, aunque su uso queda restringido de facto al runtime Glint Decision Server, ya que los pesos no son compatibles con los formatos habituales de inferencia generica. No se dispone de datos sobre parametros totales, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base HAL-X-AI/THX-02; inferido transformer con torre de vision y capas gdn y de attention por la nomenclatura de las matrices) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8), int4 x int8 (w4a8), int4 mixto con secciones criticas int8, int4 x int4 completo, FP8 E4M3, MXFP8 E4M3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.d1q.safetensors` (formato propietario de Glint Decision Server); la torre de vision en safetensors sin cuantizar |
| Tamano del repositorio | 55.2 GB |
| Tamano de los checkpoints | 4.35 GB (w4a8 e int4-all), 5.80 GB (int4 mixto), 6.13 GB (w8a8 y FP8), 6.24 GB (MXFP8) |
| Modelo base | HAL-X-AI/THX-02 |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base, pero la tabla de matrices publicada por el autor indica que THX-02 cuenta con al menos 32 capas (L0-L31) y distingue entre bloques `feed-forward input`, `feed-forward output`, `gdn_in`, `gdn_out`, `attention input` y `attention output`, lo que sugiere un transformer hibrido con capas de mecanismo recurrente o linear attention (gdn) intercaladas con atencion clasica. Ademas, incluye una torre de vision y un proyector (`thx-02.vision.safetensors`) para procesamiento de imagenes.

El proceso de cuantizacion descrito no recurre a un redondeo simple: segun la model card, los codigos de peso se resolvieron con GPTQ contra estadisticas de activacion de peticiones reales, y las escalas de peso se obtuvieron mediante una busqueda sobre esas mismas estadisticas. Los ficheros enteros usan un factor de paso calibrado por matriz, mientras que los de float toman el paso de cada fila en tiempo de ejecucion a partir de su valor maximo, con el ruido generado contabilizado en la resolucion de los pesos. El autor informa de la desviacion frente al modelo en float32 en 236 respuestas de evaluacion, permitiendo comparar directamente la fidelidad de cada variante.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: el modelo esta ajustado al formato `noul`, `choice` y `score` del Glint Decision Server.
- Clasificacion de texto: el pipeline declarado en Hugging Face es text-classification.
- Procesamiento de imagenes: disponible solo si se carga ademas `thx-02.vision.safetensors` (torre de vision y proyector sin cuantizar).
- Ejecucion en GPU de Intel, AMD y NVIDIA, CPU, Metal (Apple), Vulkan y NPU Rockchip RK3588, segun los backends documentados.
- Multiples formatos numericos optimizados para hardware distinto: int8 nativo, FP8 nativo en NVIDIA Blackwell (no probado por el autor), MXFP8, int4 nativo en complementos que lo soportan.
- No se documentan capacidades de generacion libre de texto, tool calling, agentes ni razonamiento multi-paso; estas deberian considerarse fuera del alcance del runtime Glint.

## Casos de uso

- Sistemas de decision en tiempo real: el modelo responde preguntas tipadas sobre un estado, lo que permite integrarlo como motor de puntuacion o seleccion en pipelines de recomendacion o enrutado con latencias de milisegundos en GPU.
- Despliegue en portatiles con CPU: la build w8a8 intr8 produce 58 tokens/s en CPU, suficiente para clasificacion interactiva o puntuacion de contenidos sin acelerador.
- Inferencia de alto rendimiento en GPU NVIDIA hasta Ada: la build w8a8 reporta 8.173 tokens/s en CUDA con 0 de 236 respuestas modificadas, lo que la hace apta para procesar lotes grandes de consultas en entornos de datos.
- Ejecucion en GPUs AMD HIP: la build w8a8 nativa rinde 6.563 tokens/s con 1 de 236 respuestas modificadas, adecuada para infraestructuras con MI200/MI300 o Radeon.
- Inferencia en equipos Apple Silicon: la build w8a8 nativa via Metal a 2.794 tokens/s (4 cambios de 236) permite desplegar localmente en Mac.
- Integracion en sistemas embebidos: la build w8a8 esta preparada para la NPU del Rockchip RK3588 (no probada por el autor), lo que habilita clasificacion local en hardware de bajo consumo.
- Control de fidelidad en produccion: la build int4 mixto mantiene secciones criticas (attention y gdn) en int8 mientras comprime las feed-forward a int4, con solo 2 de 236 respuestas modificadas y 5.80 GB, equilibrando tamano y precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si publica metricas de fidelidad y velocidad de sus builds internas, que se reproducen como referencia:

| Build | Tamano | Respuestas modificadas (peor pasada) | Desviacion media / p99 / max | Velocidad destacada |
|---|---|---|---|---|
| w8a8 | 6.13 GB | 4 de 236 (1,7%) | 0,0087 / 0,093 / 0,116 | 8.173 t/s CUDA; 6.563 t/s HIP; 3.804 t/s SYCL; 2.794 t/s Metal |
| w4a8 | 4.35 GB | 6 de 236 (2,5%) | 0,0210 / 0,125 / 0,174 | no disponible en GPU |
| int4 (mixto) | 5.80 GB | 2 de 236 (0,8%) | 0,0103 / 0,049 / 0,075 | 2 de 236 en SYCL |
| int4-all | 4.35 GB | 28 de 236 (11,9%) | 0,1044 / 0,490 / 0,542 | no recomendado por el autor |
| FP8 | 6.13 GB | 2 de 236 (0,8%) | 0,0102 / 0,048 / 0,070 | no disponibles |
| MXFP8 | 6.24 GB | 3 de 236 (1,3%) | 0,0104 / 0,061 / 0,093 | no disponibles |

## Requisitos de hardware

- Memoria: la build mas ligera ocupa aproximadamente 4.35 GB en disco y en memoria; la familia FP8/w8a8 ocupa 6.13-6.24 GB. La torre de vision se carga aparte solo si se procesan imagenes.
- GPU NVIDIA: backends CUDA documentados hasta Ada (w8a8 probado a 8.173 t/s); Blackwell es nativo para FP8 pero el autor no lo ha probado.
- GPU AMD: backends HIP documentados, con w8a8 nativo a 6.563 t/s.
- GPU Intel: backend SYCL con w8a8 nativo a 3.804 t/s.
- Apple Silicon: backend Metal, w8a8 nativo a 2.794 t/s.
- CPU: la build w8a8 corre a 58 t/s, ademas de los backends Vulkan para Intel, AMD y NVIDIA (w8a8 nativo entre 2.516 y 2.794 t/s).
- Hardware embebido: NPU Rockchip RK3588 contemplada, sin pruebas reportadas por el autor.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`); no se ha documentado soporte para vLLM, llama.cpp, TGI ni Ollama dado el formato propietario `d1q`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables en la misma categoria de clasificacion calibrada para hardware especifico. Como referencia interna, las propias builds del repositorio se comparan entre si en la seccion de benchmarks.

## Limitaciones y advertencias

- Compatibilidad restringida: la model card incide en que los archivos "solo se ejecutan en Glint"; no son cargables en runtimes habituales. Hay que disponer de Glint Decision Server para su uso.
- Fidelidad insuficiente en algunas builds: las builds w8a8, w4a8 e int4-all estan marcadas por el autor como "fuera de nuestros limites", con 1,7%, 2,5% y 11,9% de respuestas modificadas respectivamente. La int4-all esta explicitamente no recomendada.
- Hardware no probado: FP8 nativo en Blackwell, NPU RK3588 y varios backends Vulkan/HIP quedan sin verificar por el autor, por lo que el rendimiento y la exactitud en ese hardware son desconocidos.
- Idiomas no documentados: la model card no especifica el soporte de idiomas; el modelo base HAL-X-AI/THX-02 tampoco los detalla en la ficha.
- Sesgos y alucinaciones: no hay informacion publicada sobre sesgos, tasas de error fuera del conjunto de 236 respuestas evaluadas o riesgos de alucinacion. El dominio de respuesta es cerrado (`noul`, `choice`, `score`), lo que limita pero no elimina esos riesgos.
- Licencia: Apache 2.0 permite uso comercial, pero la dependencia del runtime Glint puede condicionar el despliegue segun las condiciones del proyecto.
- Contexto y parametros desconocidos: no se publican tamanos de ventana ni numero de parametros, lo que impide dimensionar despliegues por encima de las cifras de memoria y throughput documentadas.
- Torree de vision no cuantizada: `thx-02.vision.safetensors` conserva los bytes originales, con lo que su peso puede dominar el consumo si solo se necesita texto.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/THX-02-Glint-d1q
- Modelo base: https://huggingface.co/HAL-X-AI/THX-02
- Repositorio del runtime: https://github.com/NeuralNotwerk/Glint-Decision-Server
- No se han encontrado otros enlaces (papers, blogs o demos) en la informacion proporcionada.
