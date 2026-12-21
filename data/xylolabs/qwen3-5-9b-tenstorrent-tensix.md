# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix es una cuantizacion empaquetada del modelo base Qwen/Qwen3.5-9B, preparada especificamente para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole, TT-QuietBox 2) mediante el formato de pesos block-floating-point (BFP) nativo del hardware. El desarrollo corre a cargo de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

El paquete incluye dos variantes: `bfp4-packed/` (9,374 GB empaquetados, con cuantizacion `bfloat4_b` en atencion, DeltaNet y MLP) y `bfp8-packed/` (12,833 GB, con `bfloat8_b` en las mismas capas), manteniendo el resto de tensores en BF16/FP32. La relevancia actual radica en que permite desplegar un modelo de 9B parametros multimodal (pipeline `image-text-to-text`) en hardware Tenstorrent con un consumo de 74,3 a 248,1 W segun el numero de chips, ofreciendo metricas de calidad (KL medio de 0,03473 en bfp4 y 0,00074 en bfp8 sobre 16.312 posiciones en ingles y coreano) y rendimiento (hasta 124,11 tokens/s en decodificacion con TP4) documentadas de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida, segun la model card) |
| Parametros totales | 9B (heredados del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed), `bfloat8_b` (bfp8-packed), resto BF16/FP32; formato block-floating-point Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (bfp4-packed, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B es un transformer de 9.000 millones de parametros que incorpora capas DeltaNet junto con atencion estandar y MLP. Esta ficha no es un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento (GPTQ sobre block-floating-point, segun el repositorio `tensix-bfp-gptq`) que convierte los tensores de atencion, DeltaNet y MLP a `bfloat4_b` o `bfloat8_b` y los almacena como tiles Tensix para su ejecucion directa en `tt-metal`/`ttnn`/`tt-forge`.

La cuantizacion busca minimizar la divergencia respecto al modelo original: el KL medio es de 0,03473 en la variante bfp4 y de 0,00074 en bfp8, medido sobre 16.312 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat. El repositorio documenta paridad greedy 32/32 y PCC completos en `BENCHMARKS.md`. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, lo que implica entrada de imagen y texto).
- Razonamiento y matematicas heredados del modelo base Qwen3.5-9B (sin datos especificos en la informacion disponible).
- Generacion de codigo (capacidad del modelo base, no verificada en esta ficha).
- Soporte multimodal imagen-texto segun el `pipeline_tag`.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano; el conjunto completo de idiomas no esta disponible.
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner` y `ttnn`, con decodificacion de texto trazada (traced text decode) y MTP desactivado en las mediciones publicadas.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent Blackhole: el paquete permite ejecutar Qwen3.5-9B en TT-QuietBox 2 sin conversion adicional, usando `tensix-runner run` sobre `bfp4-packed/` o `bfp8-packed/`, con 60,48 tokens/s en un chip y 124,11 tokens/s en cuatro chips (TP4).
- Despliegue con restricciones de consumo energetico: con 74,3 W por chip en bfp4 y 1,214 J/token, es adecuado para entornos donde la eficiencia energetica por token es critica, como laboratorios o nodos edge con alimentacion limitada.
- Evaluacion de cuantizacion block-floating-point: investigadores que comparan `bfloat4_b` frente a `bfloat8_b` pueden usar las dos carpetas y el KL medio documentado (0,03473 vs 0,00074) para medir el compromiso calidad-memoria en un modelo real de 9B.
- Prototipado de pipelines multimodal imagen-texto: al declarar `pipeline_tag: image-text-to-text`, el modelo sirve para tareas de descripcion de imagenes o VQA en hardware Tenstorrent, aunque las capacidades exactas de vision no estan detalladas.
- Servicio de chat en produccion sobre Tenstorrent: con 32/32 de paridad greedy y plantilla de chat evaluada, puede integrarse en un endpoint conversacional usando la decodificacion trazada y el modo batch 1 documentado.
- Benchmarking de escalado por tensor parallelism: las tablas de pp512 y tg128 con 1, 2 y 4 chips (TP2, TP4) permiten planificar el numero de chips necesario para alcanzar un throughput objetivo, por ejemplo 91,82 tokens/s estables con TP2 en bfp4.
- Investigacion en formatos BFP: el repositorio `tensix-bfp-gptq` permite desempaquetar a BF16 (`tensix_bfp.packed unpack`) y estudiar la perdida de calidad de la cuantizacion bloque a bloque.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP/chip, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| bfp4-packed | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| bfp4-packed | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| bfp8-packed | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| bfp8-packed | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| bfp8-packed | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Calidad de cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| bfp4-packed | bfloat4_b en atencion, DeltaNet y MLP | 9,374 | 0,03473 |
| bfp8-packed | bfloat8_b en atencion, DeltaNet y MLP | 12,833 | 0,00074 |

El KL se calcula sobre 16.312 posiciones en ingles y coreano (texto plano y plantilla de chat). Paridad greedy 32/32 verificada. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole (TT-QuietBox 2, chip `p300c`, 180 W TDP por chip). No se documenta soporte para GPU convencionales (NVIDIA, AMD).
- Memoria: el repositorio ocupa 16,7 GB; las carpetas empaquetadas pesan 9,374 GB (bfp4) y 12,833 GB (bfp8). La VRAM equivalente no esta disponible porque el formato es especifico de Tensix.
- Escalado: 1, 2 o 4 chips con tensor parallelism (TP2, TP4) segun las tablas publicadas.
- Consumo: 74,3 W (bfp4, 1 chip) hasta 248,1 W (bfp8, 4 chips).
- Software: `tensix-runner` (>= ce67aea), `ttnn 0.83.0`, `tt-metal`, `tt-forge`; desempaquetado a BF16 con `tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`).
- Latencia y throughput: 60,48 tokens/s en tg128 con 1 chip (bfp4) y 124,11 tokens/s con TP4; 41,37 tokens/s con 1 chip (bfp8) y 97,91 tokens/s con TP4.
- No cabe en GPU consumer: el formato de pesos Tensix no es compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (bfp4) | 9B | no disponible | Tensix BFP4, 9,374 GB | Apache 2.0 | Hugging Face, 52 descargas |
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (bfp8) | 9B | no disponible | Tensix BFP8, 12,833 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | BF16/FP32, safetensors | Apache 2.0 | Hugging Face |
| Alternativas cuantizadas para GPU | no disponible | no disponible | GGUF / AWQ / GPTQ | no disponible | no disponible |

La comparativa con otros modelos de 9B cuantizados para GPU no puede completarse con los datos disponibles; la diferencia principal frente al modelo base es el formato Tensix y la reduccion de tamano (9,374 GB frente al repo de 16,7 GB).

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en Tenstorrent Tensix (Blackhole); no es ejecutable en GPU NVIDIA/AMD ni en CPU con las herramientas habituales (vLLM, llama.cpp, Ollama).
- La variante bfp4 introduce una divergencia medible (KL medio 0,03473) frente al modelo base; para tareas sensibles a la precision puede ser preferible bfp8 (KL 0,00074) a costa de mayor tamano y menor throughput.
- Las mediciones publicadas usan batch 1, MTP desactivado y decodificacion trazada; el rendimiento con lotes mayores o con MTP activo no esta documentado.
- La evaluacion de calidad KL se limita a ingles y coreano; el rendimiento en castellano y otros idiomas no esta verificado en la informacion disponible.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El numero de descargas (52) y likes (0) indica una adopcion muy limitada, por lo que el soporte de la comunidad es escaso.
- Al heredar del modelo base Qwen3.5-9B, las limitaciones de contexto, idioma y alucinacion del original aplican, aunque no se detallan en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
