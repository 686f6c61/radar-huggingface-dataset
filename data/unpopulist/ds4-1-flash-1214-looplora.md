# unpopulist/DS4.1-Flash-1214-LoopLoRA

## Resumen
`DS4.1-Flash-1214-LoopLoRA` es un conjunto de adaptadores LoRA de profundidad recurrente (recurrent-depth LoopLoRA) desarrollado por el usuario `unpopulist` sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` de DeepSeek. En lugar de anadir miles de millones de parametros nuevos, los adaptadores (~31,5 M de parametros entrenables, 111 MiB comprimidos) permiten ejecutar los bloques transformer intermedios (capas 24-35) varias veces por token (`T=2` o `T=3`), refinando el estado oculto en las capas de razonamiento.
El diseno esta pensado para despliegues de contexto extremadamente largo (1.048.576 tokens por flujo, hasta 2 M en un pool KV compartido entre 4 slots concurrentes) sobre 2x NVIDIA DGX Sparks con el runtime `Looped-DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks` (parches LoopLoRA nativos en Zig/CUDA). Su relevancia actual radica en que mejora el rendimiento de razonamiento y de tareas agenticas respecto al modelo base sin aumentar el coste de pesos, con un mecanismo de conmutacion por niveles de esfuerzo que solo activa los pasos extra dentro de las etiquetas think.
La ficha se redacta a partir de la informacion publicada en la model card; no se dispone de documentacion adicional del modelo base ni de resultados independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de profundidad recurrente (recurrent-depth LoopLoRA) sobre transformer DeepSeek-V4.1-Flash-1214; capas 24-35 reutilizadas en T=2 o T=3 pasadas por token (hasta 64 capas efectivas) |
| Parametros totales | ~31,5 M de parametros entrenables en los adaptadores (modelo base: no disponible) |
| Parametros activos | No aplica (no es MoE; el modelo base usa expertos compartidos segun la model card) |
| Longitud de contexto | 1.048.576 tokens por flujo; hasta 2 M compartidos en pool KV entre 4 slots concurrentes |
| Tipos de cuantizacion | El adaptador se distribuye comprimido (111 MiB); el modelo base evaluado usa EXL3 2.9bpw "1214-DERISKED". Otros formatos: no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Adaptadores en formato `sushi-dsv41-loop-v1` (tar.gz); `entry.safetensors` con gates por flujo de rango 128; LoRA de rango 16 con escala 2.0 |

## Arquitectura y entrenamiento
El adaptador introduce un nucleo recurrente en las capas 24-35: los 12 bloques transformer intermedios se ejecutan `T=2` o `T=3` veces por token, alcanzando hasta 64 capas efectivas. En las pasadas `p >= 1`, gates de entrada aprendidos por flujo (`entry.safetensors`, rango 128) reintegran el estado recurrente en el ancla posterior al preludio mediante gates de skip `tanh(gs)` acotados y proyecciones de bajo rango `gm`, operando sobre los 4 flujos hyper-connection (mHC). Los LoRA de nucleo y coda (rango 16, escala 2.0) atacan `wq_a`, `wq_b`, `wkv`, `wo_a`, `wo_b` y los expertos compartidos `shexp_w1/w2/w3` en las capas 24-35 (activos solo en pasadas `p > 0`) y en 2 capas de coda (36-37), manteniendo congeladas las capas de lectura 38-39 para preservar el borrador especulativo DSpark y el cierre limpio de las etiquetas think.

El entrenamiento se realizo on-policy con un corpus descontaminado de 390 filas (796.630 tokens): 290 trazas verificadas del modelo base (alto/bajo esfuerzo y directo) mas 100 filas de retencion, con 0 coincidencias frente a los 175 problemas de LiveCodeBench v6. El proceso fue en dos etapas sobre una RTX PRO 6000 Blackwell de 96 GB con `mlx-stq-trainer`: la etapa 1 (`r5a_1214`, 240 pasos) calento los gates de entrada y entreno conjuntamente gates y LoRA (NLL de validacion 0,4404 -> 0,4056); la etapa 2 (`v41_1214_graft60`, 60 pasos) partio del paso 240 + donor del paso 30, con margen de progresion (`--prog-margin-w 1.0`), elision de CoT (0,35) y anchor dropout (0,35). La NLL final de validacion (24 filas) paso de 0,4404 con `T=1` stock a 0,4065 con `T=2` y 0,4023 con `T=3` (-0,0381 nats). Se incorpora tambien un modo de conmutacion por esfuerzo (`LOOP_MODE=effort_think`) y kernels r16 fusionados.

## Capacidades
- Generacion de texto en ingles con razonamiento de multiples pasos.
- Razonamiento y resolucion de problemas de codigo (LiveCodeBench v6, SixCat challenge-v2 incluyendo matematicas, codigo y conocimiento).
- Soporte de tool calling / function calling y agentes: `Agentic19 @ 64K` y el gate estricto `tool_gate.py` (20/20).
- Modo de pensamiento con etiquetas think y conmutacion automatica de profundidad: `low`/`medium`/sin pensar -> `T=1` stock; `high` -> `T=2`; `xhigh`/`max` -> `T=3 + LoopCD ω=0.15`; tras el cierre de las etiquetas think vuelve a `T=1` stock.
- Contexto largo: evaluado con 64K y soporte configurado hasta 1M por flujo (2M compartidos en KV entre 4 slots).
- Probatura especulativa DSpark en el modelo base (no alterada por los adaptadores).
- Multilingue: no disponible (solo ingles declarado).
- Vision y audio: no disponibles.

## Casos de uso
- Programacion asistida con contexto largo: usar `T=3` o `T=2` dentro de las etiquetas think para refinar razonamiento en problemas de codigo de 64K tokens, con retorno automatico a `T=1` al generar la respuesta final, manteniendo tasas de LiveCodeBench v6 lcb53 de 50/53.
- Agentes de tool calling: el modelo obtiene 18/19 en `Agentic19 @ 64K` y 20/20 en el gate estricto de herramientas; ideal para pipelines de agentes que encadenan llamadas a herramientas en contextos largos.
- Analisis de repositorios o documentos extensos: la ventana de 1M tokens por flujo y 2M compartidos entre 4 slots permite procesar multiples ficheros o conjuntos documentales sin truncado.
- Atencion al cliente o copilotos multi-turno con memoria extensa: la conmutacion automatica por esfuerzo evita penalizaciones de latencia en respuestas sencillas (`T=1`: 97,6 tok/s) y activa refinamiento solo cuando se requiere.
- Evaluacion de razonamiento matematico e instrucciones complejas: en SixCat challenge-v2 el adaptador consigue 100 % en matematicas e instrucciones con `T=2`/`T=3`.
- Despliegue de bajo coste en hardware limitado: los adaptadores pesan 111 MiB en lugar de anadir miles de millones de parametros; la verificacion de paridad con `zero-gates` permite validar ports personalizados antes de produccion.
- Generacion de codigo a traves de APIs de terceros: el benchmark SixCat con `high` coincide con el `policy_fingerprint` de OpenRouter (`c1486cec274a`), util para comparar despliegue local frente a servicio gestionado.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre 2x NVIDIA DGX Sparks con EXL3 2.9bpw (configuracion `LOOP_MODE=effort_think`, `LOOP_HIGH=2`, `LOOP_CD_OMEGA=0.15`, `LOOP_GUARD=1`, `GRAPHS_MAX=36`, DSpark activado, contexto 1M, 4 slots):

| Benchmark | FP8 sin loop | 2.9bpw stock (T=1) | 2.9bpw + v41-1214-step000060 | Notas |
|---|---:|---:|---:|---|
| LiveCodeBench v6 lcb53 @ 64K | 49/53 (92,45 %) | — | 50/53 (94,34 %) | +1,89 pp sobre FP8 sin loop; 14/14 LeetCode |
| LiveCodeBench v6 all33 @ 64K | — | 29/33 (87,9 %, 32K) | 32/33 (97,0 %) | 24/25 Hard, 0 fallos |
| Agentic19 @ 64K (high / T=2) | 15/19 (78,9 %) | 12/19 (63,2 %, 8K) | 18/19 (94,7 %) | +15,8 pp sobre FP8 sin loop |
| SixCat challenge-v2 @ 64K, max (T=3) | 103/120 (85,83 %) | — | 99/120 (82,50 %) | 100 % Math/Inst; 85 % Tools |
| SixCat challenge-v2 @ 64K, high (T=2) | 103/120 (85,83 %) | — | 96/120 (80,00 %) | 100 % Math y Code; 80 % Tools |
| tool_gate.py (20 strict) | — | 20/20 (30,1 s) | 20/20 (28,4 s) | 0 derailments |
| Zero-identity parity (T=3 == T=1) | Referencia | Referencia | PASS | Paridad greedy bit-exacta |
| Val NLL (24 filas) | — | 0,4404 | 0,4023 | -0,0381 nats |

No hay comparaciones publicadas con modelos de terceros en la informacion disponible.

## Requisitos de hardware
- Inferencia de referencia: 2x NVIDIA DGX Sparks con el runtime `Looped-DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks` (MiaAI-Lab v1.6.1+0136 + parches Zig/CUDA LoopLoRA 0900-0905).
- Entrenamiento del adaptador: una sola RTX PRO 6000 Blackwell de 96 GB con `mlx-stq-trainer`.
- El modelo base evaluado usa EXL3 2.9bpw "1214-DERISKED"; los adaptadores suman ~111 MiB, por lo que el pico de VRAM lo determina el modelo base (dato exacto de VRAM no disponible).
- GPU consumer: no hay datos confirmados de ejecucion en RTX 4090 u otras GPU consumer; el diseno principal apunta a 2x DGX Sparks.
- Opciones de despliegue: runtime propio en Zig/CUDA (parches 0900-0905); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en la configuracion de referencia: 97,6 tok/s con `T=1` stock, 61,9 tok/s con `T=2` (thinking high) y 52,6 tok/s con `T=3 + LoopCD ω=0,15` (thinking xhigh/max), en generacion de codigo de 640 tokens en un solo flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DS4.1-Flash-1214-LoopLoRA (este) | ~31,5 M adaptadores sobre DeepSeek-V4.1-Flash-1214 | 1M por flujo / 2M compartidos | lcb53 50/53; Agentic19 18/19; SixCat 99-96/120 | MIT | Hugging Face (repo de 0,4 GB) |
| DeepSeek-V4.1-Flash-1214 sin adaptadores (FP8) | no disponible | no disponible | lcb53 49/53; Agentic19 15/19; SixCat 103/120 | no disponible | modelo base referenciado |
| DeepSeek-V4.1-Flash-1214 2.9bpw stock (T=1) | no disponible | no disponible | lcb53 all33 29/33; Agentic19 12/19 | no disponible | configuracion cuantizada del modelo base |
| Versiones FP8 con loop (configuracion LoopLoRA) | no disponible | no disponible | lcb53 51/53; Agentic19 19/19 | no disponible | mencionado en la model card |

Las alternativas no son modelos independientes sino variantes de cuantizacion y configuracion del mismo modelo base; no se dispone de datos para comparar con modelos de terceros.

## Limitaciones y advertencias
- El adaptador esta entrenado y validado solo en ingles; no hay datos de calidad en otros idiomas.
- El rendimiento principal depende del runtime propio de 2x DGX Sparks (parches Zig/CUDA 0900-0905 con kernels r16 fusionados 0905); sin ese runtime no se garantiza el comportamiento de `T=2`/`T=3` ni la conmutacion por esfuerzo.
- Las capas de lectura 38-39 estan congeladas a proposito; alterar el puenteo o retirar el frozen readout puede degradar el borrador especulativo DSpark y el cierre de las etiquetas think.
- El resultado en SixCat challenge-v2 con `T=3 max` (99/120) queda por debajo del modelo base en FP8 (103/120) y de su propio `T=2 high` (96/120 no es comparable porque usa un nivel distinto); usar `T=3` no mejora todos los benchmarks.
- La evaluacion se realizo en una configuracion muy especifica (2x DGX Sparks, EXL3 2.9bpw, 1M contexto, 4 slots); no hay resultados independientes ni con otros backends.
- Riesgo de alucinacion: no disponible dato especifico. Aplican las limitaciones habituales de modelos de lenguaje con tool calling y contexto largo.
- La licencia MIT del adaptador no aclara las condiciones del modelo base DeepSeek-V4.1-Flash-1214, que deben revisarse antes de uso comercial.
- Repo con 0 descargas y 0 likes: proyecto muy reciente (creado el 2026-12-20) sin validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/unpopulist/DS4.1-Flash-1214-LoopLoRA
- Repositorio del runtime: https://github.com/unpopulist/Looped-DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia arXiv citada en tags: arxiv:2610.02185 (paper no verificado en la informacion disponible)
