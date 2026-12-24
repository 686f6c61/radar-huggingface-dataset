# Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix

## Resumen

Speed-2-Decider-Pro-Tenstorrent-Tensix es una conversión cuantizada del modelo sKT-Ai-Labs/Speed-2-Decider-Pro, preparada por Xylolabs para ejecutarse sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila TT-Metal/TT-NN. El repositorio no contiene pesos en formato estándar de GPU, sino dos carpetas empaquetadas optimizadas para el formato de bloque flotante propietario de Tensix: BFP8 y BFP4 (con GPTQ en los expertos enrutados de esta última).

El modelo subyacente es un transformer de tipo mixto con arquitectura Mixture-of-Experts reinterpretada como `MixtralForCausalLM` (12 capas, 32 expertos, top-2) con embeddings BF16 sin atar. Está orientado a tareas de decisión tipificada (salidas estructuradas del tipo true/false o esquemas de flujo de trabajo) y generación de texto en inglés, no a razonamiento generalista de gran escala.

Es relevante porque demuestra una ruta concreta de despliegue de un modelo MoE cuantizado sobre silicio no-GPU, con métricas publicadas de fidelidad (KL media de 0,0073 en BFP8 y 0,0244 en BFP4 frente a BF16) y de rendimiento real (hasta 742 tok/s sostenidos en decode con una Blackhole p300c y 41 W). Para equipos que evalúan alternativas de inferencia energéticamente eficientes, ofrece datos verificables y un runner propio (`tensix-runner`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts, mapeado a `MixtralForCausalLM` (12 capas, 32 expertos, top-2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y expertos enrutados; router, normas y embeddings en BF16) y BFP4 (`bfloat4_b` con GPTQ en expertos enrutados, atencion en `bfloat8_b`, resto en BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base, producido por sKT-Ai-Labs, sigue un patron de mezcla de expertos con 12 capas y 32 expertos, seleccionando top-2 en cada token, y embeddings BF16 sin atar (`tie_word_embeddings = false`). Xylolabs remapea los pesos sin perdida al formato `MixtralForCausalLM`, lo que facilita la comparacion con la implementacion de referencia de `transformers` y permite medir fidelidad directamente contra la ejecucion en BF16. Tambien se incluye un fichero `calibration_params.json` asociado al proceso de cuantizacion.

La cuantizacion usa el formato de bloque flotante nativo de Tensix, no una rejilla entera: BFP8 aplica `bfloat8_b` a las proyecciones de atencion y expertos enrutados, manteniendo en BF16 el router, las normalizaciones y los embeddings. La variante BFP4 añade GPTQ en los expertos enrutados con `bfloat4_b`, mientras que la atencion permanece en `bfloat8_b`. La evaluacion de fidelidad se realizo sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano, y la concordancia de decisiones tipificadas sobre 20 prompts repartidos en cuatro esquemas de flujo de trabajo del proyecto original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Clasificacion y decision tipificada con salidas estructuradas (booleanos true/false, esquemas de flujo de trabajo), que segun el autor es el uso principal del modelo.
- Razonamiento de tipo "decider" dentro de pipelines: las cuatro esquemas de flujo descritas en la model card indican orientacion a decisiones encadenadas.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole, Blackhole) via TT-NN 0.83.0 y los kernels `tensix-kernels`.
- Cuantizacion con dos niveles de fidelidad seleccionables (BFP8 frente a BFP4) con metrica KL publicada.
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para inspeccion o comparacion con `transformers`.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling, funcionamiento agentico ni modo de razonamiento con etiquetas think.

## Casos de uso

- Triage de soporte con salida booleana: la model card muestra exactamente el patron de prompt "### User: Should we refund? Options: true/false ### Assistant:", de modo que el modelo puede usarse como clasificador de decisiones binarias en buzon de reclamaciones, con prompt fijo y salida controlada.
- Enrutado de flujos de trabajo: el autor evaluo concordancia de decision sobre cuatro esquemas de flujo, lo que encaja con un modelo que decide el siguiente paso de un pipeline empresarial (aprobar, escalar, rechazar) en lugar de generar texto libre.
- Despliegues energéticamente restringidos en borde: con 0,055 J/token en BFP8 y 40,5 W medidos en una Blackhole p300c, el modelo es adecuado para inferencia donde el presupuesto de potencia sea la restriccion principal, no la latencia.
- Evaluacion de silicio alternativo en I+D: el paquete incluye runner, kernels, metricas de PCC por capa (minimo 0,999962–0,999963) y comparativas greedy frente a `transformers`, lo que lo convierte en un banco de pruebas reproducible para investigar viabilidad de NPUs Tenstorrent.
- Prototipado offline con huella reducida: la variante BFP4 ocupa 0,906 GB empaquetada, adecuada para embedded o cajas de inferencia con almacenamiento limitado donde la deriva probabilistica (KL 0,0244) es aceptable.
- Clasificacion masiva en lote en ingles: con un contexto corto (no documentado) y un modelo de 12 capas MoE, el coste por token es pequeno; sirve para anotar grandes volumenes de textos con etiquetas booleanas o categoricas.
- Investigacion sobre cuantizacion de bloques flotantes: el repositorio isolado permite reproducir la relacion entre bits por bloque y fidelidad KL, util para comparar BFP8/BFP4 con esquemas como INT8 o NF4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos publicados son de fidelidad y rendimiento en hardware Tenstorrent.

| Metrica | BFP8 (`bfp8-packed/`) | BFP4 (`bfp4-packed/`) |
|---|---|---|
| Tamano empaquetado (GB) | 1,208 | 0,906 |
| KL media frente a BF16 | 0,0073 | 0,0244 |
| Concordancia de decision tipificada | 20/20 | 20/20 |
| Prefill pp512 (tok/s, 1 chip) | 8.345,09 | 8.554,41 |
| Decode tg128 (tok/s) | 662,56 | 667,32 |
| Decode d4096 (tok/s) | 579,51 | 560,48 |
| Decode sostenido (tok/s) | 736,76 | 742,06 |
| Potencia (W) | 40,5 | 41,4 |
| Energia (J/token) | 0,055 | 0,056 |
| Greedy-32 frente a `transformers` | 28+2/32, PCC minimo por capa 0,999962 | 32/32, PCC minimo por capa 0,999963 |

Condiciones de medida: Blackhole p300c con limite de placa de 180 W, batch 1, decode trazado simple, `tensix-runner` de 2026-12-20 con `tensix-kernels` de 2026-12-17 sobre TT-NN 0.83.0.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. No hay pesos para CUDA/ROCm ni para CPU en formato estandar.
- Memoria: no se publica VRAM equivalente; en disco el paquete es de 2,1 GB, de los cuales 1,208 GB son BFP8 y 0,906 GB BFP4 empaquetados.
- Medida de referencia publicada: 1 chip Blackhole p300c, placa limitada a 180 W, con throughputs de la tabla anterior.
- No cabe en GPU de consumo en sense estricto, porque el formato de pesos es especifico de Tensix; para desplegar en RTX 4090 o similar habria que desempacar a BF16 con `tensix-bfp-gptq` o buscar el modelo base en Hugging Face.
- Opciones de despliegue documentadas: `tensix-runner` (repositorio de Xylolabs) con `tensix-kernels` y TT-NN 0.83.0; desempacado a BF16 con `python -m tensix_bfp.packed unpack` para inspeccion o ejecucion en otro stack.
- Latencia y throughput: prefill de aproximadamente 8,3k–8,6k tok/s, decode de aproximadamente 660–740 tok/s a batch 1 en una sola Blackhole p300c.
- No se documentan cifras para Wormhole ni para configuraciones multi-chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica publicada | Licencia | Despliegue objetivo |
|---|---|---|---|---|---|
| Speed-2-Decider-Pro-Tenstorrent-Tensix (BFP8/BFP4) | 12 capas, 32 expertos, top-2 (total no disponible) | no disponible | KL 0,0073 / 0,0244; 742 tok/s sostenidos en 1 chip Blackhole | Apache 2.0 | NPUs Tenstorrent (TT-NN, `tensix-runner`) |
| sKT-Ai-Labs/Speed-2-Decider-Pro (modelo base) | igual que el cuantizado | no disponible | referencia BF16 frente a la que se mide la KL | Apache 2.0 | `transformers` (BF16) |
| Xylolabs/Speed-2-Decider-Pro Tenstorrent Wormhole (si existiese) | no disponible | no disponible | no disponible | no disponible | no disponible |
| MixtralForCausalLM de referencia (clase arquitectonica) | 12 capas, 32 expertos, top-2 | no disponible | no aplica (es la implementacion de referencia usada) | Apache 2.0 | GPU CPU con `transformers` |

No se documentan en la informacion disponible modelos directamente comparables publicados por el mismo autor con resultados de throughput o KL equivalentes. La comparativa natural es entre BFP8 y BFP4 dentro del propio repositorio y con el modelo base BF16.

## Limitaciones y advertencias

- Cobertura idiomatica: solo se declara ingles (`language: en`), pese a que parte de la evaluacion de KL se hizo sobre Wikipedia en coreano; no hay declaracion de soporte multilingue.
- Tarea acotada: el patron de prompt de la model card y las esquemas de decision sugieren un modelo especializado en decisiones tipificadas, no un modelo de razonamiento general; los benchmarks de MMLU, codigo o matematicas no estan publicados, por lo que no hay evidencia de rendimiento en esas areas.
- Longitud de contexto no documentada: no se puede asumir un contexto largo; las metricas de decode d4096 miden posiciones, no afirman que el contexto efectivo del modelo sea de 4096 tokens.
- Riesgo de alucinacion: los modelos cuantizados a 4 bits (BFP4) presentan una deriva probabilistica mayor (KL 0,0244 frente a 0,0073 en BFP8); para decisiones criticas conviene usar BFP8 o, si se requiere fidelidad exacta, el BF16 original.
- Dependencia de hardware especifico: la ejecucion eficiente requiere NPUs Tenstorrent y versiones concretas del stack (TT-NN 0.83.0, snapshots de `tensix-runner` y `tensix-kernels` fechados en diciembre de 2026); cualquier cambio de version puede alterar los resultados.
- Compatibilidad de prompts: la calidad depende de respetar el formato exacto de prompt ("### User: ... ### Assistant:") documentado en el repositorio; no hay funcionalidades de plantilla de chat publicadas.
- Repositorio muy reciente y con 0 descargas y 0 likes al momento de la consulta, por lo que el soporte de la comunidad es nulo y la validacion independiente no existe.
- Licencia Apache 2.0 compatible con uso comercial, con NOTICE de cambios obligatorio al distribuir; el autor declara que no esta afiliado a Tenstorrent y que las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La variante BFP4 usa GPTQ en los expertos enrutados: si el calibrado (`calibration_params.json`) no refleja tu dominio, la perdida de fidelidad puede ser mayor que la reportada sobre WikiText-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tenstorrent: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-tenstorrent-tensix/
- Benchmarks detallados del repositorio: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
