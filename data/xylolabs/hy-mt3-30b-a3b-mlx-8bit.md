# Xylolabs/Hy-MT3-30B-A3B-MLX-8bit

## Resumen

Hy-MT3-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo de traduccion Hy-MT3-30B-A3B, desarrollado originalmente por Tencent. La conversion la firma Xylolabs y se distribuye en el formato nativo de MLX (safetensors) para su uso con `mlx-lm`, la libreria de inferencia de Apple para el framework MLX. El modelo base es un transformer MoE de 30.000 millones de parametros totales con 3.000 millones activos, orientado a traduccion automatica entre 102 idiomas.

El problema que resuelve es la traduccion de alta calidad entre un abanico linguistico muy amplio, incluyendo idiomas de bajos recursos y escrituras no latinas, con un coste de inferencia bajo gracias a su arquitectura MoE esparsa (solo 3B parametros activos por token). La cuantizacion a 8 bits reduce el peso en disco a 31,96 GB, menos de la mitad del modelo en BF16, manteniendo una divergencia KL muy baja frente al original (0,0357 en WikiText-2, 0,0226 en chat) y un chrF++ medio de 43,91 en seis direcciones de WMT24++.

Es relevante ahora para desarrolladores y investigadores que trabajan en macOS con Apple Silicon, porque permite ejecutar un modelo de traduccion de 30B con calidad casi sin perdida en hardware de-consumo con memoria unificada, algo impracticable con el modelo en BF16 completo. La ventana de contexto, la composicion exacta del corpus de entrenamiento y los detalles de arquitectura interna no se han publicado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `hy_v3`, codigo `hy_v3.py`); numero de capas, cabezas y dimension oculta: no disponible |
| Parametros totales | 30B (segun la model card) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bit (esta version); el autor ofrece tambien una variante MLX 4-bit |
| Idiomas soportados | 102 (incluye es, ca, gl, eu, en, zh, ja, ko, ar, hi, ru, etc.; la lista completa de tags figuran 102 codigos ISO) |
| Licencia | Apache 2.0 (el codigo `hy_v3.py` bajo MIT) |
| Formato de pesos | safetensors (MLX nativo) |
| Tamano del repositorio | 32,0 GB |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Pipeline | translation |
| Modelo base | tencent/Hy-MT3-30B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 30B de parametros totales y 3B activos. Solo una fraccion de los expertos se activa por token, lo que reduce el coste computacional y de memoria activa durante la inferencia sin sacrificar capacidad representacional. La model card no detalla el numero de capas, el numero de expertos, el mecanismo de routing ni el contexto maximo, por lo que esos extremos deben confirmarse con la ficha del modelo base.

Xylolabs realiza una cuantizacion de calibracion GPTQ/BFP (los repositorios asociados se refieren a `tensix-bfp-gptq`) sobre el checkpoint BF16 para producir pesos de 8 bits compatibles con `mlx-lm`. No consta informacion publicada sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO). La unica innovacion tecnica documentada en esta ficha es la propia cuantizacion, con el detalle de la degradacion medida frente al BF16 (KL y top-1 agreement) y la evaluacion de traduccion.

## Capacidades

- Traduccion automatica entre 102 idiomas, con instrucciones en lenguaje natural sobre el idioma destino.
- Traduccion en ambos sentidos, incluidos pares como en-zh, zh-en, en-ko, ko-en, en-ja y ja-en (evaluados en WMT24++).
- Cobertura de idiomas de bajos recursos y escrituras no latinas (p. ej. am, km, lo, my, si, ta, te, yue, ckb, bo, mn).
- Instrucciones de prompt tipo "Translate the following text into English. Note that you should only output the translated result..." que restringen la salida a la traduccion.
- Ejecucion local en macOS con `mlx-lm` y `--trust-remote-code`.
- Tool calling, agentes, razonamiento multi-paso, vision y audio: no disponibles o no documentados.

## Casos de uso

- Traduccion local en macOS para desarrolladores de Apple Silicon: el modelo corre mediante `mlx-lm` usando memoria unificada, sin depender de la nube ni de CUDA, lo que permite procesar documentos confidenciales que no deben salir del portatil o del escritorio.
- Localizacion de productos y documentacion tecnica: la cobertura de 102 idiomas y la salida restringida a la traduccion permiten generar articulos, guias y changelogs en catalan, gallego, euskera, ingles, frances y otros achados sin una infraestructura GPU dedicada.
- Traduccion de soporte al cliente multilingue en lote: el modelo acepta segmentos cortos con prompts de traduccion directa, adecuado para pipelines que traducen tickets o conversaciones hacia una lengua interna comun antes de su clasificacion.
- Investigacion en NLP comparada: la publicacion de metricas KL frente a BF16 y chrF++ por direccion hace del modelo una referencia reproducible para medir cuantizacion 8-bit y 4-bit sobre un modelo MoE de 30B.
- Traduccion de contenido academico o periodistico entre lenguas europeas y asiaticas: la evaluacion en WMT24++ avala el uso como motor de traduccion de calidad media-alta para articulos completos segmentados por parrafos.
- Servicios de traduccion sin conexion en el borde (edge): el modelo activa solo 3B parametros, por lo que en equipos con 64 GB o mas de memoria unificada puede servir peticiones de politono simultaneas con menor exigencia de computo por token.
- Traduccion de datos para entrenamiento de modelos: generar corpus paralelos sinteticos entre lenguas mayoritarias y minoritarias, con la cautela de que no se ha documentado un filtro de calidad propio.

## Benchmarks y rendimiento

Los resultados publicados por Xylolabs comparan la cuantizacion 8-bit con su hermano 4-bit frente al BF16 del modelo base. La metrica KL se mide contra BF16 en WikiText-2, chat y texto no visto; chrF++ es la media de seis direcciones sobre 1.200 segmentos de WMT24++.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 31,96 GB | 0,035655 | 95,794% | 0,022650 | 96,863% | 0,066562 | 95,235% | 43,91 |
| Xylolabs MLX 4-bit | 17,76 GB | 0,083759 | 91,824% | 0,045647 | 93,941% | 0,115990 | 91,588% | 43,77 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,33 | 52,40 | 36,91 | 53,97 | 34,37 | 49,50 |
| Xylolabs MLX 4-bit | 36,42 | 52,27 | 36,40 | 53,60 | 34,28 | 49,62 |

No hay metricas publicadas del modelo base frente a otros traductores en la informacion disponible; el archivo `BENCHMARKS.md` del repositorio puede contener las comparativas completas, pero su contenido no figura en los datos proporcionados.

## Requisitos de hardware

- Memoria: el repositorio ocupa 32,0 GB de pesos. Para inferencia en 8-bit hay que sumar la cache KV y el overhead de `mlx-lm`; una estimacion practica es disponer de al menos 40 GB de memoria unificada, y se recomienda 48-64 GB para trabajar con margen.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M3/M4 Max o Ultra de 64 GB o mas); no es ejecutable en GPU NVIDIA de forma nativa porque el formato es MLX. Para CUDA habria que usar el modelo base en BF16 o una cuantizacion GGUF/AWQ no disponible en esta ficha.
- Cabe en hardware de-consumo de Apple con 64 GB; no cabe en Mac con 16 o 24 GB. En GPUs de-consumo NVIDIA de 24 GB (RTX 4090) no cabe en 8-bit MLX, y en BF16 el modelo de 30B tampoco.
- Despliegue: `mlx-lm` (probado en la version 0.32.2) con `--trust-remote-code`; vLLM, llama.cpp, Ollama y TGI no soportan MLX de forma directa en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, la generacion por token es mas rapida que una equivalente densa de 30B, pero no constan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-MLX-8bit | 30B (3B activos) | no disponible | chrF++ 43,91 (6 dir.), KL 0,0357 vs BF16 | Apache 2.0 | safetensors MLX, 31,96 GB |
| Xylolabs/Hy-MT3-30B-A3B-MLX-4bit | 30B (3B activos) | no disponible | chrF++ 43,77, KL 0,0838 vs BF16 | Apache 2.0 | safetensors MLX, 17,76 GB |
| tencent/Hy-MT3-30B-A3B | 30B (3B activos) | no disponible | Referencia BF16 | Apache 2.0 | pesos BF16 |
| Otros traductores NN (NLLB, MADLAD, etc.) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparativa con la familia NLLB u otros traductores especializados no se puede hacer con datos fiables porque la informacion disponible no incluye sus resultados frente a este modelo.

## Limitaciones y advertencias

- Sesgos: no se documenta auditoria de sesgos; como modelo de traduccion puede reproducir estereotipos y sesgos culturales presentes en sus datos de entrenamiento.
- Alucinacion y fidelidad: en traduccion existen riesgos de omision, adicion o cambio de sentido, especialmente en textos largos, dominio tecnico y lenguas con menos datos; conviene evaluar en el domino concreto antes de produccion.
- Direcciones cubiertas en evaluacion: solo se publican chrF++ para seis direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en); el rendimiento en otros de los 102 idiomas no esta medido en la ficha.
- Contexto: se desconoce la longitud maxima soportada; la traduccion de documentos largos requiere segmentar y puede perder coherencia discursiva.
- Licencia: Apache 2.0 permite uso comercial con atribucion; `hy_v3.py` tiene licencia MIT, que conviene revisar por separado junto con `NOTICE`.
- Portabilidad: los pesos son MLX; para otros entornos (CUDA, CPU Linux) hace falta otra cuantizacion o el modelo base, no directamente este repositorio.
- Modelo comunitario cuantizado por un tercero: no es la publicacion oficial de Tencent; posibles cambios de `mlx-lm` o de dependencias pueden afectar la compatibilidad (`--trust-remote-code` ejecuta codigo del repositorio).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Variante 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-mlx-8bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repositorio: `BENCHMARKS.md` (en el propio repositorio)
- Licencia: `LICENSE.txt` y `NOTICE`; licencia de `hy_v3.py`: `LICENSE.mlx-lm` (en el repositorio)
