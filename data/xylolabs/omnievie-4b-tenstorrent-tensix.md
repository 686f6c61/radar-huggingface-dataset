# Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix

## Resumen

OmniEVIE-4B-Tenstorrent-Tensix es una cuantizacion del modelo multimodal de recuperacion OmniEVIE-4B de Tencent, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole). El paquete conserva el modelo completo: torre de vision, proyeccion de recuperacion, query gate, procesador y tokenizer, con los pesos fuente fijados al checkpoint `5a23e3fef7af4c5938bb181eb5c6fbc7bf17e7b2` de `tencent/OmniEVIE-4B`.

La adaptacion convierte 248 matrices lineales del backbone de texto a BFP8 por bloques de 16 (`tensix-bfp-gptq`), mientras que embeddings, normas, parametros conv1d/SSM, torre de vision y query gate permanecen en BF16/FP32. El resultado ocupa 9,1 GB en el repositorio y se distribuye con licencia Apache 2.0, lo que permite uso comercial.

Su relevancia es practica: demuestra que un modelo de recuperacion multimodal de 4B puede ejecutarse en hardware no NVIDIA (un solo chip Blackhole p300c) con una perdida de calidad medida y acotada (KL de 0,0605 frente a BF16 en WikiText-2 y acuerdo top-1 del 95,187%), y con rendimiento de decodificacion de 80-91 tok/s a batch 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de recuperacion (backbone de texto `qwen3_5` con componentes conv1d/SSM, torre de vision, proyeccion de recuperacion y query gate) |
| Parametros totales | 4B (segun el nombre del modelo base `tencent/OmniEVIE-4B`; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 por bloques de 16 (`bfloat8_b`, `tensix-bfp-gptq`) en 248 matrices lineales de texto; BF16/FP32 en embeddings, normas, conv1d/SSM, torre de vision y query gate |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`), pensado para el runtime `tensix-runner` y la libreria `omnievie` |

## Arquitectura y entrenamiento

El modelo base es OmniEVIE-4B de Tencent, un modelo multimodal orientado a recuperacion (pipeline `feature-extraction`) que combina un backbone de texto con torre de vision, una proyeccion de recuperacion y un mecanismo de query gate que se aplica sobre la consulta. El backbone de texto emplea componentes conv1d/SSM ademas de atencion, y en la validacion de rendimiento de Xylolabs se identifica como `qwen3_5`. La liberacion incluye el pipeline completo, no solo el encoder de texto.

Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento (GPTQ sobre rejilla BFP) a 248 matrices lineales del backbone de texto, redondeadas a BFP8 con bloque de 16. Las capas sensibles (embeddings, normas, parametros conv1d/SSM, torre de vision y query gate) se mantienen en BF16/FP32. Las puntuaciones de calidad publicadas se obtuvieron mediante emulacion en host CUDA evaluando representaciones BF16 de los pesos de la rejilla BFP, no sobre silicio Tenstorrent. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Recuperacion multimodal texto-imagen y texto-texto mediante representaciones vectoriales (pipeline `feature-extraction`).
- Extraccion de embeddings de imagenes mediante la torre de vision incluida y proyeccion de recuperacion.
- Procesamiento de consultas con query gate, que modula la consulta antes de la recuperacion.
- Extraccion de features de texto con el backbone de texto.
- Inferencia en hardware Tenstorrent Tensix (Blackhole) mediante `tensix-runner`, con trazas de grafo eager y traced.
- Compatibilidad con el paquete de inferencia oficial de Tencent (`omnievie`) en CUDA con FlashAttention 2.
- Soporte de tokenizer y processor incluidos en el paquete.
- Generacion de texto: el modelo base tiene backbone de texto y el benchmark reporta prefill/decode, pero la model card no detalla capacidades de generacion abierta, tool calling, agentes ni modo thinking. No disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Busqueda visual en catalogo de productos: indexar embeddings de imagenes con la torre de vision y recuperar por consulta en lenguaje natural; el modelo incluye proyeccion de recuperacion entrenada para esa tarea y el query gate ajusta la consulta.
- Recuperacion imagen-a-imagen y texto-a-imagen en bancos de imagenes: usar `feature-extraction` para generar vectores y alimentar un indice ANN; la evaluacion sobre CIRR (Recall@1 del 77,34%) es directamente representativa de este escenario.
- Deduplicacion y agrupacion de imagenes: calcular embeddings con el modelo y agrupar por similitud coseno en pipelines de curaduria de datasets.
- Despliegue en entornos con aceleradores Tenstorrent: ejecutar el encoder en un TT-QuietBox 2 (Blackhole) cuando no se dispone de GPU NVIDIA, con 3.169,88 tok/s de prefill y 80-91 tok/s de decodificacion a batch 1 y 0,827 J/token.
- Prototipado de sistemas RAG multimodales: combinar recuperacion de imagenes y texto sobre el mismo espacio vectorial, usando el paquete `omnievie` en CUDA para desarrollo y la variante BFP8 en Tenstorrent para inferencia.
- Evaluacion comparativa de cuantizacion: usar el checkpoint como referencia reproducible para medir el impacto de BFP8 frente a BF16 en tareas de recuperacion, con las metricas publicadas de KL sobre WikiText-2 y acuerdo top-1 como linea base.
- Sistema de moderacion o filtrado de contenido basado en similitud: comparar embeddings de imagenes entrantes contra un conjunto de referencia de contenido no permitido.

## Benchmarks y rendimiento

Calidad (emulacion en host CUDA, runtime evaluando representaciones BF16 de los pesos BFP):

| Checkpoint | WikiText-2 KL vs BF16 | WikiText-2 top-1 agreement | CIRR Recall@1 | IC 95% pareado vs BF16 |
|---|---:|---:|---:|---:|
| Tencent BF16 | 0,000000 | 100,000% | 198/256 (77,34%) | Referencia |
| Xylolabs BFP8 | 0,060509 | 95,187% | 198/256 (77,34%) | [-1,53, +1,53] pp |

CIRR: subconjunto fijo de 256 consultas y 2.197 imagenes candidatas (1.000 por consulta).

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c de 180 W TDP, batch 1, backbone de texto trazado `qwen3_5`):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 3.169,88 | 80,63 | 81,47 | 91,18 | 75,4 | 0,827 |

Medido con `tensix-runner` (fuente de 2026-12-21), `tensix-kernels` (2026-12-20) y TT-NN 0.83.0; las salidas greedy-32 en eager y traced coinciden en 32/32.

## Requisitos de hardware

- Huella de pesos: 9,1 GB de repositorio con la cuantizacion BFP8 y el resto de componentes en BF16/FP32; el checkpoint original BF16 de 4B requiere aproximadamente 8 GB solo en pesos.
- GPU NVIDIA: ejecucion con el paquete `omnievie` en CUDA con FlashAttention 2; el modelo de 4B en BF16 cabe en una GPU de 24 GB (RTX 4090, L4, A10G) con margen y en A100/H100 con holgura. No se publican cifras de VRAM exactas.
- Aceleradores Tenstorrent: la variante `bfp8/` esta probada en un chip Blackhole p300c dentro de TT-QuietBox 2 con 180 W TDP; no se documenta soporte para Wormhole.
- GPU de consumo: no hay metricas publicadas de inferencia en GPUs de consumo; por tamano (4B en BF16) es viable en 24 GB, y las configuraciones de 16 GB dependerian de cuantizacion adicional no incluida en este release.
- Opciones de despliegue: `tensix-runner` (GitHub de Xylolabs) para Tenstorrent y el paquete `omnievie` de Tencent para CUDA. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput/latencia conocidos: los valores de la tabla de Blackhole (prefill 3.169,88 tok/s, decode 80-91 tok/s a batch 1, 0,827 J/token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Calidad/rendimiento reportado |
|---|---|---|---|---|---|
| Xylolabs OmniEVIE-4B-Tenstorrent-Tensix (BFP8) | 4B | no disponible | Tenstorrent Blackhole (1 chip) y CUDA via `omnievie` | Apache 2.0 | CIRR R@1 77,34%, KL 0,0605 vs BF16, 3.169,88 tok/s prefill |
| tencent/OmniEVIE-4B (BF16) | 4B | no disponible | CUDA con FlashAttention 2 | Apache 2.0 | Referencia: CIRR R@1 77,34%, KL 0 |
| Otros modelos de recuperacion multimodal de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria con numeros verificables, por lo que la comparativa se limita al modelo base frente a su version cuantizada.

## Limitaciones y advertencias

- Las metricas de calidad se obtuvieron mediante emulacion en host CUDA evaluando pesos BFP convertidos a BF16, no ejecutando los kernels BFP8 reales sobre Tenstorrent; el comportamiento numerico en silicio puede diferir.
- La caida de KL en WikiText-2 (0,0605) y el acuerdo top-1 del 95,187% implican que aproximadamente un 4,8% de las predicciones top-1 cambian respecto a BF16; en tareas sensibles a un unico token de salida conviene validar por caso.
- La evaluacion de recuperacion se limita a un subconjunto de 256 consultas de CIRR con 2.197 imagenes candidatas; el intervalo de confianza de ±1,53 pp indica que no se aprecia degradacion significativa en esa muestra, pero no cubre otros dominios.
- CIRR no incluye en la informacion proporcionada resultados de otros conjuntos de recuperacion (por ejemplo COCO o Flickr), ni tareas de generation abierta.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el paquete incluye avisos y licencias upstream que deben conservarse (archivos `LICENSE.txt` y `NOTICE`).
- El proyecto es comunitario e independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El rendimiento publicado es a batch 1; no hay datos de escalado a batch mayor ni de concurrencia.
- Las cifras de decodificacion se midieron sobre el backbone de texto trazado (`qwen3_5`); el coste de la torre de vision en prefill de imagenes no se reporta.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo es de extraccion de features, no un generador conversacional verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Checkpoint fuente fijado: https://huggingface.co/tencent/OmniEVIE-4B/tree/5a23e3fef7af4c5938bb181eb5c6fbc7bf17e7b2
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tenstorrent: https://github.com/XylolabsInc/tensix-kernels
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/omnievie-4b-tenstorrent-tensix/
- Codigo de inferencia de Tencent: https://github.com/Tencent/OmniEVIE/tree/af998169e5c5edd50ab1f2b6aa21d2c47e21654a
- Detalles de benchmark (en el repo): BENCHMARKS.md
- Resultados en CSV (en el repo): accuracy.csv
- Subconjunto CIRR (en el repo): cirr-subset.json
