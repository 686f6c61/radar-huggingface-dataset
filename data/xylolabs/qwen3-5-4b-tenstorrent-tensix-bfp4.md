# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada en bloque de punto flotante (block floating point, BFP) del modelo Qwen/Qwen3.5-4B, empaquetada especificamente para aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo conserva la arquitectura multimodal image-text-to-text del original, con modulos de atencion, DeltaNet y MLP convertidos a formatos `bfloat4_b` (BFP4) o `bfloat8_b` (BFP8) y almacenados como tiles Tensix nativos, mientras el resto de pesos permanece en BF16/FP32.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 4B parametros con capacidad de vision sobre hardware Tenstorrent (TT-QuietBox 2 con chips Blackhole p300c) mediante el runtime `tensix-runner`, con metricas de rendimiento publicadas (hasta 178 tokens/s en modo steady con 4 chips en BFP4) y una degradacion de calidad medida en KL de 0.04447 para BFP4 y 0.00084 para BFP8 sobre 16.312 posiciones en ingles y coreano. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., distribuido bajo licencia Apache 2.0.

El repo ocupa 9.3 GB e incluye dos carpetas empaquetadas: `bfp4-packed/` (5.474 GB) y `bfp8-packed/` (7.258 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con modulos de atencion, DeltaNet y MLP; cuantizacion block floating point sobre tiles Tensix |
| Parametros totales | 4B (segun el modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atencion, DeltaNet y MLP; resto BF16/FP32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ con block floating point, segun el repositorio `tensix-bfp-gptq`) del Qwen/Qwen3.5-4B original. Los modulos de atencion, DeltaNet y MLP se convierten a `bfloat4_b` o `bfloat8_b` y se almacenan como tiles Tensix nativos; el resto de componentes (embeddings, normalizaciones, cabezas) permanecen en BF16/FP32. La cuantizacion BFP agrupa valores en bloques con exponente compartido, lo que reduce el espacio de almacenamiento sin perder completamente la dinamica de rango.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base recibio RLHF/DPO, ya que esta ficha corresponde a una redistribucion cuantizada y no documenta el entrenamiento original. La innovacion tecnica destacable es el empaquetado especifico para el formato de tiles de Tenstorrent Tensix, que permite ejecucion directa en hardware Blackhole mediante `tensix-runner` sin conversion en tiempo de carga, y la posibilidad de desempaquetar a BF16 con `tensix_bfp.packed unpack`.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 4B parametros.
- Capacidad multimodal image-text-to-text (heredada del modelo base Qwen3.5-4B).
- Modulos DeltaNet para procesamiento de secuencias (arquitectura hibrida del modelo base).
- Ejecucion en aceleradores Tenstorrent Tensix (Blackhole p300c) con decodificacion trazada (traced decode).
- Soporte de MTP (multi-token prediction) en el runtime, aunque desactivado en las mediciones publicadas.
- Capacidades multilingues: no documentadas en la model card; la evaluacion KL cubre ingles y coreano.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: el modelo esta empaquetado para ejecutarse directamente en chips Tensix via `tensix-runner`, lo que permite desplegar un modelo multimodal de 4B en TT-QuietBox 2 sin GPU tradicional. Es adecuado porque los pesos ya estan en formato de tiles nativo y las metricas de throughput estan publicadas.
- Evaluacion de cuantizacion BFP4 vs BFP8: los dos formatos permiten comparar en la misma arquitectura el compromiso entre tamano (5.474 GB vs 7.258 GB) y calidad (KL 0.04447 vs 0.00084). Util para investigadores que estudian cuantizacion de bajo bit en hardware especializado.
- Procesamiento de imagenes y texto en entornos de bajo consumo: con 69.6 W en un solo chip Blackhole y 92.52 tokens/s en steady con BFP4, el modelo es apto para escenarios donde la eficiencia energetica (0.752 J/tok) es critica.
- Prototipado de pipelines multimodales en entornos Tenstorrent: el pipeline image-text-to-text permite construir demos de descripcion de imagenes o VQA sobre hardware Tensix, usando el runtime `tensix-runner`.
- Escalado horizontal en multi-chip: con 4 chips Blackhole se alcanzan 178.04 tokens/s en steady (BFP4), lo que hace viable servir el modelo a varios usuarios concurrentes en un TT-QuietBox 2.
- Investigacion en cuantizacion block floating point: el repositorio `tensix-bfp-gptq` y las metricas KL publicadas sirven como referencia reproducible para estudiar BFP4/BFP8 en modelos multimodales de 4B.
- Desempaquetado a BF16 para reutilizacion: mediante `tensix_bfp.packed unpack` los pesos pueden convertirse a BF16 y usarse en otros runtimes, lo que facilita la portabilidad del modelo cuantizado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, 180 W TDP, clocks de stock, batch 1, traced decode, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

Calidad de cuantizacion (KL sobre 16.312 posiciones en ingles y coreano, plantilla plana y de chat):

| Carpeta | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| `bfp4-packed/` | 5,474 | 0,04447 |
| `bfp8-packed/` | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el modelo se ejecuta en memoria de aceleradores Tenstorrent Tensix, no en GPU. El tamano empaquetado es de 5,474 GB (BFP4) y 7,258 GB (BFP8).
- GPU recomendadas: no aplica; el modelo esta disenado para chips Tenstorrent Blackhole p300c (TT-QuietBox 2). No se documenta ejecucion en GPU NVIDIA/AMD.
- Consumer GPU: no disponible; el formato de tiles Tensix no es compatible con CUDA de forma nativa. Seria necesario desempaquetar a BF16 para usar en GPU.
- Opciones de despliegue: `tensix-runner` (>= ce67aea) para ejecucion en Tenstorrent; `tensix-bfp-gptq` (`tensix_bfp.packed unpack`) para desempaquetar a BF16; descarga via `hf download` con el patron `--include "bfp4-packed/*"`.
- Latencia y throughput: en 1 chip Blackhole, 92,52 tokens/s en steady con BFP4 y 73,94 tokens/s con BFP8; en 4 chips, 178,04 tokens/s (BFP4) y 152,71 tokens/s (BFP8). Consumo de 69,6 W (1 chip BFP4) a 227,6 W (4 chips BFP8). Eficiencia de 0,752 J/tok (1 chip BFP4) a 1,490 J/tok (4 chips BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 | 4B | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | safetensors BF16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen3.5-4B (GPTQ/AWQ/GGUF) | 4B | no disponible | GGUF, safetensors | Apache 2.0 | GPU/CPU |

La diferencia principal frente al modelo base y a cuantizaciones estandar es el empaquetado especifico para tiles Tensix y la inclusion de metricas de rendimiento y KL en hardware Tenstorrent. No se dispone de datos de modelos comparables en el mismo hardware para una comparativa numerica directa.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible de calidad (Mean KL 0.04447 frente a 0.00084 en BFP8); para tareas sensibles a precision conviene usar BFP8 o desempaquetar a BF16.
- El modelo solo se ejecuta de forma nativa en hardware Tenstorrent Tensix; no es portable a GPU sin desempaquetado previo.
- Requiere `tensix-runner` (>= ce67aea) y `ttnn 0.83.0`; versiones distintas pueden no ser compatibles.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Idiomas soportados no documentados; la evaluacion KL solo cubre ingles y coreano, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados en la model card; heredados del modelo base Qwen3.5-4B, no evaluados aqui.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y las notas de cambios en `NOTICE`.
- El recuento de parametros no esta verificado en la informacion proporcionada; el tamano de 4B se infiere del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)
