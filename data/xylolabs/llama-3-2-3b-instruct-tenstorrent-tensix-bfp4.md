# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada en formato block floating point (BFP) del modelo meta-llama/Llama-3.2-3B-Instruct, empaquetada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante la pila tt-metal y ttnn. No es un modelo nuevo: es un checkpoint derivado del Llama 3.2 3B Instruct de Meta, con los pesos de atencion y MLP convertidos a `bfloat4_b` o `bfloat8_b` y el resto de tensores mantenidos en BF16.

El objetivo del proyecto es permitir inferencia de bajo consumo sobre hardware Tenstorrent, con pesos empaquetados que reducen el tamano en disco a 2,383 GB (BFP4) o 3,792 GB (BFP8) frente a los aproximadamente 6 GB del modelo original en BF16. La cuantizacion se genera con la herramienta tensix-bfp-gptq y se ejecuta con tensix-runner, que compila kernels especificos para el chip.

Su relevancia es acotada pero concreta: es una de las pocas publicaciones abiertas que ofrece pesos BFP4/BFP8 listos para Tenstorrent con metricas de fidelidad (KL medio de 0,0442 en BFP4 y 0,0008 en BFP8) y mediciones de throughput en Blackhole p300c. No esta pensado para GPU convencionales ni para despliegue generico con vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos en block floating point para Tensix |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el modelo base es Llama 3.2 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta 128K tokens en su configuracion original) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atencion y MLP; resto de tensores en BF16 |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | Llama 3.2 Community License y Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` |
| Tamano en disco | 2,383 GB (BFP4) y 3,792 GB (BFP8); repo completo 5,4 GB |
| Libreria | transformers (metadato); ejecucion real via tensix-runner |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c; TT-QuietBox 2) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y capas MLP SwiGLU, entrenado originalmente por Meta con datos multilingues y ajustado por instrucciones. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point, donde cada bloque de pesos comparte un exponente y los mantisos se almacenan en 4 o 8 bits. Las capas de atencion y MLP son las cuantizadas; el resto de tensores permanece en BF16.

La generacion de los pesos se realiza con tensix-bfp-gptq, y la ejecucion con tensix-runner (v0.4.0 o superior) sobre tt-metal/ttnn. El pipeline incluye compilacion de kernels especificos para Tensix, despaquetado opcional a BF16 con `tensix_bfp.packed unpack` y soporte de decodificacion trazada (traced decode). Segun la model card, las capas 0, 14 y 27 alcanzan un PCC >= 0,999962, y la decodificacion greedy coincide con Transformers en 31/32 posiciones mas un empate en BFP4 con 1 y 2 chips, y en 32/32 con 4 chips y en BFP8 con 1, 2 y 4 chips. No se documenta RLHF ni DPO adicional por parte de Xylolabs.

## Capacidades

- Generacion de texto en ingles y coreano, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento y respuesta a instrucciones de complejidad media, limitado por el tamano de 3B parametros del modelo original.
- Generacion de codigo basica y tareas de matematicas sencillas, propias de un modelo de 3B.
- No se documenta soporte explicito de tool calling ni function calling en la model card.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta vision ni audio: la tarea declarada es text-generation.
- Inferencia en hardware Tenstorrent Tensix con decodificacion trazada (traced decode) y batch 1.
- Compatibilidad con oTensix bajo el nombre corto `llama3.2:3b`.

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso principal es ejecutar Llama 3.2 3B sobre Blackhole p300c o TT-QuietBox 2 con tensix-runner, aprovechando los pesos BFP4 para reducir memoria y consumo (77,5 W en 1 chip, 0,493 J/token en BFP4 segun la model card).
- Evaluacion de cuantizacion BFP: investigadores que quieran medir el impacto de block floating point a 4 y 8 bits pueden usar este checkpoint como referencia con metricas KL ya publicadas (0,0442 en BFP4, 0,0008 en BFP8).
- Prototipado de pipelines de bajo consumo energetico: el modelo permite estimar J/token y throughput en entornos donde el presupuesto energetico es critico, con datos medidos de 155,03 tok/s en tg128 con 1 chip BFP4.
- Despliegue en oTensix: integracion como `llama3.2:3b` en el runtime oTensix para aplicaciones de generacion de texto en local.
- Chat y asistencia basica en ingles o coreano: el modelo base esta ajustado por instrucciones, por lo que sirve para conversaciones de un solo turno o multi-turno corto en esos idiomas.
- Benchmarking de kernels Tensix: el checkpoint se usa como carga de trabajo de referencia para validar kernels de tt-metal y ttnn, con compilacion previa en la primera ejecucion.
- Reproduccion de resultados en Blackhole: util para equipos que necesiten comparar configuraciones de 1, 2 y 4 chips con datos de pp512 y tg128 ya tabulados.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card sobre Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, traced decode, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 6.999,07 | 155,03 | 122,79 | 157,14 | 77,5 | 0,493 |
| `bfp4-packed/` | 2 | 11.122,42 | 201,32 | 166,23 | 221,31 | 128,6 | 0,581 |
| `bfp4-packed/` | 4 | 11.668,09 | 185,38 | 157,89 | 202,56 | 197,6 | 0,976 |
| `bfp8-packed/` | 1 | 5.845,94 | 103,03 | 91,61 | 114,56 | 76,2 | 0,665 |
| `bfp8-packed/` | 2 | 8.398,73 | 159,79 | 136,20 | 169,50 | 135,0 | 0,797 |
| `bfp8-packed/` | 4 | 10.168,01 | 165,14 | 142,95 | 179,82 | 221,5 | 1,232 |

Metricas de fidelidad frente al modelo original:

| Carpeta | Mean KL | Coincidencia greedy con Transformers |
|---|---:|---|
| `bfp4-packed/` | 0,0442 | 31/32 + 1 empate (1 y 2 chips); 32/32 (4 chips) |
| `bfp8-packed/` | 0,0008 | 32/32 (1, 2 y 4 chips) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: Tenstorrent Tensix, en concreto Blackhole p300c y TT-QuietBox 2 segun las mediciones publicadas. No se documenta soporte para GPU NVIDIA, AMD ni Apple.
- Tamano de pesos empaquetados: 2,383 GB en BFP4 y 3,792 GB en BFP8; el repo completo ocupa 5,4 GB.
- VRAM estimada: no disponible (no aplica en el sentido convencional; el modelo se ejecuta en memoria del chip Tensix, no en VRAM de GPU).
- Configuraciones medidas: 1, 2 y 4 chips Blackhole, con consumos de 77,5 W a 221,5 W segun carpeta y numero de chips.
- Despliegue: tensix-runner v0.4.0 o superior, con kernels de tensix-kernels (rama v0.4.0); oTensix como runtime alternativo bajo el nombre `llama3.2:3b`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el primer arranque compila kernels y tarda mas de lo normal.
- Despaquetado a BF16 disponible con `tensix_bfp.packed unpack` de tensix-bfp-gptq.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 | no disponible (base 3B) | no disponible | BFP4 / BFP8 | Tenstorrent Tensix | Llama 3.2 Community |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (modelo base) | BF16 | GPU / CPU genericos | Llama 3.2 Community |
| Xylolabs Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP8 (misma familia) | no disponible (base 3B) | no disponible | BFP8 | Tenstorrent Tensix | Llama 3.2 Community |

La comparativa con alternativas de terceros en formato BFP para Tenstorrent no esta disponible en la informacion proporcionada. Frente al modelo base de Meta, la diferencia principal es el formato de pesos y el backend de ejecucion, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- El modelo hereda los sesgos y riesgos de alucinacion de Llama 3.2 3B Instruct; no se documenta ninguna mitigacion adicional por parte de Xylolabs.
- La cuantizacion BFP4 introduce una degradacion medible (KL medio 0,0442) que puede afectar a tareas sensibles a la precision; BFP8 reduce el KL a 0,0008 a costa de mayor tamano.
- El modelo esta limitado a 3B parametros, por lo que su rendimiento en razonamiento complejo, codigo avanzado y matematicas es inferior al de modelos de mayor tamano.
- Los idiomas declarados son solo en y ko; el soporte de otros idiomas no esta garantizado.
- La licencia Llama 3.2 Community impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse la Acceptable Use Policy antes de produccion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La ejecucion requiere compilar kernels en el primer arranque, lo que incrementa la latencia inicial.
- No hay soporte documentado para GPU convencionales, lo que limita su portabilidad fuera del ecosistema Tenstorrent.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md: incluido en el repositorio de Hugging Face del modelo
