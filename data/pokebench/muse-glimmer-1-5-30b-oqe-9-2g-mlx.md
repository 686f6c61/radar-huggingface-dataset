# PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX

## Resumen
Muse-Glimmer-1.5-30B-oQe-9.2G-MLX es una cuantizacion mixta en formato MLX de Muse-Glimmer-1.5-30B, un modelo de lenguaje denso de 27,85B parametros (backbone de texto, con el codificador de vision eliminado) publicado por PokeBench. La ficha corresponde a un artefacto derivado: no es un entrenamiento nuevo, sino una compresion de precision mixta (oQe, weighted least squares con imatrix) disenada para ejecutarse integramente en la GPU Metal de un Mac con 16 GB de memoria unificada, dentro del limite por defecto de 12.124 MiB de working set de macOS.

El objetivo practico es resolver un cuello de botella muy concreto: los pesos originales del modelo base no caben en 16 GB sin trucos de sistema. Esta version deja el repositorio en 9,9 GB y, combinada con un modelo de borrador para decodificacion especulativa (DFlash2), logra entre 22 y 34 tokens por segundo en un Apple M2 Pro con 16 GB, frente a 0,08 t/s con el GGUF INT4 oficial en esa misma maquina segun el autor.

Su relevancia ahora es doble: por un lado muestra una receta de cuantizacion reproducible (imatrix de 417 tensores, asignacion de precision por sensibilidad) para modelos densos de casi 28B en hardware de consumo Apple Silicon; por otro, documenta con detalle el compromiso entre calidad y velocidad (perplejidad WikiText-2 de 9,81 frente a 7,77 del Q8_0 de referencia). Licencia Apache 2.0 y pipeline text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone tipo Muse-Glimmer; sin vision tower) |
| Parametros totales | 27,85B (backbone de texto), segun la model card; el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (se documentan prefill de hasta 4.567 tokens) |
| Tipos de cuantizacion | Mezcla de 8-bit, 4-bit, 3-bit y 2-bit con `group_size` 128 (y 6 tensores a 2-bit con `group_size` 64); KV cache `affine4` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (repo de 9,9 GB) |

## Arquitectura y entrenamiento
El artefacto parte de Muse-Glimmer-1.5-30B, de meta-models, un modelo transformer denso de 27,85B parametros con componente multimodal (vision tower, adaptador y proyeccion de vision). PokeBench elimina por completo la parte de vision y aplica una inversión exacta de la permutacion RoPE y de la normalizacion CenteredRMSNorm con valor -1,0, de modo que el modelo cargue en `mlx-vlm` con vision autodesactivada. No se indica nada sobre datos de entrenamiento, numero de tokens, mezcla del dataset ni procesos de RLHF o DPO del modelo base: esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica esta en la cuantizacion. Se parte de una copia Q8_0 y se usa una imatrix Q8_0 completa de 417 tensores y 24 chunks junto con un cuantizador afino de minimos cuadrados ponderados (implementacion C++ con OpenMP, `oqe_wls.cpp`), que el autor cifra entre un 11% y un 17% por debajo en RMSE respecto a la cuantizacion RTN estandar de MLX en 2 y 3 bits. La asignacion de precision sigue la energia de senal: 107 tensores en 8-bit (todos los `k_proj` y `v_proj`, y `o_proj` atipico en capas 5, 31 y 48), 13 en 4-bit (embeddings, `lm_head`, `o_proj` sensibles y dos `up_proj` atipicos), 181 en 3-bit y 117 en 2-bit. El combo recomendado anade un modelo borrador DFlash2 (`Mix2`, 1,11 GiB) para decodificacion especulativa con `block_size` 8.

## Capacidades
- Generacion de texto conversacional en ingles (y presumiblemente multilingue, aunque la lista de idiomas no esta disponible), con plantilla de chat y parametros de muestreo recomendados por Meta: `temperature=1.0`, `top_p=0.95`, `top_k=64`.
- Tool calling / function calling: la propia model card reporta una prueba de llamada a herramienta estilo OpenAI (`query_metrics`) superada, con extraccion correcta de argumentos (`checkout-api`, `prod`, `45`, `99.0`).
- Razonamiento en cadena larga: se documenta una traza coherente de 3.072 tokens en modo razonamiento; la model card menciona etiquetas think como formato de ese modo.
- Matematicas exactas: prueba de recuento y suma de divisores superada con resultado exacto (COUNT=60, SUM=38440).
- Generacion de codigo ejecutable: produce una implementacion de `AsyncLRUTTLCache` que pasa tres pruebas (0,145 s) segun la model card.
- Decodificacion especulativa integrada: al combinarse con el borrador DFlash2 alcanza tasas de aceptacion de borrador del 65% al 93% segun tarea.
- Capacidad de vision: eliminada en este artefacto; no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso
- Asistente local en un Mac de 16 GB: el modelo cabe en el limite de 12.124 MiB de Metal sin `sudo` ni cambios de `sysctl`, por lo que permite tener un asistente conversacional siempre encendido con API compatible con OpenAI en `http://127.0.0.1:8099/v1`.
- Automatizacion de agentes con tool calling: la prueba de llamada a herramienta con tasas de aceptacion del 93,2% sugiere un uso realista como planificador que invoca funciones contra APIs internas (metricas, pedidos, consultas de base de datos) en un flujo multirpaso.
- Analisis de codigo y generacion de pruebas unitarias: con un prefill de unos 80 t/s y decodificacion de 19 a 22 t/s, es viable generar clases y tests en tareas de hasta unos pocos miles de tokens de entrada, como el caso documentado de 2.929 tokens de salida.
- Razonamiento y resolucion de problemas matematicos de un solo turno: el modelo mantiene trazas de razonamiento de 3.000 tokens y produce respuestas exactas en aritmetica combinada, adecuado para un asistente de estudio sin conexion.
- Procesamiento por lotes en local para privacidad: al no requerir envio de datos a terceros, sirve para resumir textos internos o clasificar documentos con hasta ~4.500 tokens de contexto practico (limite observado en pruebas, no el maximo teorico).
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye el cuantizador y los scripts, por lo que se puede usar como banco de pruebas para medir perplejidad y throughput de 2/3-bit en Apple Silicon frente a GGUF o `llama.cpp`.
- Inferencia de referencia para prototipos iOS/macOS: el formato MLX y la latencia de arranque decodificada permiten integrarlo en aplicaciones nativas con modelos de borrador intermedios.

## Benchmarks y rendimiento
Resultados publicados por el autor en Apple M2 Pro 16 GB (alimentacion AC, limite por defecto de 12.124 MiB, `oMLX v0.8.7`, `mlx 0.32.5`, KV `affine4`):

| Tarea | Tokens | Decode (t/s) | Aceptacion borrador | tok/ciclo | Resultado |
|---|---:|---:|---:|---:|---|
| Tool calling OpenAI (`query_metrics`) | 132 | 34,0 | 93,2% | 6,33 | PASS (`checkout-api`, `prod`, `45`, `99.0`) |
| Razonamiento sostenido (CoT) | 3.072 | 29,7 | 88,7% | 5,49 | traza coherente |
| Matematica exacta (divisores) | 532 | 27,4 | 85,7% | 4,85 | PASS (`COUNT=60, SUM=38440`) |
| Python ejecutable (`AsyncLRUTTLCache`) | 2.929 | 22,1 | 79,5% | 4,06 | PASS (3 tests, 0,145 s) |

Suite estandarizada (CODE 256t, THINK 256t, prefill en frio de 5K: 4.562t -> 192t):

| Modo | Memoria cargada | Muestreo | Code (t/s) | Think (t/s) | 5K prompt / decode | Aceptacion | OOM |
|---|---:|---|---:|---:|---:|---|---|
| Solo (`oQe-9.2G-MLX`) | 9,67 GB | greedy | 14,6 | 14,9 | 80,2 / 14,5 t/s | — | No (+0,0 MiB swap) |
| + `DFlash2-Mix2-MLX` (block=8) | 11,02 GB | greedy | 19,2 | 19,0 | 80,1 / 14,5 t/s | 72,5% / 71,8% / 65,6% | No |
| + `DFlash2-Mix2-MLX` (block=8) | 11,08 GB | `t=1.0` | 15,1 | 19,8 | 80,1 / 10,7 t/s | 62,9% / 72,5% / 53,2% | No |

Tiempo hasta el primer token (prompt en frio, greedy, mediana de 3 ejecuciones):

| Tokens de prompt | + DFlash2 | Solo |
|---:|---:|---:|
| 208 | 3,3 s | 3,0 s |
| 957 | 12,1 s | 11,8 s |
| 1.907 | 24,1 s | 23,4 s |
| 4.567 | 57,6 s | 57,1 s |

Calidad: perplejidad WikiText-2 (16x512) de 9,8112, frente a 7,7682 del Q8_0 de referencia. No se publican MMLU, HumanEval ni GSM8K en la informacion disponible. El autor compara cualitativamente con el GGUF INT4-Q4_K oficial de Meta (0,08 t/s con swap en 16 GB) y afirma ser entre 2,3x y 3,5x mas rapido que los quants IQ de `llama.cpp`.

## Requisitos de hardware
- Determinado por el objetivo de diseno: 16 GB de memoria unificada en Apple Silicon, en concreto un Apple M2 Pro 16 GB (200 GB/s de ancho de banda), con 9,67 GB cargados en modo solo y 11,02 a 11,08 GB con el borrador DFlash2.
- Debe respetarse el limite por defecto de Metal de 12.124 MiB; el autor indica que no hacen falta `sudo` ni `sysctl`.
- Solo GPU Apple Silicon con Metal: no sirve para NVIDIA/AMD ni para CUDA, porque el formato es MLX.
- Despliegue con `oMLX v0.8.7` y `mlx 0.32.5`, servidor compatible con OpenAI en el puerto 8099. Scripts `recipe/setup-omlx.sh` y `recipe/serve.sh` incluidos; no se documentan alternativas como vLLM, TGI, llama.cpp u Ollama.
- Throughput documentado: 14,5 a 14,9 t/s en modo solo, 19 a 34 t/s con decodificacion especulativa; prefill de unos 80 t/s (aproximadamente 12-13 s por cada 1.000 tokens de prompt).
- Latencia de arranque: primera peticion tras cargar el modelo mas lenta (3,6 s en solo y 16,0 s con DFlash2 para un prompt de 155 tokens).
- Ajuste critico: fijar `dflash_block_size: 8` y `dflash_verify_mode: "dflash"`; el coste de verificacion de B=8 en M2 Pro es de 156,6 ms segun la model card.
- No hay estimaciones de VRAM para GPU dedicadas; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PokeBench Muse-Glimmer-1.5-30B-oQe-9.2G-MLX | 27,85B densos (backbone de texto) | No disponible; prefill probado hasta 4.562 t | 22-34 t/s en M2 Pro 16 GB; PPL WikiText-2 9,81 | Apache 2.0 | MLX en HF |
| Meta Muse-Glimmer-1.5-30B (base) | 30B nominales; 27,85B backbone de texto | No disponible | Precision completa; incluye vision | Apache 2.0 | HF (`meta-models`) |
| GGUF INT4-Q4_K oficial de Meta | Mismo backbone | No disponible | 0,08 t/s en M2 Pro 16 GB con swap segun el autor | Apache 2.0 | GGUF |
| Quants IQ de `llama.cpp` | Mismo backbone | No disponible | 2,3x-3,5x mas lentos que este artefacto segun el autor | Apache 2.0 | GGUF |

Los datos de los tres ultimos modelos provienen de la comparacion cualitativa del autor; no se dispone de benchmarks MMLU/HumanEval/GSM8K para comparar contra arquitecturas como Qwen o Llama de tamano similar: no disponible.

## Limitaciones y advertencias
- La cuantizacion a 2 y 3 bits degrada la calidad: la perplejidad WikiText-2 sube de 7,7682 (Q8_0) a 9,8112, un deterioro de aproximadamente el 26% que conviene medir en la tarea concreta antes de produccion.
- Las tasas de aceptacion del borrador caen al muestrear con `temperature=1.0` (62,9%-72,5%) frente a greedy (71,8%-72,5%), de modo que el throughput sostenido depende de la configuracion de muestreo.
- El prefill a ~80 t/s implica 12-13 s por cada 1.000 tokens de entrada; ademas `serve.sh` desactiva la cache de prompt por memoria, por lo que cada turno reprocesa toda la conversacion. Esto penaliza conversaciones largas.
- La primera peticion tras cargar el modelo es sensiblemente mas lenta (hasta 16 s con DFlash2 en 155 tokens).
- La parte de vision ha sido eliminada por completo: este artefacto no puede procesar imagenes, aunque el modelo base si era multimodal.
- La lista de idiomas soportados no esta publicada; no se puede garantizar calidad fuera del ingles.
- No se han publicado evaluaciones de sesgos, seguridad ni alucinacion; el comportamiento en contextos abiertos debe validarse.
- La inferencia esta atada al ecosistema MLX y a un limite concreto de memoria de Metal; volver a cuantizar o mover el artefacto a otra stack (GGUF, safetensors estandar) requiere rehacer el trabajo.
- La licencia Apache 2.0 permite uso comercial, pero la incertidumbre sobre los datos de entrenamiento del modelo base no se puede resolver con la informacion disponible.
- El recuento de parametros del repositorio figura como no verificado en la informacion de Hugging Face; no conviene inferir el tamano de los pesos a partir de el.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador DFlash2: https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-DFlash2-Mix2-MLX
- Servidor oMLX v0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
