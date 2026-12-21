# Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, empaquetada por Xylolabs para ejecucion en Apple Silicon mediante la libreria oMLX. El modelo base, desarrollado por DeepSeek AI, es un modelo multimodal image-text-to-text de aproximadamente 112.000 millones de parametros totales que ofrece una ventana de contexto amplia y capacidades de razonamiento, codigo y agentes. Esta version cuantizada reduce el peso del checkpoint a 381,1 GB repartidos en 48 shards, con un backbone de expertos enrutados en 3 bits affine y tablas Engram en 4 bits.

El modelo resulta relevante porque permite ejecutar un modelo de ~112B parametros en hardware de Apple Silicon con memoria unificada, algo inviable con el checkpoint original en precision completa. La cuantizacion mantiene las proyecciones densas, el encoder de vision, los embeddings y la cabeza de salida sin perdida, degradando solo los expertos enrutados y las tablas Engram. En las evaluaciones publicadas por Xylolabs, la cuantizacion alcanza una concordancia Top-1 media del 89,10% frente al checkpoint original y una divergencia KL media de 0,0939.

La licencia MIT del modelo base y del empaquetado facilita su uso comercial, si bien el checkpoint depende de oMLX 0.8.6rc2 o superior con soporte para `deepseek_v41`, y no es compatible con `mlx-lm` estandar ni con `mlx-vlm` sin adaptaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con expertos enrutados (MoE) y tablas Engram; backbone de DeepSeek-V4.1 |
| Parametros totales | 112.073.615.154 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits affine (group_size=64) en expertos enrutados; 4 bits affine (group_size=32) en tablas Engram; densas, MTP, vision, embeddings y head sin perdida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX / safetensors en layout `omlx_deepseek_v41` v1, 48 shards, 381,1 GB en repo (240,16 GiB sin tablas Engram) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una arquitectura transformer multimodal con mezcla de expertos (MoE) en la que los expertos enrutados del backbone se cuantizan a 3 bits affine con `group_size=64`. Incluye tablas Engram cuantizadas a 4 bits con `group_size=32`, y mantiene sin perdida las proyecciones densas, los pesos MTP (multi-token prediction), el encoder de vision, los embeddings y la cabeza de salida. El checkpoint se empaqueta en el layout `omlx_deepseek_v41` v1, que difiere del de `mlx-lm` estandar (sin capas Engram) y del de `mlx-vlm` (con un layout distinto de hyper-connection).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base se presenta como una actualizacion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017 que corrige limitaciones de versiones anteriores; segun la model card, su rendimiento global es comparable al de modelos open source varias veces mayores, aunque por debajo de los modelos propietarios lideres. La evaluacion de la cuantizacion se realizo en 2x NVIDIA H200 con PyTorch 2.15.0+cu132 frente al checkpoint original, sobre WikiText-2, chat y texto held-out (8.176 tokens por split y 40 prompts greedy: 33 directos y 7 de razonamiento).

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text (pipeline declarado image-text-to-text).
- Razonamiento en modo directo y en modo razonamiento (la evaluacion incluye 7 prompts de razonamiento de 40).
- Capacidades de agente y tareas de terminal: los benchmarks incluyen Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep y OSWorld V2.1.
- Razonamiento matematico y de investigacion: benchmark THU-ResearchMath.
- Soporte de pesos MTP (multi-token prediction) en el runtime oMLX.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de terminal y automatizacion de linea de comandos: el modelo obtiene 61,1 en Terminal-Bench 4.1 y 46,5 en Terminal-Bench Science 0.1, por lo que es adecuado para tareas de ejecucion de comandos, depuracion y resolucion de problemas en entornos tipo shell con un agente que itera sobre el estado del sistema.
- Automatizacion de escritorio y navegacion: con 83,3 en OSWorld V2.1, el modelo puede integrarse en pipelines de agentes que operan interfaces graficas y aplicaciones de escritorio dentro de un bucle de observacion-accion.
- Razonamiento matematico y de investigacion: su puntuacion de 65,7 en THU-ResearchMath lo hace util para asistencia en derivaciones, verificacion de resultados y exploracion de problemas matematicos en entornos de investigacion.
- Desarrollo de software asistido: con 13,1 en SWE-sweep, puede emplearse en tareas de resolucion de incidencias y generacion de parches dentro de flujos de integracion continua, siempre que se valide con tests automaticos.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text con encoder de vision sin perdida, sirve para extraccion de informacion de capturas, diagramas y documentos escaneados en flujos de back office.
- Despliegue local en Apple Silicon: al estar cuantizado a 3 bits en MLX, permite ejecutar un modelo de ~112B parametros en estaciones de trabajo Mac con memoria unificada amplia, util para prototipado y entornos con requisitos de privacidad de datos.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye metricas de KL y concordancia Top-1 por split, lo que permite a equipos de investigacion medir el impacto de la cuantizacion de 3 bits frente a las versiones 4 bits, GGUF y NVFP4 del mismo modelo.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente al checkpoint original (2x NVIDIA H200, PyTorch 2.15.0+cu132, 8.176 tokens por split, 40 prompts greedy):

| Split | KL vs upstream | Concordancia Top-1 | Perplejidad | PPL upstream |
|---|---|---|---|---|
| WikiText-2 | 0,127641 | 89,31% | 3,2752 | 3,1291 |
| Chat | 0,055957 | 90,77% | 6,4838 | 6,4227 |
| Held-out | 0,098099 | 87,22% | 8,3429 | 8,1447 |
| Media | 0,093899 | 89,10% | - | - |

Comprobacion de respuestas greedy: 40/40.

Resultados del modelo base DeepSeek-V4.1-Flash-1214 frente a modelos comparables (segun la model card del modelo base):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 381,1 GB en 48 shards; sin tablas Engram el peso es de 240,16 GiB. La carga completa requiere memoria unificada o VRAM del orden de 240-381 GB segun se incluyan las tablas Engram.
- GPU recomendadas: la evaluacion de la cuantizacion se realizo en 2x NVIDIA H200, lo que indica que el checkpoint se valido en ese entorno; para inferencia MLX el destino es Apple Silicon con memoria unificada amplia.
- Cabe en consumer GPU: no disponible; por el tamano del checkpoint no cabe en GPUs de consumo convencionales, aunque el formato MLX esta orientado a Apple Silicon en lugar de a GPU discretas.
- Opciones de despliegue: oMLX 0.8.6rc2+ o HEAD con soporte `deepseek_v41` y MTP habilitado. No es compatible con `mlx-lm` estandar (sin capas Engram) ni con `mlx-vlm` (layout distinto de hyper-connection).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-3bit (este) | 112,07B totales | no disponible | MIT | Hugging Face, formato MLX 3 bits | Cuantizacion 3 bits, 381,1 GB, runtime oMLX |
| DeepSeek-V4.1-Flash-1214 (base) | 112,07B totales | no disponible | MIT | Hugging Face | Checkpoint original, mayor precision |
| DeepSeek-V4.1-Flash-1214-MLX-4bit | 112,07B totales | no disponible | MIT | Hugging Face | Misma cuantizacion a 4 bits |
| DeepSeek-V4.1-Flash-1214-GGUF | 112,07B totales | no disponible | MIT | Hugging Face | Formato GGUF para llama.cpp y derivados |
| DeepSeek-V4.1-Flash-1214-NVFP4 | 112,07B totales | no disponible | MIT | Hugging Face | Formato NVFP4 para GPU NVIDIA |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: KL media de 0,0939 y concordancia Top-1 media del 89,10% frente al checkpoint original, con perplejidad algo superior en los tres splits evaluados.
- El checkpoint depende de oMLX 0.8.6rc2+ o HEAD con soporte `deepseek_v41`; no funciona con `mlx-lm` estandar ni con `mlx-vlm` sin adaptaciones, lo que limita la portabilidad del despliegue.
- El tamano de 381,1 GB (240,16 GiB sin tablas Engram) exige hardware con memoria unificada o VRAM muy elevada; no es desplegable en GPUs de consumo.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico en la informacion proporcionada.
- La model card del modelo base indica que, pese a su rendimiento, sigue por debajo de los modelos propietarios lideres en los benchmarks publicados.
- La licencia MIT permite uso comercial, pero el empaquetado cuantizado incluye copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; conviene revisar `LICENSE` y `NOTICE` antes de redistribuir.
- Los datos de benchmarks del modelo base provienen de la model card del autor y no se han reproducido de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Otras cuantizaciones de Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-mlx-3bit/
- Runtime oMLX: https://github.com/jundot/omlx
- Repositorio de empaquetado Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organizacion en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit/blob/main/accuracy-by-size.csv
