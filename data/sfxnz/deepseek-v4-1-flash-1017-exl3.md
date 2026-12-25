# sfxnz/DeepSeek-V4.1-Flash-1017-EXL3

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3 es un pack cuantizado en formato EXL3 del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, publicado por el usuario sfxnz. No es un modelo entrenado desde cero, sino una recodificacion de los pesos del modelo original para reducir su huella de memoria y permitir su despliegue en hardware de consumo y estaciones de trabajo locales, en particular en configuraciones de 2 nodos NVIDIA DGX Spark con GPU GB10.

El modelo base emplea una arquitectura MoE (mixture of experts) del tipo transformer, con soporte multimodal de entrada imagen-texto (pipeline image-text-to-text) y un drafter DSpark/MTP integrado para decodificacion especulativa. La version EXL3 mantiene intactos los tensores del drafter, el lm_head en MXFP8 y el resto de matrices fuera de los expertos enrutados, recodificando unicamente estos ultimos con trellis EXL3 MCG de K mixto (K en {2,3,4} por capa y grupo de proyeccion) hasta una media exacta de 2,70 bits por peso.

Su relevancia actual radica en que permite servir un MoE de gran tamano con tensor-parallel 2 sobre dos DGX Spark, algo inviable con los pesos nativos MXFP4/MXFP8 (aproximadamente 510 GB). El pack ocupa 405 GB en el repositorio, se distribuye bajo licencia MIT y requiere un fork especifico de vLLM/ExLlamaV3 para cargar el K mixto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con decodificacion especulativa (DSpark/MTP) y soporte multimodal imagen-texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana configurable; los benchmarks reportan ventanas de 500.000 y 1.048.576 tokens, con KV cache de 3.038.615 tokens a batch 8192 |
| Tipos de cuantizacion | EXL3 MCG trellis con K mixto {2,3,4} en expertos enrutados (2,70 bpw de media); lm_head en MXFP8; resto de tensores en dtype original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | EXL3 (shards compatibles con vLLM y ExLlamaV3); tablas Engram en NVMe |
| Tamano del repositorio | 405 GB (shards Engram de ~95 GiB cada uno) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE transformer con atencion estandar, expertos enrutados, un drafter DSpark/MTP para decodificacion especulativa y tablas Engram almacenadas en disco y cargadas en tiempo de servicio. El pack EXL3 recodifica exclusivamente los expertos enrutados usando cuantizacion trellis EXL3 MCG con valores enteros de K en {2,3,4} por capa y grupo de proyeccion, calibrada con Hessianas de activacion reales y con K asignado segun la sensibilidad medida del modelo oficial. El lm_head se mantiene en MXFP8 y el resto de tensores (drafter DSpark, atencion, embeddings) conserva los dtypes del modelo fuente.

No se dispone de datos sobre el entrenamiento del modelo base en la informacion proporcionada: no se indican el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o refuerzo. Tampoco se documenta en la model card si el modelo incorpora una fase de razonamiento extendido; los benchmarks mencionan una metrica de "think" al 97,5%, lo que sugiere la presencia de etiquetas think en el formato de salida, aunque su funcionamiento no se describe en detalle.

## Capacidades

- Generacion de texto multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text); el benchmark de auditoria incluia una prueba de vision ("vision Red").
- Razonamiento: soporta modo de razonamiento con etiquetas think (97,5% en la auditoria).
- Codigo y matematicas: los benchmarks reportan GSM8K al 98% y NLL de 0,14583.
- Tool calling / function calling: probado al 100% en la auditoria de la API.
- Capacidades de agente: compatibilidad con gateway API estilo OpenAI en el puerto 8000 del nodo head; el recall largo en contexto ("needle") obtiene 9/9.
- Multilingue: no disponible (los idiomas soportados no figuran en la ficha).
- Decodificacion especulativa integrada (DSpark/MTP) con verificacion adaptativa k=5 a 1-2 sesiones y k=3 a 3-4 sesiones en configuraciones anteriores.

## Casos de uso

- Despliegue local en dos DGX Spark: el proposito declarado del pack es servir el modelo con tensor-parallel 2 sobre dos GB10 enlazados por ConnectX RoCE, con un script `run.sh` que arranca vLLM y el gateway de API DeepSeek. Es el escenario para el que se diseno la cuantizacion de 2,70 bpw.
- Atencion al cliente en local: con ventanas de hasta 500K o 1M tokens y una KV cache de mas de 3 millones de tokens a batch 8192, el modelo puede atender sesiones multi-turno muy largas sin salir de la infraestructura propia.
- Asistentes con vision: la pipeline image-text-to-text permite procesar imagenes junto a texto, por ejemplo para soporte tecnico sobre capturas o documentos escaneados.
- Automatizacion con tool calling: la auditoria de la API pasa al 100% en herramientas, por lo que es apto para agentes que invocan funciones externas mediante la interfaz compatible con OpenAI.
- Generacion de codigo estructurado: los benchmarks de decodificacion estructurada alcanzan 120,9 tok/s en greedy, lo que lo hace adecuado para generacion de JSON o salidas con esquema fijo.
- Investigacion sobre inferencia especulativa: la combinacion de drafter DSpark, K mixto y KV cache FP8 sin perdidas permite estudiar tecnicas de decodificacion especulativa y cuantizacion en hardware de gama media alta.

## Benchmarks y rendimiento

Resultados medidos por el autor en 2 nodos DGX Spark (imagen `e22-perf7`, reloj de GPU bloqueado a 2.200 MHz, caches de host volcadas):

| Metrica | Valor (`e22-perf7`) |
|---|---|
| Decodificacion C1 prose (512 tokens, t=0.2) | 41,2 tok/s (rango 41,0-42,5) |
| Greedy C1 prose / structured | 53,9 / 120,9 tok/s (pico 59,3 / 124,2) |
| Agregado C4 prose / structured | 102,4 / 279,3 tok/s |
| Prefill en frio 4K / 16K / 64K | 2.684 / 4.059 / 4.499-4.572 tok/s |
| TTFT con prompt corto (max_tokens=1) | 91,0 / 118,1 ms (minimo 89,1 ms) |
| Capacidad de KV cache (ventana 500K, batch 8192) | 3.038.615 tokens (8,0 GiB FP8 sin perdidas) |
| Arranque en frio (DROP_HOST_CACHES=1) | 66,0 s listo / 82,3 s total a 8 GiB |
| NLL | 0,14583 |
| GSM8K | 98% |
| Modo think | 97,5% |
| MMLU | 92,54% (211/228) |
| Tool calling | 100% |
| Needle (recall en contexto) | 9/9 |
| Vision | prueba superada ("Red") |
| served_kl | 0,0260 |

No se han publicado resultados estandarizados de MMLU, HumanEval o GSM8K comparados con modelos externos en la informacion disponible; los datos anteriores son metricas propias del autor.

## Requisitos de hardware

- Dos nodos NVIDIA DGX Spark (GB10) con tensor-parallel 2, enlazados por cable directo ConnectX RoCE; IPs por defecto `HEAD_IP=10.100.8.1`, `WORKER_HOST=spark2`, interfaz `enp1s0f1np1` y dual-rail RoCE `rocep1s0f1,roceP2p1s0f1`.
- Aproximadamente 450 GB de disco libre por nodo; los dos shards Engram ocupan unos 95 GiB cada uno y se mantienen en NVMe en tiempo de servicio.
- Docker y `hf` (o `huggingface-cli`) instalados en ambos nodos, con SSH sin contrasena del head al worker.
- Las wheels estandar de vLLM y ExLlamaV3 no cargan el modelo; se necesita la imagen especifica `dsv41-flash-exl3-sm121:e22-perf7` que construye el script de receta.
- No cabe en una GPU de consumo unica: los pesos nativos MXFP4/MXFP8 ocupan unos 510 GB y el pack EXL3 sigue siendo de 405 GB en repositorio, por lo que el escenario objetivo es la pareja de DGX Spark.
- No hay datos de despliegue con vLLM estandar, llama.cpp, Ollama o TGI en la informacion disponible; el unico backend documentado es vLLM sobre ExLlamaV3 con tensor-parallel 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-EXL3 (este) | no disponible (2,70 bpw en expertos) | Hasta 1.048.576 tokens | 41,2 tok/s C1 prose; MMLU 92,54%; GSM8K 98% en 2x DGX Spark | MIT | Hugging Face, repo de 405 GB |
| DeepSeek-V4.1-Flash-1214-EXL3 | no disponible | no disponible | 58,61 tok/s C1 prose y 5.000 tok/s prefill 64K en Round 48 | MIT | Hugging Face; reemplaza al 1017 para despliegues nuevos |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face; pesos nativos MXFP4/MXFP8 de ~510 GB, no caben en 2x Spark |

El pack 1214 supera al 1017 en las metricas publicadas por el autor, por lo que este ultimo queda como referencia historica.

## Limitaciones y advertencias

- El checkpoint 1017 esta marcado como sustituido por el 1214 para despliegues nuevos en la propia model card.
- Requiere una imagen de vLLM/ExLlamaV3 parcheada; las wheels estandar no pueden cargar el K mixto de la cuantizacion.
- La cuantizacion a 2,70 bpw introduce perdida frente a los pesos nativos; el autor reporta served_kl de 0,0260, pero no se detalla el impacto por tarea.
- El modelo es de proposito general pero no se documentan sesgos, idiomas soportados ni riesgos de alucinacion en la informacion disponible.
- La licencia MIT del pack aplica a la recodificacion; no se especifica la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, lo que conviene verificar antes de uso comercial.
- El despliegue exige dos nodos DGX Spark y ~900 GB de disco agregado, lo que limita su portabilidad a entornos de investigacion con ese hardware.
- La longitud de contexto maxima practica (500K o 1M tokens) depende de la configuracion de KV cache y del batch; reducciones de ventana reducen el consumo de memoria pero no se documentan efectos sobre la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack sucesor: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Explorador de configs DGX Spark: https://huggingface.co/spaces/sfxnz/dgx-spark-fit-explorer
- Recetas para Spark: https://github.com/sfxnz/spark-recipes
- Herramienta de benchmark Sparkline: https://github.com/sfxnz/sparkline
- Receta de despliegue 2x DGX Spark: https://github.com/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw-vLLM-2x-DGX-Spark.git
