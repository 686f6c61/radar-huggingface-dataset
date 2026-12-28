# Numaro/Swift-Qwen4-35B-A3B-NumaroQ-Basalt

## Resumen

Swift-Qwen4-35B-A3B-NumaroQ-Basalt es un conjunto de cuantizaciones de alta precision en formato unico `.basalt` v2 del modelo `ukisai/Swift-Qwen4-35B-A3B`, publicado por Numaro. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de 35.000 millones de parametros totales con 3.000 millones de parametros activos, segun indica su nomenclatura, con capacidad de vision y razonamiento, orientado a pipeline `image-text-to-text`.

La propuesta es relevante porque empaqueta en cada archivo todos los componentes necesarios para su uso directo: pesos enrutados y densos, tokenizador y plantilla de chat, torre de vision, borrador de bloques DFlash 2 de RadixArk, borrador MTP y la tabla n-grama `IQ4_NL` por capa integrada. Esto permite desplegar el modelo con el motor Basalt (v0.11.0 o superior) sin modificar el codigo upstream, sobre GPUs NVIDIA Blackwell (`sm_120`).

El autor publica seis niveles de cuantizacion (de `Q4_K_M` a `IQ2_S`) con evaluaciones comparativas frente a la cuantizacion NVFP4 oficial de UkisAI y frente al modelo BF16 de referencia, con metricas de fidelidad (KLD, Same Top-1, PPL Ratio) y de rendimiento (prefill y decodificacion con y sin decodificacion especulativa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun nomenclatura y tags; con torre de vision |
| Parametros totales | 35.000 millones (segun nombre del modelo) |
| Parametros activos | 3.000 millones (segun nombre del modelo) |
| Longitud de contexto | No disponible en la documentacion del modelo; las evaluaciones se hicieron con `--max-context 5120` |
| Tipos de cuantizacion | NVFP4, Q4_K_M, IQ4_XS, IQ3_S, IQ2_S (formato `.basalt` v2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (archivo unico autocontenido; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base `ukisai/Swift-Qwen4-35B-A3B` es un MoE multimodal de tipo image-text-to-text con 35.000 millones de parametros totales y 3.000 millones activos. La ficha de cuantizacion no aporta datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que estos apartados quedan como no disponibles.

Lo especifico de esta publicacion es el proceso de cuantizacion: cada archivo `.basalt` v2 incluye los pesos enrutados y densos cuantizados, el tokenizador y la plantilla de chat, la torre de vision, un borrador de bloques DFlash 2 de RadixArk para decodificacion especulativa, un borrador MTP (multi-token prediction) y una tabla n-grama `IQ4_NL` por capa de aproximadamente 11,5 GB que se puede transmitir desde SSD o mantener en memoria del sistema con `--ple-io ram`. El archivo NVFP4 comprime los expertos a 16,88 GiB de VRAM; el repositorio completo ocupa 163,2 GB porque contiene todos los niveles de cuantizacion.

## Capacidades

- Generacion de texto e inferencia multimodal: el pipeline declarado es `image-text-to-text`, con torre de vision incluida en el archivo.
- Razonamiento: etiquetado con `reasoning` y con modo de pensamiento en el modelo base (no se detalla el formato en la ficha).
- Decodificacion especulativa: integra borradores DFlash 2 y MTP que multiplican el rendimiento de generacion (hasta 1.139,6 t/s en tareas estructuradas segun las mediciones del autor).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de vision con entrada de imagen y texto conjunta.
- Compatibilidad directa con Basalt v0.11.0+ sin modificaciones.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto, por lo que puede gestionar conversaciones donde el usuario adjunta capturas o fotos de productos, con la ventana de contexto que configure el motor Basalt (las pruebas usaron 5.120 tokens).
- Asistente de soporte tecnico con capturas de error: al incluir torre de vision, puede interpretar screenshots de errores y proponer soluciones paso a paso.
- Generacion de codigo y razonamiento en local: con 3.000 millones de parametros activos, la inferencia es viable en GPUs de consumo (RTX 5070, 5070 Ti, 5080, 5090) usando los niveles IQ2_S o IQ3_S.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos en pipelines internos sin depender de APIs externas.
- Despliegue en estaciones de trabajo Blackwell con NVFP4: aprovechando los Tensor Cores FP4 (38.424 t/s de prefill medidos), es adecuado para entornos de alta concurrencia con KV en int8.
- Evaluacion comparativa de cuantizaciones: los seis niveles publicados permiten ajustar el compromiso fidelidad/VRAM (desde 94,23 % de Same Top-1 en Q4_K_M hasta 89,72 % en IQ2_S) segun el hardware disponible.

## Benchmarks y rendimiento

El autor publica evaluaciones propias sobre `jesdga/basalt-quality-v2` (410 conversaciones de hasta 5.120 tokens, 201.448 tokens de asistente puntuados) en una NVIDIA RTX PRO 6000 Blackwell con `basalt-bench` v0.11.0 y `--kv int8 --ple-io ram`:

| Release | Tamano archivo | VRAM expertos | KLD vs BF16 | Same Top-1 | PPL Ratio | Prefill 16K | Decode DFlash 2 (conv/struct/prose) | Decode plano (conv) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NumaroQ-Q4_K_M | 34,79 GB | 17,38 GiB | 0,05485 | 94,23 % | 1,0298 | 26.470 t/s | 521,9 / 1.175,0 / 403,8 t/s | 307,5 t/s |
| NumaroQ-IQ4_XS | 33,72 GB | 16,38 GiB | 0,05907 | 93,96 % | 1,0367 | 29.832 t/s | 570,8 / 1.131,1 / 395,9 t/s | 266,1 t/s |
| NumaroQ-NVFP4 | 34,25 GB | 16,88 GiB | 0,06120 | 93,95 % | 1,0375 | 38.424 t/s | 609,0 / 1.139,6 / 466,5 t/s | 326,4 t/s |
| UkisAI NVFP4 (referencia oficial) | 34,38 GB | 16,88 GiB | 0,06571 | 93,67 % | 1,0446 | 37.058 t/s | 442,7 / 1.331,6 / 437,8 t/s | 327,2 t/s |
| NumaroQ-IQ3_S | 31,40 GB | 14,22 GiB | 0,08328 | 92,81 % | 1,0633 | 29.567 t/s | 571,5 / 1.177,0 / 405,5 t/s | 279,0 t/s |
| NumaroQ-IQ2_S | 29,05 GB | 12,03 GiB | 0,17032 | 89,72 % | 1,1677 | 28.409 t/s | 570,0 / 1.239,8 / 452,7 t/s | 301,4 t/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA Blackwell (`sm_120`). No se indica compatibilidad con arquitecturas anteriores.
- VRAM de expertos por nivel: 17,38 GiB (Q4_K_M), 16,88 GiB (NVFP4), 16,38 GiB (IQ4_XS), 14,22 GiB (IQ3_S) y 12,03 GiB (IQ2_S). La tabla n-grama de unos 11,5 GB no ocupa VRAM.
- GPUs de 24-32 GB o mas (RTX 5090, RTX PRO 4500-6000): niveles NVFP4, Q4_K_M o IQ4_XS.
- GPUs de 16 GB (RTX 5070 Ti, RTX 5080): IQ3_S o IQ2_S.
- GPUs de 12 GB (RTX 5070): IQ2_S, con Basalt colocando automaticamente el resto de expertos en memoria del sistema.
- Motor de despliegue: Basalt v0.11.0+ (unico soportado para el formato `.basalt`). No hay soporte documentado de llama.cpp, vLLM, Ollama ni TGI.
- Rendimiento medido en RTX PRO 6000 Blackwell: prefill de hasta 38.424 t/s a 16K y decodificacion de 403-1.240 t/s con DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto | Rendimiento medido |
|---|---|---|---|---|---|
| NumaroQ-NVFP4 (este) | 35B totales / 3B activos | `.basalt` v2 | Apache 2.0 | No disponible | KLD 0,06120; Same Top-1 93,95 % |
| UkisAI Swift-Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | `.basalt` v2 | No disponible | No disponible | KLD 0,06571; Same Top-1 93,67 % |
| `ukisai/Swift-Qwen4-35B-A3B` (BF16) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Referencia de calidad |
| NumaroQ-IQ4_XS (variante) | 35B totales / 3B activos | `.basalt` v2 | Apache 2.0 | No disponible | KLD 0,05907; Same Top-1 93,96 % |

No se dispone de informacion sobre modelos comparables de otros fabricantes en la documentacion proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de hardware: solo funciona en GPUs NVIDIA Blackwell (`sm_120`) con el motor Basalt; no hay rutas de ejecucion alternativas documentadas.
- Formato propietario: `.basalt` v2 no es compatible con ecosistemas estandar (llama.cpp, vLLM, Ollama), lo que limita la portabilidad.
- El repositorio ocupa 163,2 GB por incluir todos los niveles; es necesario descargar solo el archivo deseado.
- Los niveles IQ3_S e IQ2_S degradan la fidelidad de forma notable (KLD 0,08328 y 0,17032 frente a 0,05485 de Q4_K_M).
- La tabla n-grama de aproximadamente 11,5 GB aumenta el uso de disco o de RAM del sistema y no esta cuantizada en VRAM.
- No se documentan idiomas soportados ni sesgos conocidos; el riesgo de alucinacion es el propio de un modelo de razonamiento en produccion y no se han publicado evaluaciones especificas.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base `ukisai/Swift-Qwen4-35B-A3B`, cuya licencia no se detalla en esta ficha.
- Las metricas de rendimiento proceden del autor y de un unico hardware (RTX PRO 6000 Blackwell); no hay replicaciones independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Numaro/Swift-Qwen4-35B-A3B-NumaroQ-Basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizacion NVFP4 oficial de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Sitio del autor: https://numaro.tech
- Dataset de evaluacion: https://huggingface.co/datasets/jesdga/basalt-quality-v2
