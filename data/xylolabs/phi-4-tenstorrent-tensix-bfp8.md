# Xylolabs/phi-4-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/phi-4-Tenstorrent-Tensix-BFP8` es una cuantizacion de `microsoft/phi-4` empaquetada en el formato de tiles de Tensix, el bloque de computo de los aceleradores Wormhole y Blackhole de Tenstorrent. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y su proposito es ejecutar el modelo sobre NPUs de Tenstorrent mediante el runtime `tensix-runner` y el stack `tt-metal`/`ttnn`/`tt-forge`, en lugar de sobre GPU convencionales.

El repositorio ofrece dos variantes dentro de la misma ficha: `bfp8-packed/` (16,544 GB), con atencion y MLP en `bfloat8_b` y el resto en bf16, y `bfp4-packed/` (11,563 GB), con gate y up del MLP en `bfloat4_b`, down del MLP en `bfloat8_b` y el resto en bf16. Ambas usan block floating point con el prefijo `bfloat8_b`/`bfloat4_b` propio de Tensix. El modelo base es un transformer denso de la familia Phi-4 de Microsoft, orientado a generacion de texto y razonamiento en ingles.

Su relevancia practica es acotada pero concreta: permite desplegar Phi-4 en hardware de Tenstorrent con una degradacion medible y pequena respecto a BF16 (KL medio de 0,00071 para BFP8 y 0,02224 para BFP4 sobre 16.280 posiciones de texto en ingles y coreano), y con cifras de rendimiento publicadas sobre Blackhole. No es un modelo nuevo ni un checkpoint entrenado, sino un artefacto de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base `microsoft/phi-4`), pesos empaquetados en tiles Tensix |
| Parametros totales | no disponible (el recuento de parametros del hub esta sin verificar y no debe inferirse del tamano de pesos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat8_b` (variante BFP8), `bfloat4_b` + `bfloat8_b` (variante BFP4), resto en bf16 |
| Idiomas soportados | en (ingles declarado; la evaluacion KL incluye tambien coreano) |
| Licencia | MIT, heredada del modelo base |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`, `bfp4-packed/`); safetensors tras desempaquetar a rejilla BF16 |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento de `microsoft/phi-4`, no un modelo entrenado desde cero. La arquitectura subyacente es la de Phi-4, un transformer denso de Microsoft orientado a razonamiento y generacion de texto; esta ficha no dispone de datos sobre numero de capas, dimensiones, tokens de entrenamiento ni proceso de alineacion (RLHF/DPO) del modelo base.

La innovacion tecnica esta en el empaquetado: los pesos se almacenan en el formato de tiles de Tensix y se cuantizan en block floating point, de modo que la atencion y el MLP usan `bfloat8_b` (BFP8) o `bfloat4_b`/`bfloat8_b` (BFP4) mientras el resto de tensores permanece en bf16. La model card reporta la fidelidad de la cuantizacion como divergencia KL media frente a BF16: 0,00071 para BFP8 y 0,02224 para BFP4, medidas sobre 16.280 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. Sobre dispositivo, 32 tokens generados con decodificacion greedy coinciden con `transformers` usando los mismos pesos (dentro de un paso de bfloat16) y las capas 0, 20 y 39 coinciden con PCC >= 0,99999.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante `transformers` o `tensix-runner`.
- Razonamiento y matematicas heredados de Phi-4 (no se publican evaluaciones especificas de estas capacidades en la informacion disponible).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole con el runtime `tensix-runner` (commit `e4361257` o posterior).
- Desempaquetado a rejilla BF16 en safetensors para su uso con `transformers` o `tt-transformers` mediante `tensix_bfp.packed unpack`.
- Decodificacion en traza (traced decode) soportada; la decodificacion con MTP no se usa en las mediciones publicadas.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de Phi-4 sobre aceleradores Tenstorrent: despliegue del modelo en Wormhole o Blackhole con `tensix-runner`, evitando GPU NVIDIA y aprovechando el empaquetado nativo en tiles Tensix.
- Servicio de generacion de texto en ingles con presupuesto de memoria ajustado: la variante BFP8 ocupa 16,544 GB y la BFP4 11,563 GB, lo que permite cargar el modelo en un chip Blackhole con una perdida de fidelidad medida (KL 0,00071 y 0,02224 respectivamente).
- Evaluacion de cuantizacion en hardware real: comparar BFP8 frente a BFP4 en tareas de texto plano y con plantilla de chat usando las cifras de KL publicadas como referencia de aceptabilidad.
- Integracion en pipelines de investigacion con `transformers`: desempaquetar `bfp8-packed/` a una rejilla BF16 en safetensors y cargar el modelo con la libreria estandar para reproducir resultados en CPU/GPU.
- Prototipado de aplicaciones de chat en ingles: usar la variante BFP8, que segun la model card mantiene la coincidencia con `transformers` en 32 tokens greedy dentro de un paso de bfloat16.
- Benchmarking de infraestructura: emplear las cifras de prefill (2.534 tok/s en pp512) y decode (18,9 tok/s en tg128, 17,7 tok/s a profundidad 4096) como linea base para medir el rendimiento de un chip Blackhole en un TT-QuietBox 2.
- Validacion de fidelidad por capas: comparar las activaciones de las capas 0, 20 y 39 frente a BF16 (PCC >= 0,99999) como test de regresion al actualizar el firmware o el stack TT-NN.

## Benchmarks y rendimiento

Divergencia KL media frente a BF16 (16.280 posiciones de ingles y coreano, texto plano y con plantilla de chat):

| Variante | Formato | Tamano (GB) | KL medio a BF16 |
|---|---|---:|---:|
| BFP4, packed | Atencion y MLP gate/up en `bfloat4_b`; MLP down en `bfloat8_b`; resto bf16 | 11,563 | 0,02224 |
| BFP8, packed | Atencion y MLP en `bfloat8_b`; resto bf16 | 16,544 | 0,00071 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion plana sin MTP, decodificacion en traza, relojes de fabrica, media de 3 ejecuciones con `tensix-runner` `5fd3503` sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0):

| Variante | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP8, packed | 2.534 | 202,1 | 18,9 | 17,7 | 74,9 |

No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones de rendimiento corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2).
- Tamano en disco de los pesos empaquetados: 16,544 GB (BFP8) y 11,563 GB (BFP4); el repositorio completo ocupa 26,0 GB.
- VRAM estimada para inferencia en GPU: no disponible. El artefacto esta empaquetado en tiles Tensix y no esta pensado para carga directa en GPU; para `transformers` hay que desempaquetar a BF16, lo que aumenta el espacio necesario respecto a los pesos cuantizados.
- GPU recomendadas: no aplica; no se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible (requiere desempaquetado previo a BF16).
- Opciones de despliegue: `tensix-runner` (`e4361257` o posterior) sobre TT-NN 0.83.0; `transformers` o `tt-transformers` tras desempaquetar con `tensix_bfp.packed unpack`.
- Latencia y throughput: prefill 2.534 tok/s (pp512), primer token 202,1 ms con prompt de 512 tokens, decode 18,9 tok/s (tg128) y 17,7 tok/s a profundidad 4096, con 74,9 W de consumo en decode, para la variante BFP8 en Blackhole.
- No se publican cifras de rendimiento para la variante BFP4 ni para Wormhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs phi-4 Tensix BFP8 | no disponible | no disponible | Tiles Tensix BFP8, Wormhole/Blackhole | MIT | Hugging Face, 108 descargas |
| Xylolabs phi-4 Tensix BFP4 | no disponible | no disponible | Tiles Tensix BFP4, Wormhole/Blackhole | MIT | Incluido en el mismo repositorio |
| `microsoft/phi-4` (base) | no disponible | no disponible | Safetensors BF16, GPU/CPU | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion y empaquetado, no un modelo nuevo: hereda todas las limitaciones de `microsoft/phi-4`, incluido el riesgo de alucinacion propio de los modelos de lenguaje.
- La evaluacion de fidelidad se limita a divergencia KL sobre 16.280 posiciones de ingles y coreano; no hay evaluaciones de tareas (razonamiento, codigo, matematicas) que confirmen el impacto de la cuantizacion en uso real.
- La variante BFP4 tiene un KL medio 31 veces mayor que BFP8 (0,02224 frente a 0,00071); para produccion conviene validar la tolerancia a esa degradacion.
- El modelo declara unicamente ingles como idioma soportado, aunque la evaluacion KL incluya coreano.
- Los pesos estan empaquetados en tiles Tensix y requieren `tensix-runner` o un desempaquetado previo a BF16; no son cargables directamente en `transformers` ni en runtimes de GPU.
- Las cifras de rendimiento corresponden a un unico chip Blackhole de una placa p300c con relojes de fabrica y decodificacion sin MTP; no se garantizan en otras configuraciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT heredada del modelo base; las modificaciones se documentan en el fichero `NOTICE`. No se identifican restricciones adicionales para uso comercial.
- El recuento de parametros del hub esta sin verificar y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Commit de referencia de tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Benchmarks completos: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
