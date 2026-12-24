# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix

## Resumen

gemma-4-E4B-Tenstorrent-Tensix es una exportacion cuantizada de google/gemma-4-E4B preparada por Xylolabs para ejecutarse sobre aceleradores NPU Tenstorrent Tensix (arquitectura Blackhole). El modelo base es multimodal (pipeline any-to-any: texto, imagen y audio) e incluye un modo de decodificacion "traced" con kernels optimizados mediante tensix-runner. El repositorio distribuye dos variantes en formato de tiles Tensix: una con atencion y MLP en `bfloat4_b` (8 bits con bloque flotante) y otra en `bfloat8_b`, manteniendo el resto de las capas en `bf16`.

La relevancia de esta ficha radica en que ofrece una via de despliegue de un modelo multimodal de la familia Gemma 4 sobre hardware NPU que no es GPU convencional, con metricas de rendimiento y consumo energetico por token medidas en chips Blackhole p300c. En modo 1-chip `bfp4-packed` alcanza 58,83 tok/s en decodificacion (tg128 d0) con 67 W, y con 4 chips en TP4 llega a 76,81 tok/s. La cuantizacion `bfp4_b` introduce una divergencia media de KL de 0,05101 frente a BF16 en 8.176 posiciones de texto ingles y coreano, mientras que `bfp8_b` reduce esa divergencia a 0,00186.

El tamano del repositorio es de 16,0 GB y la licencia declarada es Apache 2.0, con un fichero NOTICE que documenta los cambios. No se publican parametros totales, contexto ni benchmarks de calidad estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; exportacion en formato de tiles Tensix (tt-metal/ttnn) con bloques flotantes `bfloat4_b` y `bfloat8_b` |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point en formato Tensix: `bfloat4_b` (atencion y MLP) y `bfloat8_b` (atencion y MLP); resto de capas en `bf16` |
| Idiomas soportados | No disponible en la model card (la evaluacion KL incluye posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix; capas de atencion y MLP en `bfloat4_b`/`bfloat8_b`, resto en `bf16` |

Datos adicionales de la exportacion:

| Carpeta | Formatos | Tamano (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 13,720 | 0,00186 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base google/gemma-4-E4B en la informacion proporcionada. Lo unico documentado es que el pipeline declarado es any-to-any, lo que indica soporte multimodal de entrada y salida, y que la variante de Xylolabs es una cuantizacion post-entrenamiento del modelo base.

La innovacion tecnica de esta exportacion es el empaquetado en tiles Tensix con aritmetica de bloques flotantes (`bfloat4_b` y `bfloat8_b`) para ejecutarse en NPU Tenstorrent mediante `tensix-runner` v0.2.0 o superior. El proceso de cuantizacion se documenta en el repositorio `XylolabsInc/tensix-bfp-gptq`, que tambien permite desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack`. Las mediciones de rendimiento se realizaron con kernels propios y con decodificacion traceada; segun la model card, todas las filas coinciden con `transformers` en 32 de 32 tokens greedy.

## Capacidades

- Generacion de texto multimodal (pipeline any-to-any).
- Procesamiento de imagen y audio: los flags `--image` y `--audio` de `tensix-runner` v0.2.0 o superior ejecutan entradas de imagen y audio en Blackhole.
- Decodificacion autoregresiva con salida alineada con `transformers` en pruebas greedy de 32 tokens.
- Ejecucion distribuida en paralelo de tensor (TP2 y TP4) sobre varios chips Blackhole.
- Modo de kernels optimizados (`--kernels`) con ganancia de throughput frente al modo stock.
- La model card no documenta de forma explicita tool calling, soporte de agentes, thinking mode ni cobertura multilingue detallada.

## Casos de uso

- Despliegue de inferencia multimodal en NPU Tenstorrent Blackhole: el modelo esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner`, lo que permite inferencia de un modelo Gemma 4 multimodal fuera de GPU convencional en entornos con TT-QuietBox o tarjetas p300c.
- Servicio de chat de baja latencia con decodificacion traceada: en 1 chip `bfp4-packed` se obtienen 58,83 tok/s en tg128 d0 con 67 W, adecuado para asistentes interactivos donde importa el consumo energetico por token (0,870 J/tok).
- Escalado de throughput con TP4: en 4 chips se alcanzan 76,81 tok/s en tg128 d0 y 3.812 tok/s en pp512 con `bfp4-packed`, util para procesamiento por lotes de prompt largo en pipelines de extraccion o resumen.
- Procesamiento de imagen y audio en el borde o en nodos dedicados: los flags `--image` y `--audio` permiten clasificacion, descripcion o transcripcion con el mismo runner en Blackhole.
- Evaluacion energetica de despliegues: el repositorio publica energia por token (J/tok) y potencia (W) por modo de ejecucion, lo que permite dimensionar y comparar costes operativos en produccion.
- Investigacion sobre cuantizacion en bloques flotantes: las dos variantes con KL medido frente a BF16 (0,05101 y 0,00186) sirven para estudiar el compromiso entre tamano, fidelidad y rendimiento en hardware Tensix.
- Integracion en entornos con presupuesto de memoria reducido: `bfp4-packed` ocupa 11,775 GB frente a 13,720 GB de `bfp8-packed`, lo que facilita el despliegue en configuraciones con memoria limitada del dispositivo.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificacion plana traceada, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 (`--kernels`) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 (`--kernels`) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c traced (`--kernels`) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp8-packed/` | 2c TP2 (`--kernels`) | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| `bfp8-packed/` | 4c TP4 (`--kernels`) | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |
| `bfp4-packed/` | 1c traced (stock) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| `bfp8-packed/` | 1c traced (stock) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Fidelidad frente a la referencia BF16 (KL media en 8.176 posiciones de texto ingles y coreano, WikiText-2 test y Wikipedia en coreano):

| Carpeta | KL media frente a BF16 |
|---|---:|
| `bfp4-packed/` | 0,05101 |
| `bfp8-packed/` | 0,00186 |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente chips Blackhole p300c (mediciones sobre TT-QuietBox 2).
- Memoria: el repositorio ocupa 16,0 GB; la carpeta `bfp4-packed/` pesa 11,775 GB y `bfp8-packed/` 13,720 GB, por lo que el requisito de memoria del dispositivo debe cubrir al menos el tamano de la carpeta seleccionada.
- Configuraciones medidas: 1 chip (1c), 2 chips en TP2 y 4 chips en TP4.
- No se proporcionan requisitos de GPU convencional (A100, H100, RTX 4090) ni datos de compatibilidad con CUDA en la informacion disponible.
- Despliegue: `tensix-runner` v0.2.0 o superior, con soporte de `--kernels` y de los flags `--image` y `--audio` en Blackhole. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia medidos: decodificacion de 26,0 a 76,81 tok/s segun variante y configuracion; prefill pp512 de 2.028 a 4.865 tok/s.
- Consumo: de 54,5 W a 202,8 W segun configuracion; eficiencia de 0,870 a 2,439 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-Tenstorrent-Tensix (esta ficha) | No disponible | No disponible | Hasta 76,81 tok/s tg128 d0 en 4 chips Blackhole; KL 0,05101 (`bfp4_b`) y 0,00186 (`bfp8_b`) frente a BF16 | Apache 2.0 | Hugging Face, 34 descargas |
| google/gemma-4-E4B | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo base en Hugging Face |
| Alternativas de la misma categoria en NPU Tensix | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos del mismo tamano o de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b` introduce una divergencia media de KL de 0,05101 frente a BF16, aproximadamente 27 veces mayor que la de `bfloat8_b` (0,00186); en tareas sensibles a la fidelidad conviene evaluar `bfp8-packed` o desempaquetar a `bf16`.
- El modelo solo es compatible con hardware Tenstorrent Tensix y requiere `tensix-runner` v0.2.0 o superior; no hay evidencia en la informacion disponible de ejecucion en GPU o CPU.
- El soporte de imagen y audio requiere, segun la model card, `tensix-runner` v0.2.0 o superior en Blackhole; no se documenta en otras arquitecturas de la familia.
- El rendimiento documentado corresponde a batch 1 y a las condiciones concretas de los tests (traced, `ttnn 0.83.0`, versiones de fuente especificas de `tensix-runner`); los valores pueden variar con otras versiones o cargas.
- No se documentan sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- No se documenta la cobertura de idiomas; la evaluacion KL solo incluye texto en ingles y coreano.
- La licencia declarada es Apache 2.0, pero se recomienda revisar el fichero `NOTICE` y la licencia del modelo base google/gemma-4-E4B antes de un uso comercial, dado que no se proporciona el texto de dicha licencia en la informacion.
- El proyecto es una iniciativa independiente de la comunidad y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Longitud de contexto maxima, parametros y arquitectura interna no estan disponibles, lo que limita el dimensionamiento de preproduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
