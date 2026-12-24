# PotatoLordsLaboratory/SpudQuant-v3.1-Zero-Cool-Mini-2.96bpw-FQ1

## Resumen

SpudQuant v3.1 — Zero-Cool-Mini (`2.96 bpw`, `FQ1-v3.1`) es una cuantización post-entrenamiento de precisión mixta del modelo `Blackfrost-Research/Zero-Cool-Mini`, a su vez derivado de `thinkingmachines/Inkling-2-Mini`. La desarrolla PotatoLordsLaboratory y su objetivo declarado es ejecutar el modelo a velocidad completa y con contexto ultra-largo en una única GPU NVIDIA Tesla V100 de 16 GB (`sm_70`), con soporte de `LoopCD` activo, drafting MTP cuantizado (`int4-mlp`) y compresión de KV-cache `SpudKV-K8V4`.

El artefacto ocupa 10,25 GB (9,54 GiB) en disco y el repositorio de Hugging Face suma 12,0 GB. Se presenta como un modelo `moe` con una ratio declarada de `Smart-10GB` y una precisión media de 2,96 bits por peso, con una variante complementaria `UltraCtx-8GB` de 2,29 bpw mencionada en la model card pero no incluida en este repositorio.

Su relevancia actual es de nicho pero concreta: propone una ruta de despliegue de un modelo MoE con contexto de hasta 262.144 tokens completamente residente en GPU sobre hardware anterior a Ampere (V100), sin intercambio de KV a CPU, y publica mediciones de rendimiento y precisión detalladas frente a una cuantización de 4 bits de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura del modelo base `Zero-Cool-Mini` / `Inkling-2-Mini`, no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (Passkey 9/9 en la variante `Smart-10GB`); prefill medido a 128K |
| Tipos de cuantizacion | Precisión mixta post-entrenamiento `FQ1-v3.1` a 2,96 bpw; drafting MTP en `int4-mlp`; compresión KV `SpudKV-K8V4`; variante complementaria `UltraCtx-8GB` a 2,29 bpw |
| Idiomas soportados | no disponible |
| Licencia | `apache-2.0-with-upstream-terms` (`other`), sujeta a los términos de los modelos base |
| Formato de pesos | Pesos cuantizados residentes en GPU para el runtime C++/CUDA `ink2_serve-spudquant-v3` (no disponible como GGUF) |

Otros datos tecnicos: tamano en GPU 10,25 GB (9,54 GiB), tamano del repositorio 12,0 GB, pico de VRAM medido de 11.324 MiB con `LoopCD` activo y 13.760 MiB con contexto de 256K.

## Arquitectura y entrenamiento

Es una cuantización post-entrenamiento de un modelo de mezcla de expertos (etiquetado `moe`). El método, `FQ1-v3.1`, es un esquema de precisión mixta a 2,96 bits por peso, con un componente de decodificación especulativa cuantizado (MTP, `k=2`, MLP en `int4`) y una capa de compresión de caché de clave-valor denominada `SpudKV-K8V4` (clave a 8 bits, valor a 4 bits). El runtime utilizado es `ink2_serve-spudquant-v3`, un motor C++/CUDA propio con kernels optimizados para `sm_70`.

La model card afirma que la cuantización es sin pérdida en el sentido de que la decodificación greedy con `LoopCD + MTP (k=2)` reproduce exactamente 1.024 de 1.024 tokens respecto al `LoopCD` no especulativo (`0` derivas, acuerdo del 100,0%), y que el acuerdo top-1 del modelo destilado `Smart-10GB` frente al checkpoint `D0` es del 94,84% en una prueba de NLL con teacher-forcing sobre 63 prompts. Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no se documentan en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno (`pipeline_tag: text-generation`, etiquetadas `conversational`).
- Razonamiento matemático de alta dificultad, con 490/500 en MATH-500 a 16K de contexto.
- Generación y reparación de código, evaluada con HumanEval+ y MBPP+.
- Razonamiento de dominio a nivel de ingeniería y ciencias de la computación, mediante MMLU-Pro.
- Contexto ultra-largo con recuperación tipo Passkey hasta 262.144 tokens (9/9) y hasta 491.520 tokens en la variante `UltraCtx-8GB`.
- Decodificación especulativa con MTP (`k=2`) y optimización `LoopCD`, mutuamente combinables de forma exacta.
- Compresión de caché KV en GPU (`SpudKV-K8V4`) sin intercambio a CPU.
- No se documentan: tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Inferencia económica sobre V100 de 16 GB: modelos MoE que normalmente exigen 24 GB o más en 4 bits se ejecutan aquí a 2,96 bpw con un pico medido de 11.324 MiB, lo que permite reutilizar parques de servidores NVIDIA antiguos.
- Atención al cliente con conversaciones largas: con 256K de contexto y caché KV comprimida, cabe un histórico extenso de conversación sin desalojar a CPU, y el prefill a 128K se mide en 89,42 s (1.466 tok/s).
- Asistencia de código en producción: los resultados de HumanEval+ (93,90%) y MBPP+ (80,69%) lo sitúan al nivel del checkpoint oficial pese a ocupar 10 GB, adecuado para autocompletado o reparación de código en entornos con VRAM limitada.
- Procesamiento de documentos externos largos: contratos, informes técnicos o expedientes de más de 100K tokens pueden servirse en GPU con Passkey del 100% hasta 256K, evitando pipelines RAG complejos en el tramo de recuperación.
- Evaluación comparativa en hardware legacy: es un caso base reproducible para medir el impacto de la cuantización en tareas de razonamiento (`Macro-7 = 89,70%` sobre 2.388 ítems frente a `87,57%` del baseline `LAMQ D1`).
- Servicio por lotes (batch) en GPU única: con `LoopCD` desactivado alcanza 65,50 tok/s a `B=1` y 178,32 tok/s a `B=8` en una V100, suficiente para cargas de razonamiento asíncronas con procesado por lotes.
- Prototipado de razonamiento matemático de nivel avanzado: MATH-500 a 16K con 98,00% de acierto y MMLU-Pro a 16K con 77,60% permiten usarlo como asistente de resolución de problemas con verificación posterior.

## Benchmarks y rendimiento

Resultados en 1× Tesla V100-PCIE-16GB (`sm_70`) con runtime `ink2_serve-spudquant-v3`, según la model card:

| Suite | Items | SpudQuant v3.1 | LAMQ D1 (12,8 GB) | Ref. oficial (B300 / SGLang) |
|---|---:|---:|---:|---:|
| Macro-7 (agregado) | 2.388 | 89,70% | 87,57% | 88,98% |
| HumanEval+ | 164 | 93,90% | 92,07% | 93,29% |
| MBPP+ | 378 | 80,69% | 80,11% (`n=377`) | 80,69% |
| MMLU-Pro @4K | 500 | 77,40% | 73,00% | 73,20% |
| MMLU-Pro @16K | 500 | 77,60% | no disponible | no disponible |
| MATH-500 @16K | 500 | 98,00% | no disponible | no disponible |
| Tier A | 600 | 87,17% | no disponible | no disponible |

Rendimiento de servicio medido:

| Metrica | Valor |
|---|---|
| Decodificacion, `B=1`, LoopCD ON | 62,68 tok/s |
| Decodificacion, `B=8`, LoopCD ON | 165,84 tok/s (pico 11.324 MiB) |
| Decodificacion, `B=1`, LoopCD OFF | 65,50 tok/s |
| Decodificacion, `B=8`, LoopCD OFF | 178,32 tok/s (2,035× frente a `LAMQ D1`) |
| LoopCD + MTP (`k=2`) | 78,54 tok/s medio; 87,08 tok/s a 4K; deriva 0/1.024 |
| TTFT prefill en frio a 128K | 89,42 s (1.465,83 tok/s); 3,90× superior a `LAMQ D1` |
| Passkey 4K-256K | 9/9 (100%) a 13.760 MiB |
| Passkey 4K-480K (variante `UltraCtx-8GB`) | 11/11 (100%) a 14.578 MiB |

Diferencias pareadas frente a `LAMQ D1`, segun la model card: +1,09 puntos en precisión micro (2.147 frente a 2.121 ítems, IC 95% [+0,32, +1,86], 57 victorias / 31 derrotas, McNemar p = 0,00734), +4,40 puntos en MMLU-Pro @4K (p = 0,00094) y +1,83 puntos en HumanEval+ (p = 0,250). Nota metodológica del autor: las cifras oficiales de referencia proceden de `sglang` con expertos NVFP4/MXFP8 y atención BF16 en B300, por lo que las comparaciones estadísticas se calculan solo frente a baselines del mismo arnés.

## Requisitos de hardware

- VRAM residente: 10,25 GB (9,54 GiB) de pesos; pico medido de 11.324 MiB con `LoopCD` activo en decodificación y 13.760 MiB con contexto de 256K (la variante `UltraCtx-8GB` llega a 14.578 MiB a 480K).
- GPU objetivo: 1× NVIDIA Tesla V100-PCIE-16GB (`sm_70`) con tope operativo de 15.000 MiB. Las mediciones se realizaron con un tope declarado de 15.000 MiB y temperaturas de 56-65 °C.
- Encaje en GPU de consumo: no disponible; no se publican mediciones en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: runtime propio C++/CUDA `ink2_serve-spudquant-v3` (normalización de arquitectura `inkling2_loop`). No se informa de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 62,68 tok/s a `B=1` y 165,84 tok/s a `B=8` con `LoopCD`; 78,54 tok/s medios con `LoopCD + MTP (k=2)`; TTFT de 89,42 s para 128K tokens en frío.

## Comparativa con modelos similares

| Modelo | Cuantizacion / tamano | Precisión Macro-7 | Decodificacion `B=1` | Licencia | Notas |
|---|---|---:|---:|---|---|
| SpudQuant v3.1 Zero-Cool-Mini | 2,96 bpw / 10,25 GB | 89,70% | 62,68 tok/s (LoopCD ON) | apache-2.0-with-upstream-terms | Runtime propio, solo `sm_70` |
| LAMQ D1 | 4 bits / 12,8 GB | 87,57% | no disponible (1,89×-2,06× mas lento) | no disponible | Baseline en el mismo arnes V100 |
| Zero-Cool-Mini oficial (B300 / SGLang) | NVFP4/MXFP8 + BF16 | 88,98% | no disponible | no disponible | Arnés y hardware distintos |
| UltraCtx-8GB (SpudQuant 2,29 bpw) | 2,29 bpw / 8,22 GB | no disponible | no disponible | apache-2.0-with-upstream-terms | Companion; Passkey hasta 480K |

La licencia de `LAMQ D1` y de la variante `UltraCtx-8GB` no se detalla en la información disponible; tampoco hay datos de disponibilidad ni de descargas de los modelos comparados.

## Limitaciones y advertencias

- Licencia `other` (`apache-2.0-with-upstream-terms`): los términos de los modelos base `Blackfrost-Research/Zero-Cool-Mini` y `thinkingmachines/Inkling-2-Mini` prevalecen; revisar `LICENSE` antes de cualquier uso comercial.
- El runtime es propietario del autor (`ink2_serve-spudquant-v3`, C++/CUDA) y no se documenta integración con ecosistemas estándar como vLLM, llama.cpp o TGI, lo que limita la portabilidad.
- Las mediciones están circunscritas a Tesla V100 (`sm_70`); no hay evidencia publicada de funcionamiento en Ampere, Ada, Hopper ni en GPU de consumo.
- La comparación principal (`+1,09` puntos, p = 0,00734) se establece frente a un único baseline del mismo arnés; las cifras oficiales de referencia provienen de otro stack y otro hardware, y no son directamente comparables.
- La model card reconoce que en la verificación NLL con teacher-forcing (63 prompts) se superaron un techo pre-registrado de NLL firmado y una banda de omisión `pk4k_256`, considerados superseded por las evaluaciones aguas abajo; conviene leer esa advertencia al interpretar las cifras de fidelidad.
- El motivo `LoopCD` y la decodificación especulativa MTP son propietarios y quedan sin validación independiente fuera del laboratorio.
- Idiomas soportados no disponibles, sesgos no documentados y riesgo de alucinación no cuantificado; el modelo es una cuantización de un modelo base, por lo que hereda sus sesgos y errores.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de terceros ni soporte comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PotatoLordsLaboratory/SpudQuant-v3.1-Zero-Cool-Mini-2.96bpw-FQ1
- Modelo base: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: `LICENSE` dentro del repositorio (enlace exacto no disponible)
- Paper, blog, demo o repositorio de código adicionales: no disponibles en la información proporcionada
