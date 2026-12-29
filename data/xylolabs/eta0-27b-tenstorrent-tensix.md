# Xylolabs/ETA0-27B-Tenstorrent-Tensix

## Resumen

ETA0-27B-Tenstorrent-Tensix es una redistribucion cuantizada del checkpoint OpenMOSS-Team/ETA0-27B, un modelo multimodal de tipo image-text-to-text de 27.000 millones de parametros orientado a agentes encarnados (embodied agents). Lo publica Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su proposito es empaquetar los pesos en el formato propietario de tiles Tensix para ejecutar el modelo sobre aceleradores Tenstorrent (Blackhole y Wormhole) mediante el runtime tensix-runner.

El punto de interes es que ofrece dos variantes empaquetadas: bfloat8_b (bfp8-packed, 30,57 GB) y bfloat4_b (bfp4-packed, 18,41 GB). La version bfp4 cabe en un unico chip Blackhole de 32 GB junto con la cache de 2,1 GB para un contexto de 32K, mientras que bfp8 requiere al menos dos chips, lo que abre la puerta a inferencia de un modelo de 27B en hardware Tenstorrent de consumo/datacenter compacto.

El modelo base ETA0-27B, publicado por el equipo OpenETA del Shanghai Innovation Institute, es un derivado fine-tuneado de Qwen3.8-27B que lee multiples vistas de camara y estado del robot, razona el siguiente paso y emite llamadas a herramientas estructuradas. La ficha se centra en la redistribucion cuantizada, pero incluye las capacidades y resultados del modelo base cuando la informacion esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder visual de 27 capas + LLM derivado de Qwen3.8-27B) con multi-token prediction (DFlash2, K=7) |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32K (cache de 2,1 GB documentada) |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed) y bfloat4_b (bfp4-packed) en formato tile Tensix; unpack a bf16 via tensix_bfp.packed |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (bfp8-packed/ y bfp4-packed/); repo de 48,9 GB |

## Arquitectura y entrenamiento

El modelo base es un multimodal image-text-to-text basado en Qwen3.8-27B, con un encoder visual de 27 capas (`model.visual.*`, linears en bfloat8_b en esta redistribucion). El checkpoint original incluye 18 shards safetensors numerados mas un fichero `model-mtp.safetensors` con los pesos entrenados de multi-token prediction. El proceso de inferencia en agentes encarnados usa DFlash2 con K=7 como mecanismo de decodificacion especulativa y ejecuta el modelo con TP2 (tensor parallelism de grado 2).

La redistribucion de Xylolabs aplica cuantizacion BFP (block floating point) de tipo GPTQ sobre los pesos, empaquetados como tiles Tensix para el stack ttnn 0.83.0. Se midio la divergencia KL y la tasa de acuerdo top-1 frente a BF16 on WikiText-2, datos de chat y texto held-out; los resultados estan en BENCHMARKS.md y se resumen en la seccion de benchmarks. No se dispone de informacion sobre la composicion del dataset de entrenamiento del modelo base, ni sobre tecnicas especificas de RLHF/DPO.

## Capacidades

- Generacion de texto, razonamiento y emision de llamadas a herramientas estructuradas.
- Entrada multimodal: image-text-to-text; procesa multiples vistas de camara (requerido para el caso de uso de robotica).
- Soporte de tool calling: el modelo emite acciones como tool calls que el entorno OpenETA ejecuta y devuelve observaciones para que el modelo verifique y ajuste.
- Soporte de agentes y razonamiento multi-step: nativo, el modelo esta disenado para bucles de control donde cada accion se propone, ejecuta, obtiene feedback y se corrige.
- Multi-token prediction (MTP) entrenado para decodificacion especulativa (DFlash2, K=7).
- Capacidades multilingues: no disponible (idiomas no documentados en la informacion).

## Casos de uso

- Robotica de manipulacion en simulacion: el modelo lee vistas de camara y estado propietario del robot y emite tool calls para controlar el entorno. Apropiado porque el fine-tune de OpenETA esta entrenado en entornos LIBERO, LIBERO-Pro y RoboCasa.
- Generacion de codigo de control para agentes encarnados: dado un objetivo y observaciones, el modelo propone secuencias de acciones y se autocorrige con el feedback del entorno.
- Evaluacion de politicas robóticas en benchmark: usar el checkpoint para reproducir los resultados publicados (79,79% de exito agregado en 1.638 episodios validos) y comparar nuevas estrategias.
- Investigacion en cuantizacion para hardware de aceleracion especializada: bfp4/bfp8 frente a BF16 en un modelo multimodal grande permite estudiar el trade-off precision/memoria en chips Tensix.
- Asistentes multimodales de vision y texto generico: por la pipeline image-text-to-text el modelo puede gestionar conversaciones con imagenes, aunque esta redistribucion esta orientada y optimizada para tensix-runner.
- Inferencia on-device en Blackhole de un solo chip: el empaquetado bfp4 (20,6 GB incluyendo cache) permite ejecutar un 27B multimodal en un chip de 32 GB para tareas de procesamiento local con privacidad de datos.
- Integracion en pipelines agenticos con tool calling: al emitir llamadas estructuradas se puede conectar a APIs de calendario, monitorizacion de sensores o sistemas SCADA en escenarios de automatizacion.

## Benchmarks y rendimiento

Resultados de simulacion del modelo base (evaluados con TP2, DFlash2 K=7, simulacion en CPU):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79% | — |

Desglose LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal, 65/100 LIBERO-10. Cuenta los timeouts como fallos y excluye dos fallos de compresion de contexto por errores de infraestructura.

Divergencia KL y acuerdo top-1 de la cuantizacion medidos en H200 frente a BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BFP8 (`bfp8-packed/`) | 30,57 GB | 0,000840 | 98,74% | 0,047487 | 97,47% | 0,000953 | 98,85% | 0,016427 |
| BFP4 (`bfp4-packed/`) | 18,41 GB | 0,028692 | 93,00% | 0,467966 | 87,80% | 0,051361 | 92,66% | 0,182673 |

Rendimiento en Blackhole p300c (180 W TDP, batch 1, decode simple, trazado con kernels, ttnn 0.83.0, solo ruta de texto; coincidencia de tokens greedy 32/32 frente a Transformers):

| Variante | Chips | pp512 | tg128 d0 | d4096 | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007 | 21,13 | 20,68 | 77,8 | 3,593 |
| `bfp4-packed/` | 2 (TP2) | 1.590 | 31,64 | 31,15 | 141,7 | 4,254 |
| `bfp4-packed/` | 4 (TP4) | 2.165 | 48,37 | 47,63 | 262,2 | 5,042 |
| `bfp8-packed/` | 2 (TP2) | 1.351 | 23,06 | 22,79 | 142,8 | 5,957 |
| `bfp8-packed/` | 4 (TP4) | 2.019 | 38,15 | 37,76 | 271,3 | 6,972 |

## Requisitos de hardware

- VRAM/memoria: bfp4-packed ocupa 20,6 GB con cache de contexto 32K (2,1 GB), por lo que cabe en un solo chip Blackhole de 32 GB. bfp8-packed ocupa 32,7 GB con cache, requiriendo minimo dos chips Blackhole.
- GPU: la redistribucion esta orientada a Tenstorrent Blackhole (32 GB por chip) y Wormhole. Para evaluar calidad, los benchmarks de cuantizacion se midieron en NVIDIA H200.
- Escalado: soporta `--chips 2` y `--chips 4` con bfp8-pack (TP2/TP4), y TP2/TP4 con bfp4-pack. Mas chips aumentan throughput pero empeoran J/tok (de 3,593 a 5,042 en bfp4).
- Throughput: 21,13 tok/s en decode simple con un Blackhole (bfp4), 48,37 tok/s con cuatro chips. Prefill pp512 de 1.007 a 2.165 tokens/s.
- Eficiencia: 3,593 J/tok en bfp4 a 77,8 W; 6,972 J/tok en bfp8 TP4 a 271,3 W.
- Despliegue: tensix-runner (runtime Xylolabs) con kernels tensix-kernels v0.4.0; requiere compilar kernels en la primera ejecucion. Para unpack a bf16 usar `python -m tensix_bfp.packed unpack` del repo tensix-bfp-gptq.
- No es un modelo directamente desplegable en vLLM, llama.cpp, Ollama o TGI porque los pesos estan en formato tile Tensix propietario; para esos stacks seria necesario hacer unpack a bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Hardware objetivo | Rendimiento |
|---|---|---|---|---|---|---|
| ETA0-27B-Tenstorrent-Tensix (bfp4) | 27B | 32K | bfloat4_b empaquetado Tensix | Apache 2.0 | Blackhole 1 chip (32 GB) | 21,1 tok/s, 79,79% exito sim. (base) |
| ETA0-27B-Tenstorrent-Tensix (bfp8) | 27B | 32K | bfloat8_b empaquetado Tensix | Apache 2.0 | Blackhole 2 chips | 23,1 tok/s (TP2) |
| OpenMOSS-Team/ETA0-27B (base BF16) | 27B | 32K | BF16 safetensors | Apache 2.0 | GPU NVIDIA (H200 medida) | referencia KL 0, base de los calculos |
| Qwen3.8-27B (origen) | 27B | no disponible en la informacion | safetensors | no disponible en la informacion | GPU | no disponible |

## Limitaciones y advertencias

- Formato propietario Tensix: no usable fuera del stack ttnn/tensix-runner salvo unpack a bf16, que requiere ~55 GB de memoria (BF16 de un 27B).
- La cuantizacion BFP4 degrada notablemente la calidad: KL medio 0,183 y top-1 87,80% en chat frente a 97,47% en BFP8. BFP4 puede ser insuficiente para tareas sensibles.
- Los resultados de exito en robotica (79,79%) son de simulacion con TP2 y configuracion del equipo; no establecen tasas de exito en robots fisicos ni en variantes cuantizadas.
- Se desconoce la lenguas soportadas y no hay garantia de rendimiento multilingue.
- Riesgo de alucinacion en generacion abierta, comun a modelos de 27B; en el caso de agentes encarnados se mitiga por el bucle de verificacion con el entorno.
- La licencia Apache 2.0 aplica a la redistribucion y al modelo base, pero el uso debe respetar condiciones del origen Qwen3.8-27B no documentadas aqui.
- Aviso legal: proyecto independiente, sin afiliacion ni respaldo de Tenstorrent Inc. Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- El repo tiene 48,9 GB, porque incluye ambas variantes bfp4 y bfp8; la descarga selectiva con `--include` es recomendable.
- La primera ejecucion compila kernels y es mas lenta.
- Dependencia de tension de stack ttnn 0.83.0 y kernels v0.4.0; cambios de version pueden romper compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/eta0-27b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- OpenETA code: https://github.com/OpenMOSS/OpenETA
- OpenETA project and demos: https://openmoss.ai/OpenETA/
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
