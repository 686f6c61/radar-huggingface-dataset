# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix es una distribucion cuantizada del modelo de lenguaje ornith-ai/Ornith-1.5-9B, publicada por Xylolabs (usuario Xylolabs en Hugging Face) y optimizada para ejecutarse sobre aceleradores Tenstorrent Tensix, en particular Blackhole. El repositorio ofrece los pesos empaquetados en tiles de coma flotante en bloque (block floating point) propios de la arquitectura Tensix, con el formato `bfp4-packed`, que combina tensores en `bfloat4_b` y `bfloat8_b` con el resto en BF16.

El modelo base es un transformer de 9.000 millones de parametros de la familia Qwen3.5, con soporte para ingles y coreano, y esta pensado para generacion de texto. La relevancia de esta variante es que permite desplegar un modelo de 9B en hardware de inferencia dedicado de bajo consumo (180 W TDP por chip p300c) con decodificacion trazada y hasta cuatro chips en paralelo, alcanzando 130,67 tok/s sostenidos. La licencia es MIT, heredada del modelo base, con componentes Qwen3.5 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (con capas DeltaNet y atencion) |
| Parametros totales | 9.000 millones (9B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfp4-packed`: DeltaNet inputs, Q/K/V de atencion y MLP en `bfloat4_b`; salidas de DeltaNet y atencion en `bfloat8_b`; resto en BF16; tiles Tensix |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | MIT (base), componentes Qwen3.5 bajo Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados (`bfp4-packed/`), safetensors en el repo |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura transformer de la familia Qwen3.5, que segun los tags del repositorio incluye capas DeltaNet (un mecanismo de atencion lineal recurrente) junto con atencion clasica Q/K/V. Esta variante no ha sido reentrenada: Xylolabs aplica una cuantizacion post-entrenamiento a coma flotante en bloque (block floating point, BFP) adaptada a los tiles de los nucleos Tensix de Tenstorrent, mediante su herramienta `tensix-bfp-gptq`.

La cuantizacion se reparte por tipos de tensor: las entradas de DeltaNet, las proyecciones Q/K/V de atencion y las capas MLP usan `bfloat4_b`; las salidas de DeltaNet y atencion usan `bfloat8_b`; el resto de tensores permanecen en BF16. El repositorio reporta una divergencia media de KL frente a BF16 de 0,0545 para el paquete `bfp4-packed`, de 9,652 GB empaquetados. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y conversacion multi-turno (heredado del modelo base Qwen3.5).
- Capacidad de codigo y matematicas segun el modelo base (sin datos de benchmarks especificos en la informacion disponible).
- Ejecucion en aceleradores Tenstorrent Blackhole (TT-QuietBox 2) con 1, 2 o 4 chips en paralelo.
- Decodificacion trazada (traced decode) y modo MTP (multi-token prediction) desactivado por defecto en las mediciones publicadas.
- Precision verificada: las capas 0, 16 y 31 alcanzan PCC >= 0,999974 frente a BF16, y la decodificacion greedy coincide con Transformers en 30+2/32 (1 y 2 chips) y 31+1/32 (4 chips).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: desplegar el modelo en un TT-QuietBox 2 o en chips Blackhole p300c para generacion de texto en produccion con 58-131 tok/s segun el numero de chips, aprovechando el bajo consumo (77,7 W en 1 chip).
- Servicio de chat en ingles y coreano: el soporte bilingue permite atender conversaciones en ambos idiomas con un unico modelo cuantizado de 9,6 GB empaquetados.
- Evaluacion de cuantizacion BFP: usar la divergencia KL de 0,0545 frente a BF16 como referencia para validar pipelines de cuantizacion en block floating point sobre Tensix.
- Prototipado en entornos de bajo presupuesto energetico: con 1,246 J/tok en un solo chip, es adecuado para despliegues con restricciones de energia.
- Escalado horizontal con tensor parallelism: pasar de 1 a 4 chips incrementa el throughput de 58,05 a 119,62 tok/s en tg128 d=0, util para servicios con mayor demanda.
- Investigacion en arquitecturas hibridas: estudiar el comportamiento de DeltaNet y atencion bajo cuantizacion `bfloat4_b`/`bfloat8_b` en silicio Tensix.
- Integracion en pipelines de generacion de texto con Transformers: los pesos pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` para su uso en entornos estandar.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.999,09 | 58,05 | 55,41 | 62,42 | 77,7 | 1,246 |
| `bfp4-packed/` | 2 | 2.920,03 | 77,74 | 77,68 | 88,70 | 131,7 | 1,485 |
| `bfp4-packed/` | 4 | 5.554,28 | 119,62 | 118,19 | 130,67 | 236,2 | 1,807 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible como requisito de GPU; el modelo esta empaquetado para memoria de aceleradores Tenstorrent Tensix (9,652 GB empaquetados).
- GPU recomendadas: no aplica directamente; el formato Tensix requiere hardware Tenstorrent Blackhole (p300c) o compatible con `tensix-runner`.
- Consumer GPU: no disponible; no se documenta ejecucion en RTX 4090 u otras GPU de consumo sin desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior; `tensix-bfp-gptq` para desempaquetar tiles a BF16; Transformers tras desempaquetar.
- Latencia y throughput: 58,05-130,67 tok/s en decodificacion segun numero de chips; 2.920-5.554 tok/s en prefill pp512; energia entre 1,246 y 1,807 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix | 9B | No disponible | BFP4/BFP8 Tensix | MIT | Hugging Face, 62 descargas |
| ornith-ai/Ornith-1.5-9B (base) | 9B | No disponible | BF16 | MIT | Hugging Face |
| Qwen3.5 (componentes) | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: los tensores en `bfloat4_b` introducen una divergencia KL media de 0,0545 frente a BF16; puede degradar tareas sensibles a precision numerica.
- Dependencia de hardware: los pesos estan en formato Tensix y requieren `tensix-runner` o desempaquetado previo a BF16; no son ejecutables directamente en GPU convencionales.
- Idiomas limitados: solo ingles y coreano; no se documenta soporte para castellano.
- Contexto no documentado: no se indica la longitud maxima de contexto, lo que dificulta planificar despliegues con ventanas largas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion.
- Licencia: MIT para el modelo base, pero los componentes Qwen3.5 heredan Apache 2.0; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Adopcion baja: 62 descargas y 0 likes en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-9b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
