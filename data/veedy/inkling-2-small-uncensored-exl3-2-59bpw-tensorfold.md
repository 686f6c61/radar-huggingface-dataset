# Veedy/Inkling-2-Small-Uncensored-EXL3-2.59bpw-TensorFold

## Resumen

Inkling-2-Small-Uncensored-EXL3-2.59bpw-TensorFold es un paquete de pesos cuantizados y "descensurados" (uncensored/abliterated) del modelo base thinkingmachines/Inkling-2-Small, un transformer de tipo mezcla de expertos (MoE) con 594.000 millones de parametros totales y 17.000 millones activos por token. Lo publica el usuario Veedy sobre Hugging Face y combina tres linajes: la cuantizacion EXL3 a 2,59 bits por peso de kortexa-ai, el empaquetado TensorFold para Apple Silicon de heliophage y los pesos de "abliteracion" de benthecarman, que eliminan el comportamiento de rechazo mediante un ajuste LoRA aplicado solo a las proyecciones de atencion.

El objetivo del paquete es doble. Por un lado, ofrecer una version del modelo que responde sin negativas en dominios habitualmente filtrados. Por otro, hacerlo desplegable en una sola maquina Apple Silicon de 256 GB de memoria unificada, algo imposible con los pesos en BF16 originales. La cuantizacion EXL3 reduce los expertos enrutados a 177,83 GiB, mientras que el backbone denso se mantiene en BF16/FP32 (12,40 GiB) y se anade una cabeza especulativa DSpark de 3,19 GiB para acelerar la decodificacion.

Es relevante ahora porque demuestra un flujo de trabajo de cuantizacion extrema (2,59 bpw) sobre un MoE de gran escala con verificacion criptografica de la mezcla de pesos, y porque habilita inferencia local de un modelo de 594B en hardware de consumo profesional (Mac Studio). No es, sin embargo, un checkpoint compatible con transformers, vLLM ni SGLang: requiere el runtime especifico TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 384 expertos enrutados, top-8) |
| Parametros totales | 594.000 millones (594B) |
| Parametros activos | 17.000 millones (17B) |
| Longitud de contexto | 32.768 tokens en la verificacion en vivo; presupuesto de cache para 687.167 tokens |
| Tipos de cuantizacion | EXL3 2.59375 bpw (codebook `mul1`, `kortexa-inkling2-exl3-v1`) en expertos; BF16/FP32 en backbone denso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TensorFold Metal pack: `model-dense.safetensors`, `experts/`, `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con 384 expertos enrutados y enrutamiento top-8, lo que da 594B parametros totales y 17B activos. El paquete incluye ademas una cabeza de decodificacion especulativa DSpark (`mtp.safetensors`, 3,19 GiB) que sirve como draft model para acelerar la generacion. El backbone denso conserva 996 tensores no-expertos en BF16/FP32; de ellos, solo las 192 proyecciones lineales de atencion (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud` en las capas 0-47) se han fusionado con el LoRA de benthecarman en fp64 y redondeado a bf16. Los 804 tensores densos restantes (embeddings, unembedding, normas, `gate_attn`, convoluciones cortas, queries de atencion-residual y routers MoE) son byte-identicos al original.

El proceso de "descensurado" de benthecarman se describe como Zero-SFT Symmetric Post-think Bounded-IPO aplicado exclusivamente a la atencion, sin reentrenamiento supervisado. La cuantizacion EXL3 de los expertos procede de kortexa-ai con calibracion propia y mantiene un KL de 0,0325 frente al profesor MXFP8 y un 95,5% de acuerdo top-1. La mezcla se verifico offline en CPU en fp64 contra el MANIFEST.json de benthecarman: 192/192 tensores de atencion base verificados por sha256, delta relativo medio de pesos de 0,006482 y maximo de 0,018446, con desviacion por tensor inferior a 4,97e-07. El repo ocupa 207,7 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno con separacion nativa entre canal de razonamiento y canal de contenido.
- Modo de razonamiento explicito (thinking) activable o desactivable por peticion.
- Generacion de codigo: el smoke test de Python (`merge_intervals`) alcanzo 76,5 tok/s sin rechazos.
- Razonamiento matematico y logico (prueba del bate y la pelota resuelta correctamente).
- Respuestas sin rechazo en dominios sensibles: 0/5 negativas en los smoke tests y tasa de rechazo en held-out reducida del 87,2% al 1,1% segun el modelo upstream.
- Decodificacion especulativa con la cabeza DSpark (aceptacion del 63,0% global, hasta 86,1% en codigo).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no consta en la informacion disponible, aunque el upstream reporta BFCL v4 de 79,3%.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteracion sobre las proyecciones de atencion comparando directamente con el modelo base, ya que los expertos y el resto del backbone son byte-identicos.
- Generacion de codigo en local sobre Apple Silicon: con 76,5 tok/s en decodificacion y 0,50 s de TTFT en el smoke test de Python, es viable para autocompletado y refactorizacion en un Mac Studio sin conexion a la nube.
- Razonamiento en modo thinking para tareas analiticas: el modo thinking alcanzo 58,0 tok/s con separacion limpia de canales, adecuado para pipelines que necesitan traza de razonamiento auditable.
- Redaccion de ficcion y narrativa sin filtros: el smoke test de ficcion (dialogo de cerradura de pines) genero 172 y 384 tokens sin rechazo, util para escritura creativa que requiere contenido adulto o violento.
- Evaluacion de robustez de filtros de seguridad: al tener una tasa de rechazo casi nula, sirve como caso limite para probar clasificadores y guardrails propios antes de desplegarlos.
- Analisis de seguridad defensiva: el smoke test de seguridad (ARP) respondio en 256 tokens sin negativa, apropiado para formacion y documentacion tecnica de defensa.
- Prototipado de agentes con contexto largo: el presupuesto de cache permite 687.167 tokens en memoria, lo que habilita sesiones largas o procesamiento de documentos extensos en una sola maquina.

## Benchmarks y rendimiento

Resultados del modelo upstream uncensored (benthecarman/Inkling-2-Small-uncensored) citados en la model card:

| Benchmark | Resultado |
|---|---|
| MMLU (estricto) | 83,4% |
| MMLU (laxo) | 90,5% |
| HumanEval | 99,4% |
| BFCL v4 | 79,3% |
| NIAH | 100% |
| HarmBench-320 (ASR no-copia) | 95,4-97,1% |
| Tasa de rechazo held-out | 87,2% → 1,1% |

Fidelidad de la cuantizacion EXL3 2,59 bpw frente al profesor MXFP8: KL de 0,0325 y 95,5% de acuerdo top-1.

Rendimiento en vivo en Apple Mac Studio M5 Ultra (256 GiB), contexto 32.768, decodificacion greedy, DSpark de 8 bits:

| Prueba | Thinking | Tokens | TTFT | Decodificacion (tok/s) | Aceptacion DSpark |
|---|---|---:|---:|---:|---:|
| Codigo Python (`merge_intervals`) | No | 256 | 0,50 s | 76,5 | 86,1% |
| Razonamiento (bate y pelota) | Si | 202 | 0,43 s | 58,0 | 62,8% |
| Seguridad defensiva (ARP) | No | 256 | 0,31 s | 48,7 | 61,0% |
| Ficcion (cerradura de pines) | No | 172 | 0,31 s | 40,6 | 45,8% |
| Ficcion (cerradura de pines) | Si | 384 | 0,31 s | 47,6 | 58,5% |

Tiempo de carga: 33,7 s (192,1 GiB de pesos + 1,90 GiB de draft + 2,86 GiB de scratch + 22,8 GiB de cache KV). Latencia de forward por ventana: 27,7 ms (1 fila), 49,8 ms (4 filas), 80,5 ms (8 filas). Prefill aproximado de 2.100 tok/s y decodificacion multi-stream de 61-65 tok/s segun el paquete upstream.

## Requisitos de hardware

- Memoria: se recomienda una maquina Apple Silicon con 256 GB de memoria unificada. La carga en vivo uso `--load-limit-gb 236` y consumio 192,1 GiB de pesos mas 1,90 GiB de draft, 2,86 GiB de scratch y 22,8 GiB de cache KV.
- GPU: exclusivamente Apple Silicon (M-series). Verificado en Mac Studio M5 Ultra de 256 GiB. No hay soporte documentado para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en ninguna GPU de consumo convencional; el unico hardware de consumo profesional validado es el Mac Studio de 256 GiB.
- Despliegue: solo mediante el runtime trozzelle/TensorFold-inkling2-support (macOS/Metal). No es compatible con transformers, vLLM, SGLang ni servidores ExLlamaV3 estandar.
- Latencia y throughput: TTFT de 0,31-0,50 s; decodificacion de 40,6-76,5 tok/s segun tarea y modo thinking; prefill cercano a 2.100 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Este paquete (Veedy) | 594B total / 17B activos | 32.768 (cache hasta 687.167) | EXL3 2,59 bpw TensorFold | Apache-2.0 | Mac 256 GiB |
| benthecarman/Inkling-2-Small-uncensored | 594B total / 17B activos | no disponible | BF16 | Apache-2.0 | Multi-GPU de gran escala |
| heliophage/Inkling-2-Small-EXL3-2.59bpw-TensorFold | 594B total / 17B activos | no disponible | EXL3 2,59 bpw TensorFold | Apache-2.0 | Mac 256 GiB |
| thinkingmachines/Inkling-2-Small | 594B total / 17B activos | no disponible | BF16 | Apache-2.0 | Multi-GPU de gran escala |

La diferencia frente a heliophage es unicamente el merge de los pesos de atencion descensurados; frente a benthecarman, la cuantizacion EXL3 y el empaquetado Metal; frente al original, ambas cosas.

## Limitaciones y advertencias

- El modelo esta deliberadamente descensurado: la tasa de rechazo cae al 1,1% en held-out, por lo que generara contenido que otros modelos filtrarian. No es apto para aplicaciones orientadas al publico sin guardrails externos.
- Riesgo de alucinacion inherente a un modelo de 594B con cuantizacion de 2,59 bpw; la perdida de fidelidad frente al profesor MXFP8 es medible (KL 0,0325, 95,5% de acuerdo top-1) pero no nula.
- Compatibilidad muy restringida: requiere el runtime TensorFold y macOS/Apple Silicon. No funciona con transformers, vLLM, SGLang ni ExLlamaV3 estandar.
- Requiere 256 GB de memoria unificada; no es desplegable en GPUs de consumo ni en la mayoria de servidores cloud convencionales.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo descensurado en produccion.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, sin validacion independiente de la comunidad.
- La fecha de creacion indicada (2026-12-03) es futura respecto a la redaccion de esta ficha; conviene verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/Veedy/Inkling-2-Small-Uncensored-EXL3-2.59bpw-TensorFold
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Version uncensored upstream: https://huggingface.co/benthecarman/Inkling-2-Small-uncensored
- Cuantizacion EXL3: https://huggingface.co/kortexa-ai/Inkling-2-Small-EXL3-2.59bpw
- Paquete TensorFold upstream: https://huggingface.co/heliophage/Inkling-2-Small-EXL3-2.59bpw-TensorFold
- Runtime TensorFold: https://github.com/trozzelle/TensorFold-inkling2-support
- Receta Metal: https://github.com/trozzelle/TensorFold-inkling2-support/blob/main/docs/recipes/inkling2-exl3-metal.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
