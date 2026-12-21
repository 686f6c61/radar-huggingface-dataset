# Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-8B-Tenstorrent-Tensix-BFP4 es una exportacion cuantizada en block-floating-point del modelo Qwen/Qwen3-8B, empaquetada en tiles para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). La publica Xylolabs, un proyecto comunitario independiente sin afiliacion con Tenstorrent Inc., y su proposito es ofrecer una version del modelo lista para ejecutarse sobre NPUs Tensix mediante el runtime `tensix-runner`, en lugar de sobre GPU convencionales.

El modelo base Qwen3-8B es un transformer denso causal de 8.2B parametros (6.95B no-embedding), 36 capas, atencion GQA con 32 cabezas Q y 8 KV, y 32.768 tokens de contexto nativo ampliables a 131.072 con YaRN. La exportacion conserva esa arquitectura, pero reorganiza los pesos en formato tile y aplica cuantizacion BFP (bfloat4_b en MLP y bfloat8_b en atencion para la carpeta `bfp4-packed`, o bfloat8_b en ambas para `bfp8-packed`).

Es relevante porque permite desplegar un modelo de razonamiento de 8B en hardware de bajo consumo (80-240 W segun configuracion de chips) con una degradacion medida de KL de 0.0342 (bfp4) y 0.0010 (bfp8) frente al modelo en bf16, y con paridad greedy 32/32 verificada en configuraciones de 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA (32 Q / 8 KV), 36 capas |
| Parametros totales | 8.2B (6.95B no-embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (MLP) + `bfloat8_b` (atencion) en `bfp4-packed`; `bfloat8_b` en atencion y MLP en `bfp8-packed`; resto en bf16 |
| Idiomas soportados | No disponible en la ficha (el modelo base Qwen3 declara soporte de 100+ idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a bf16 para Transformers |
| Tamano del repo | 14.5 GB (`bfp4-packed`: 7.164 GB; `bfp8-packed`: 9.881 GB) |
| Libreria | transformers (para el modelo base); `tensix-runner` para ejecucion en Tensix |
| Modelo base | Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso con 36 capas, normalizacion y atencion con grouped-query attention (32 cabezas de query, 8 de key/value), entrenado en dos fases (pretraining y post-training). El modelo base incorpora un modo de razonamiento conmutables (thinking y non-thinking) dentro del mismo modelo, con etiquetas think en la plantilla de chat, y fue entrenado con datos multilingues que cubren mas de 100 idiomas y dialectos.

La contribucion especifica de esta ficha es la cuantizacion y el empaquetado. Xylolabs aplica block-floating-point (BFP) sobre bloques/tiles Tensix: en `bfp4-packed`, las capas MLP usan `bfloat4_b`, la atencion usa `bfloat8_b` y el resto de tensores permanece en bf16; en `bfp8-packed`, atencion y MLP usan `bfloat8_b` y el resto bf16. Los pesos se almacenan en formato tile compatible con `tt-metal`/`ttnn` y `tt-forge`, y se ejecutan con `tensix-runner` (version `e4361257` o posterior). La fidelidad se evalua con divergencia KL sobre 16.240 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano): 0.0342 para bfp4 y 0.0010 para bfp8. No se detalla en la informacion disponible el proceso de calibracion ni el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto en modo causal, con soporte de modo thinking y non-thinking conmutables en el modelo base.
- Razonamiento logico, matematicas y generacion de codigo (capacidades heredadas de Qwen3-8B).
- Soporte de tool calling / function calling en ambos modos (thinking y non-thinking), segun la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso, con integracion de herramientas externas.
- Multilingue: el modelo base declara soporte de 100+ idiomas y dialectos, con instrucciones y traduccion; la ficha de la exportacion no restringe idiomas.
- Contexto largo: 32.768 tokens nativos y hasta 131.072 con YaRN.
- Ejecucion en NPUs Tenstorrent Tensix (Blackhole p300c verificado) con paralelismo tensor (TP2 y TP4).
- Desempaquetado a bf16 para su uso con Transformers fuera de Tensix.

## Casos de uso

- Inferencia de bajo consumo en edge o servidor compacto: con `bfp4-packed` en un solo chip Blackhole p300c el modelo consume 80,8 W a 68,86 tok/s en generacion, lo que permite desplegar un 8B de razonamiento en entornos con limite termico o electrico estricto (TT-QuietBox 2, 180 W TDP).
- Atencion al cliente multi-turno: el contexto nativo de 32.768 tokens (131.072 con YaRN) permite mantener historiales largos de conversacion y documentos de referencia sin truncar, con la ventaja de que el modo non-thinking reduce latencia en dialogos rutinarios.
- Generacion de codigo asistida en pipelines internos: el soporte de tool calling y el modo thinking permiten integrar el modelo en flujos de revision de codigo o generacion de tests, ejecutandose sobre NPU Tensix cuando no hay GPU disponible.
- Razonamiento matematico y analisis de datos: el modo thinking del modelo base esta orientado a problemas de logica y matematicas; con 131.072 tokens de contexto se pueden procesar enunciados y tablas extensas.
- Agentes autonomos con herramientas: la combinacion de function calling, razonamiento multi-paso y contexto largo permite construir agentes que consultan APIs o bases de datos en varios pasos.
- Evaluacion de hardware Tensix y benchmarking de cuantizacion: el repo incluye mediciones reproducibles (pp512, tg128 con distintas profundidades, energia por token) utiles para comparar configuraciones TP1/TP2/TP4 y precisiones bfp4/bfp8.
- Prototipado de modelos cuantizados en BFP: el flujo `tensix-bfp-gptq` permite desempaquetar a bf16 y validar fidelidad (KL) antes de desplegar en produccion.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Fidelidad frente al modelo en bf16:

| Carpeta | Precision | Tamano (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 7,164 | 0,0342 |
| `bfp8-packed/` | Atencion y MLP bfloat8_b; resto bf16 | 9,881 | 0,0010 |

La KL se calcula sobre 16.240 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano). Se verifico paridad greedy 32/32 en 1 chip, TP2 y `bfp8-packed` TP4. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta exportacion.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c verificado; la model card menciona Blackhole y Wormhole como marcas de Tenstorrent). No esta pensado para GPU convencional en su formato empaquetado.
- Memoria: `bfp4-packed` ocupa 7,164 GB y `bfp8-packed` 9,881 GB en disco; el repo completo son 14,5 GB. La VRAM/NPU necesaria para inferencia no se detalla en la informacion disponible.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en Blackhole p300c; la potencia medida va de 80,8 W (1 chip bfp4) a 239,1 W (4 chips bfp8).
- Consumo y energia: 1,109 J/tok en bfp4 1 chip y 2,343 J/tok en bfp8 TP4.
- Opciones de despliegue: `tensix-runner` (requerido, commit `e4361257` o posterior) sobre `tt-metal`/`ttnn` y `tt-forge`; para Transformers hay que desempaquetar a bf16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato empaquetado.
- Latencia y throughput: ver tabla de benchmarks (hasta 109,79 tok/s en tg128 d0 con bfp4 TP2 y 3.864 tok/s de prefill en bfp4 1 chip).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Tenstorrent-Tensix-BFP4 | 8,2B (6,95B no-embedding) | 32.768 (131.072 con YaRN) | Tiles BFP para Tensix; 7,164 GB (bfp4) / 9,881 GB (bfp8) | Apache 2.0 | Exportacion cuantizada; requiere `tensix-runner` |
| Qwen/Qwen3-8B (original) | 8,2B | 32.768 (131.072 con YaRN) | safetensors bf16; GPU/CPU via Transformers | Apache 2.0 | Modelo base de referencia, sin cuantizar |
| Exportaciones GGUF de Qwen3-8B (p. ej. Q4_K_M, Q8_0) | 8,2B | 32.768 (131.072 con YaRN) | GGUF; llama.cpp/Ollama | Apache 2.0 (heredada) | No disponibles en la informacion proporcionada; mencionadas como categoria |

No se dispone en la informacion proporcionada de comparativas con otras exportaciones cuantizadas para Tensix ni con modelos de otros fabricantes de NPU.

## Limitaciones y advertencias

- Dependencia de hardware y software especificos: solo se ejecuta en Tensix con `tensix-runner` (commit `e4361257` o posterior); no es un checkpoint utilizable directamente en GPU sin desempaquetar a bf16.
- Degradacion de calidad por cuantizacion: KL media de 0,0342 en `bfp4-packed` frente a 0,0010 en `bfp8-packed`; para tareas sensibles a precision conviene usar bfp8 o bf16.
- Rendimiento no monotono con TP: en `bfp4-packed`, TP4 (86,46 tok/s en tg128 d0) rinde menos que TP2 (109,79 tok/s), con mayor consumo (207,8 W frente a 147,9 W); hay que elegir configuracion segun objetivo de latencia o energia.
- Escalado de potencia: TP4 en bfp8 alcanza 239,1 W, por encima del TDP de 180 W declarado para el TT-QuietBox 2; verificar limites termicos del chasis.
- Riesgo de alucinacion: inherente al modelo base Qwen3-8B; no hay evaluacion especifica de alucinacion para esta exportacion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; hereda los del modelo base.
- Idiomas: la ficha de la exportacion no lista idiomas soportados; la evaluacion de KL solo cubre ingles y coreano, por lo que la fidelidad en otros idiomas no esta medida.
- Licencia: Apache 2.0, igual que el modelo base, con cambios listados en `NOTICE`; el proyecto es comunitario y no esta afiliado ni respaldado por Tenstorrent Inc.
- Estado del proyecto: 29 descargas y 0 likes en el momento de la consulta; el repo se actualizo por ultima vez el 2026-12-20 y las carpetas empaquetadas se mantuvieron como unicas desde el 2026-12-12.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Papers referenciados en los tags: arxiv:2309.00071 y arxiv:2505.09388
