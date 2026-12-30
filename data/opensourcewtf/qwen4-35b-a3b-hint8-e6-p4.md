# OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4

## Resumen
Qwen4-35B-A3B-HINT8-E6-P4 es una cuantizacion HINT del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parametros totales y 3.000 millones activos) publicada por el usuario OpensourceWTF. La innovacion del paquete reside en el esquema de cuantizacion "HINT", disenado para Apple Silicon con Metal 4 (NAX) y para el runtime Quicksilver (`qpk` / `qsrv` / `qwen4`): el tronco (atencion, GDN, expertos compartidos y `lm_head`) se almacena en `HINT8` (8,125 bits por peso) y los expertos enrutados en `HINT6` (6,625 bits por peso), con una tabla n-gram PLE auxiliar `HINT4` de 11,33 GiB servida desde SSD.

El enfoque trata `int8` con rotacion de Hadamard en bloques de 256 pesos como sustrato de computo universal, de modo que anchos sub-8 bits se decodifican en linea a `int8` y se ejecutan con MMA nativo `int8 x int8` en las tensor cores de Metal 4. El resultado ocupa 29,67 GiB en disco (31,86 GB, 23 archivos `.safetensors`), lo que lo hace desplegable en memorias unificadas de estaciones Apple de gama alta con streaming directo de expertos desde SSD.

Este paquete es el miembro de mayor calidad de la familia HINT8 del mismo autor: segun la model card, reduce la KLD un 57,0 % en `sel-rp`, un 58,7 % en `sel-code` y un 51,1 % en `wikitext-2` frente a la referencia `oQ4e`, y desciende entre un 27 % y un 36 % respecto a `HINT8-E4-P4`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tipo `qwen4_moe`) con atencion, capas GDN y expertos enrutados + compartidos; inferida del `base_model` Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (segun el identificador `Qwen4-35B-A3B`; alcance del recuento no verificado) |
| Parametros activos | 3B (segun el identificador `Qwen4-35B-A3B`) |
| Longitud de contexto | no disponible (la evaluacion del autor uso ventanas de 8.192 tokens) |
| Tipos de cuantizacion | HINT: tronco `HINT8` (`I8-H256-B256F`, 8,125 bpw), expertos enrutados `HINT6` (`L6G16M8-H256-B256F-V2`, 6,625 bpw), tabla PLE `HINT4` (11,33 GiB en disco) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (23 archivos, 29,67 GiB / 31,86 GB) + tabla n-gram PLE auxiliar `NGRAM-HINT4` (11,33 GiB / 12,16 GB), total combinado 41,00 GiB |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con expertos enrutados y compartidos, junto con capas GDN (mecanismo de atencion/convolucion lineal recurrente) integradas en la pila. La model card de este paquete no describe los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO); toda esa informacion queda fuera de la fuente disponible.

La contribucion tecnica es el esquema HINT. En lugar de descomprimir pesos a `fp16`/`bf16` antes de la matriz multiplicacion, HINT decodifica anchos de 2 a 6 bits a `int8` dentro del bucle interno, apoyandose en tres mecanismos: rotacion de Hadamard de 256 puntos por bloque para convertir canales atipicos en bloques casi gaussianos con una unica escala `f32` por bloque; sintesis de niveles gaussianos `int8` mediante aritmetica de bits IEEE-754 `half` (sin tabla LUT en memoria compartida, evitando conflictos de banco); y verificacion bit-exacta con paridad FMA `f64`-frente a `f32` de 0 ULP. Los expertos enrutados se empaquetan con el eje de experto `E` en la dimension 0, en paginas alineadas de 16 KiB / 4 KiB / 768 KiB / 64 KiB / 16 KiB / 1.536 KiB / 128 KiB / 32 KiB segun proyeccion, de forma que la carga desde SSD no requiere transposicion. El proceso de cuantizacion emplea GPTQ + LDLQ + CD.

## Capacidades
- Generacion de texto autoregresiva sobre el modelo base Qwen4-35B-A3B (razonamiento, codigo y matematicas segun las capacidades del base, no documentadas en esta ficha).
- Capacidad MoE: activacion de 3.000 millones de parametros por token sobre 35.000 millones totales.
- Decodificacion especulativa: la model card menciona un drafter `DFlash2` en el plan de memoria de Quicksilver (`qwen4`), con hit rate pendiente de medir.
- Streaming de expertos desde SSD con paginacion alineada, sin transposicion en carga.
- Soporte nativo de `int8 x int8` MMA en Tensor Cores de Apple Silicon Metal 4 (NAX).
- Tabla n-gram PLE externa `HINT4` como memoria auxiliar en disco.
- Tool calling, function calling, capacidades de agente, capacidades multilingues, vision, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia local en estaciones Apple Silicon con memoria unificada: el paquete ocupa 29,67 GiB (41,00 GiB con la tabla PLE) y el plan de memoria de Quicksilver esta pensado para un unico request concurrente en Apple M5; encaja en equipos con 64 GB o mas de memoria unificada.
- Servidor de streaming de expertos desde SSD: los expertos enrutados en paginas alineadas permiten cargar desde disco solo los expertos activados por token, aprovechando el ancho de banda NVMe y evitando mantener todo el modelo residente.
- Evaluacion de calidad de cuantizaciones: el propio autor usa la familia HINT para medir KLD de forma bit-exacta contra logits de referencia `oMLX 0.8.5`, de modo que este paquete sirve como referencia de calidad `HINT8-E6` para comparar packs de menor ancho.
- Prototipado de asistentes de codigo y chat en desarrollo local sin GPU dedicada: el modelo mantiene 94,21 % de top-1 en `sel-rp` y 96,54 % en `sel-code` frente a la referencia, con un coste de memoria inferior a 32 GB.
- Laboratorios de investigacion que necesitan un MoE sub-8 bits reproducible: la paridad FMA `f64`/`f32` de 0 ULP permite auditar el kernel de decodificacion de forma determinista.
- Pipelines de `oMLX` 0.8.5 (referencia usada por el autor): el pack esta disenado para el runtime `qsrv` + `qwen4` de Quicksilver, de modo que puede servir como checkpoint en flujos de evaluacion y `serving` de Qwen4.
- Escenarios de privacidad y datos locales: la ejecucion sobre Metal sin nube permite procesar texto sensible en equipos propios con cuantizacion de 8 bits en el tronco.

## Benchmarks y rendimiento
La model card publica unicamente evaluaciones de KLD con 3 corpus (36 ventanas x 8.192 de contexto = 294.876 posiciones puntuadas, metodo `yaqa`, con tabla PLE `HINT4`). Las referencias son logits `f32` de `oMLX 0.8.5` para `sel-rp` y `sel-code`, y `bf16` para `wikitext-2`.

| Pack | Trunk / routed bpw | `sel-rp` KLD (top-1) | `sel-code` KLD (top-1) | `wikitext-2` KLD (top-1) |
|---|---:|---:|---:|---:|
| HINT8-E6-P4 (este) | 8,125 / 6,625 | 0,019731 (94,21 %) | 0,026003 (96,54 %) | 0,025637 (93,57 %) |
| HINT8-E5-P4 | 8,125 / 5,625 | 0,021908 (94,00 %) | 0,029013 (96,35 %) | 0,027432 (93,41 %) |
| HINT8-E4-P4 | 8,125 / 4,625 | 0,029105 (93,09 %) | 0,040650 (95,73 %) | 0,035070 (92,60 %) |
| HINT6-E4-P4 | 6,625 / 4,625 | 0,029752 (93,01 %) | 0,041537 (95,67 %) | 0,035867 (92,53 %) |
| HINT5-E3-P4 | 5,625 / 3,625 | 0,059360 (90,38 %) | 0,087456 (93,78 %) | 0,068421 (89,72 %) |
| HINT4-E2-P4 | 4,625 / 2,750 | 0,140332 (85,28 %) | 0,188073 (90,76 %) | 0,161626 (84,21 %) |
| HINT4L (SMEM LUT) | 8,125 / 4,375 | 0,033528 (92,70 %) | 0,047800 (95,37 %) | 0,040220 (92,15 %) |
| oQ4e (referencia) | ~4,5 | 0,045916 (91,31 %) | 0,063035 (94,66 %) | 0,052450 (90,82 %) |

Rendimiento extremo a extremo (`qsrv` + `qwen4`): pendiente de medicion segun el autor; todas las celdas de prefill tok/s, decode tok/s, TTFT, wall time, hit rate de decodificacion especulativa y pico de memoria aparecen como `Pending` para Apple M5 Ultra. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM / memoria unificada estimada: 29,67 GiB para el pack de pesos (31,86 GB en 23 safetensors) mas 11,33 GiB de la tabla PLE, es decir, 41,00 GiB combinados en disco; el plan de memoria de Quicksilver suma KV, estado GDN, estado de reutilizacion de prompt y drafter `DFlash2`, por lo que se requiere una estacion Apple con 64 GB de memoria unificada o mas.
- GPU recomendadas: Apple M5 Ultra segun las pruebas previstas por el autor; cualquier chip Apple Silicon con Metal 4 (NAX) y memoria unificada suficiente.
- Viabilidad en GPU consumer: no; los kernels objetivo son de Metal 4 en Apple Silicon, y no hay soporte documentado para CUDA ni para GPUs de escritorio.
- Opciones de despliegue: Quicksilver (`qpk` / `qsrv` / `qwen4`); tambien `oMLX 0.8.5` empleado como runtime de referencia en las evaluaciones del autor.
- Latencia y throughput: pendientes de medicion en la model card; las cifras de prefill, decode y TTFT estan marcadas como `Pending`.

## Comparativa con modelos similares

| Pack | Trunk / routed bpw | Tamaño en disco | `sel-rp` KLD | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| HINT8-E6-P4 (este) | 8,125 / 6,625 | 29,67 GiB + 11,33 GiB PLE | 0,019731 | Apache 2.0 | Hugging Face |
| HINT8-E5-P4 | 8,125 / 5,625 | no disponible | 0,021908 | Apache 2.0 (base) | Hugging Face |
| HINT8-E4-P4 | 8,125 / 4,625 | no disponible | 0,029105 | Apache 2.0 (base) | Hugging Face |
| HINT6-E4-P4 | 6,625 / 4,625 | no disponible | 0,029752 | Apache 2.0 (base) | Hugging Face |
| oQ4e (referencia) | ~4,5 | no disponible | 0,045916 | no disponible | no disponible |

La familia HINT8 del mismo autor ofrece la mejor calidad por bit frente a `HINT6-E4` y `HINT4-E2`: este paquete reduce la KLD entre un 27 % y un 36 % respecto a `HINT8-E4-P4` a cambio de 1,5 bpw adicionales en los expertos enrutados. Alternativas de cuantizacion para Qwen4-35B-A3B: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo solo tiene kernels documentados para Apple Silicon con Metal 4 (NAX) y Quicksilver; no hay soporte indicado para CUDA, ROCm ni llama.cpp/Ollama.
- Los rendimientos de inferencia extremo a extremo no se han medido: la model card marca todas las celdas de `qsrv`+`qwen4` como `Pending`; no es posible estimar latencia o throughput reales.
- La calidad se ha medido solo con KLD sobre tres corpus (`sel-rp`, `sel-code`, `wikitext-2`); no hay evaluaciones estandar de razonamiento, codigo o matematicas que permitan confirmar la degradacion en tareas agente.
- La tabla PLE `HINT4` es un checkpoint separado y comparte nombre de repositorio (`OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4`); su ausencia cambia el resultado de calidad.
- Los datos de entrenamiento del modelo base y su composicion no se documentan en esta ficha; cualquier sesgo o tasa de alucinacion heredada del base no se ha caracterizado aqui.
- La cuantizacion HINT6 en expertos enrutados no esta soportada por los kernels `HINT6` que aun no se han publicado en `quicksilver-ai/qwen4`; el autor indico que las mediciones de rendimiento estan pendientes de su lanzamiento.
- El recuento de parametros de Hugging Face no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir del identificador `35B-A3B`.
- Licencia Apache 2.0: uso comercial permitido, siempre que se cumplan las condiciones de atribucion y aviso de licencia del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE `NGRAM-HINT4`: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Pack hermano `HINT8-E5-P4`: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
- Pack hermano `HINT8-E4-P4`: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Repositorio del runtime `quicksilver-ai/qwen4`: no disponible (la model card lo menciona sin URL directa)
