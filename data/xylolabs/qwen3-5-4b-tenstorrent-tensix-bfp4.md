# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs y optimizada para ejecutarse sobre aceleradores Tenstorrent de la arquitectura Tensix (en concreto, Blackhole). El modelo redistribuye los pesos originales en formato de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`) almacenados como tiles de Tensix, lo que permite desplegar un modelo multimodal de 4B en hardware de bajo consumo (180 W TDP) con decodificacion trazada y sin perdida apreciable de calidad.

El repo ofrece dos variantes empaquetadas: `bfp4-packed/` (5,474 GB empaquetados, KL media de 0,04447 frente a BF16) y `bfp8-packed/` (7,258 GB, KL media de 0,00084). La cuantizacion se aplica a las capas de atencion, DeltaNet y MLP, mientras que el resto de tensores permanece en BF16/FP32. El pipeline declarado es `image-text-to-text`, por lo que el modelo conserva capacidades de vision e idioma del modelo base.

Su relevancia actual radica en que demuestra una via practica de portar un LLM multimodal de 4B a silicio no-GPU (Tenstorrent Blackhole) con metricas publicadas de rendimiento y consumo energetico, algo poco habitual en el ecosistema de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas DeltaNet (hibrida atencion/DeltaNet), segun el modelo base Qwen/Qwen3.5-4B |
| Parametros totales | 4B (segun el identificador del modelo base; no verificado en el repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Bloque de coma flotante: `bfloat4_b` (bfp4-packed) y `bfloat8_b` (bfp8-packed); resto de tensores en BF16/FP32 |
| Idiomas soportados | No disponibles (los benchmarks KL cubren posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors organizados como tiles de Tensix (dos carpetas: `bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del Qwen/Qwen3.5-4B, no un entrenamiento nuevo. La arquitectura subyacente combina capas de atencion con capas DeltaNet (mecanismo de atencion lineal recurrente) y MLP, tal como se refleja en la descripcion de las carpetas cuantizadas. El proceso de cuantizacion, implementado en el repo `tensix-bfp-gptq`, convierte los tensores de atencion, DeltaNet y MLP a formatos de bloque `bfloat4_b` o `bfloat8_b` y los empaqueta como tiles nativos de Tensix, dejando el resto de tensores en BF16/FP32.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). La validacion de la cuantizacion se realiza mediante divergencia KL frente a BF16 sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat: 0,04447 para bfp4 y 0,00084 para bfp8. En Blackhole, las capas 0, 16 y 31 alcanzan un PCC >= 0,999966 y la decodificacion greedy coincide con Transformers en 32/32 casos.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (`image-text-to-text`), con soporte de entrada `--image` en `tensix-runner`.
- Capacidades multilingues del modelo base (los benchmarks cubren ingles y coreano; el resto de idiomas no esta detallado).
- Ejecucion en aceleradores Tenstorrent Blackhole mediante `tensix-runner` y `ttnn`.
- Decodificacion trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Soporte de despliegue multi-chip con paralelismo de tensor (TP2 y TP4).
- No se documentan en la informacion disponible capacidades de tool calling, agentes o modo thinking.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: el modelo permite ejecutar tareas de imagen+texto en Blackhole p300c con 69,6 W de consumo en bfp4 a 1 chip, adecuado para entornos con restricciones energeticas.
- Despliegue en edge con TT-QuietBox 2: con 2 o 4 chips se alcanzan 131,61 y 178,04 tok/s sostenidos en bfp4, util para servidores de inferencia de bajo consumo en local.
- Prototipado de pipelines VLM: al conservar el pipeline `image-text-to-text`, sirve para validar flujos de descripcion de imagenes o respuesta a preguntas visuales sobre silicio no-GPU.
- Evaluacion de cuantizacion BFP: los datos de KL (0,04447 en bfp4, 0,00084 en bfp8) permiten comparar el compromiso tamano-calidad en un caso real de 4B multimodal.
- Investigacion en formatos de bloque: el repo `tensix-bfp-gptq` y las utilidades de desempaquetado a BF16 permiten estudiar el impacto de `bfloat4_b`/`bfloat8_b` en capas DeltaNet y MLP.
- Integracion en CI de modelos cuantizados: la coincidencia greedy 32/32 con Transformers facilita tests de regresion de calidad tras cambios en kernels o en el empaquetado.
- Benchmarking de eficiencia energetica: las metricas de J/tok (0,752 en bfp4 1 chip; 1,163 en 4 chips) permiten comparar configuraciones de despliegue.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| bfp4-packed | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| bfp4-packed | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| bfp8-packed | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.312 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| bfp4-packed | 5,474 | 0,04447 |
| bfp8-packed | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole (p300c, 180 W TDP), con configuraciones de 1, 2 y 4 chips (TP2 y TP4).
- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta sobre memoria de Tensix. El tamano empaquetado es de 5,474 GB (bfp4) y 7,258 GB (bfp8), y el repo completo ocupa 9,3 GB.
- GPU consumer: no disponible; el modelo esta empaquetado como tiles de Tensix y no se documenta ejecucion en GPU NVIDIA/AMD.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para desempaquetar a BF16.
- Software requerido: `ttnn 0.83.0`, kernels `02d7470`, `tensix-runner ce67aea` (1 chip) / `f80b900` (2 y 4 chips); soporte de imagen con `tensix-runner` `75a66da`+.
- Throughput y latencia: ver tabla de benchmarks (pp512 hasta 5.591,09 tok/s en 2 chips; decode sostenido hasta 178,04 tok/s en 4 chips con bfp4).
- Eficiencia energetica: 0,752 J/tok en bfp4 a 1 chip; 0,933 J/tok en bfp8 a 1 chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 | 4B (base) | No disponible | Tenstorrent Blackhole | Apache 2.0 | Hugging Face (90 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | GPU/CPU generico | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-4B (GGUF, AWQ, GPTQ) | 4B | No disponible | GPU/CPU | Apache 2.0 (heredada) | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La diferencia clave de esta variante es el formato de bloque BFP y el empaquetado en tiles de Tensix, que la hace especifica para hardware Tenstorrent y no intercambiable con despliegues GPU estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; dependen del modelo base Qwen/Qwen3.5-4B y no se documentan en la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion bfp4 introduce una divergencia KL de 0,04447 frente a BF16, mayor que bfp8 (0,00084), lo que puede afectar a tareas sensibles a la precision.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; los benchmarks de calidad solo cubren ingles y coreano.
- Restricciones de licencia: Apache 2.0, con cambios documentados en `NOTICE`; se debe citar Qwen/Qwen3.5-4B.
- Dependencia de hardware: los pesos estan empaquetados como tiles de Tensix y requieren `tensix-runner` o desempaquetado a BF16 con `tensix-bfp-gptq`; no son directamente utilizables en transformers estandar sin conversion.
- Compatibilidad de software: requiere versiones concretas (`ttnn 0.83.0`, kernels `02d7470`, commits especificos de `tensix-runner`); versiones distintas pueden no funcionar.
- Proyecto comunitario: no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
