# unpopulist/DS4.1-Flash-1214-LoopLoRA

## Resumen

DS4.1-Flash-1214-LoopLoRA (denominado `sushi-dsv41-loop-v1` en la model card) es un conjunto de adaptadores LoRA de profundidad recurrente ("recurrent-depth LoopLoRA") entrenados on-policy sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario unpopulist en Hugging Face bajo licencia MIT y su proposito no es anadir miles de millones de parametros nuevos, sino dar al modelo base pasadas adicionales de refinamiento del estado oculto por token dentro de sus capas intermedias de razonamiento.

El repositorio distribuye artefactos ligeros (unos 31,5 millones de parametros entrenables, 111 MiB comprimidos en el checkpoint principal) en un formato propio llamado `sushi-dsv41-loop-v1`. El checkpoint principal (`v41-1214-step000060.tar.gz`) aplica `T=3` pasadas sobre el nucleo recurrente (capas 24-35) y, opcionalmente, una decodificacion contrastiva sin entrenamiento adicional llamada LoopCD (`ω=0.15`) que compara la pasada 3 con la pasada 2 antes de la lectura final.

Su relevancia actual es de nicho pero tecnica: demuestra que es posible mejorar la precision en razonamiento y generacion de codigo de un modelo de contexto de 1M tokens con un coste de adaptacion minimo, manteniendo intactas las capas de lectura (38-39) para no degradar el borrador especulativo `DSpark` ni la terminacion limpia de las etiquetas think. Todo el pipeline esta disenado para ejecutarse en 2x NVIDIA DGX Sparks con TensorFold v1.5.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con nucleo recurrente en profundidad (capas 24-35 ejecutadas T=2 o T=3 veces por token) + LoRA de rango 16 y puertas de entrada de rango 128 |
| Parametros totales | ~31,5M entrenables en los adaptadores (111 MiB comprimidos); el modelo base no se incluye en el repo |
| Parametros activos | No aplica (no es MoE; el modelo base usa expertos compartidos `shexp_w1/w2/w3` en las capas objetivo) |
| Longitud de contexto | 1.048.576 tokens (1M), con 4 slots concurrentes en la configuracion de referencia |
| Tipos de cuantizacion | EXL3 2.9 bpw (formato `1214-DERISKED` usado en las evaluaciones); no se documentan otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Adaptadores en `sushi-dsv41-loop-v1` (archivos `.tar.gz` con `entry.safetensors` y LoRA de nucleo/coda); no son safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El mecanismo central es la profundidad recurrente: en lugar de apilar mas capas, las 12 capas intermedias (24-35) se ejecutan `T=2` o `T=3` veces por token. En las pasadas `p >= 1`, unas puertas de entrada aprendidas (`entry.safetensors`, rango 128) mezclan el estado recurrente transportado de vuelta con el ancla posterior al preludio a traves de las 4 corrientes de hiper-conexion (`mHC`), usando puertas de salto `tanh(gs)` acotadas y proyecciones de bajo rango `gm`. Sobre el nucleo y dos capas de coda (36-37) se aplican LoRA de rango 16 con escala 2.0 que atacan `wq_a`, `wq_b`, `wkv`, `wo_a`, `wo_b` y los expertos compartidos `shexp_w1/w2/w3`. Las capas de lectura 38-39 permanecen congeladas para preservar el borrador especulativo `DSpark` y la terminacion limpia de las etiquetas think.

El entrenamiento se hizo en dos etapas sobre un corpus on-policy descontaminado de 390 filas (796.630 tokens): 290 trazas verificadas del propio DeepSeek-V4.1-Flash-1214 (esfuerzo alto/bajo y directo) mas 100 filas de retencion, con 0 coincidencias frente a los 175 problemas de LiveCodeBench v6. La etapa 1 (`r5a_1214`, 240 pasos) calento las puertas de entrada (pasos 1-30) y luego entreno conjuntamente puertas y LoRA (NLL de validacion de 0.4404 a 0.4056). La etapa 2 (`v41_1214_graft60`, 60 pasos) partio del paso 240 de la etapa 1 y del donante de puertas del paso 30, con margen de progresion (`--prog-margin-w 1.0`), elision de CoT (0.35) y dropout de ancla (0.35). El NLL final de validacion (24 filas) baja de 0.4404 con `T=1` de stock a 0.4065 con `T=2` y 0.4023 con `T=3` (-0.0381 nats). El entrenamiento se ejecuto en Colab Pro+ con una RTX PRO 6000 Blackwell de 96 GB usando `mlx-stq-trainer`.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (etiquetas think) y esfuerzo configurable (`off`, `low`, `med`, `high`, `max`).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6), con mejora medida sobre el modelo base.
- Tool calling y function calling: la puerta de herramientas `tool_gate.py` (20 pruebas estrictas) pasa 20/20 sin regresiones ni desviaciones.
- Razonamiento multi-paso y agentico: evaluado en `Agentic19` con tope de 8K y 4 slots.
- Contexto largo de hasta 1.048.576 tokens con 4 slots concurrentes.
- Decodificacion contrastiva LoopCD (`ω=0.15`) opcional que compara la pasada 3 con la pasada 2 para afinar la precision y reducir la longitud mediana de salida.
- Control de esfuerzo por modo de bucle (`LOOP_MODE=effort`): `T=1` en esfuerzos bajos, `T=3` en altos.
- Compatibilidad con decodificacion especulativa `DSpark` del modelo base (aceptacion 0.53 con `T=3` frente a 0.52 con `T=1`).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Generacion de codigo competitivo y resolucion de algoritmos: el adaptador sube LiveCodeBench v6 de 29/33 (87,9%) a 30/33 (90,9%) y en la categoria Hard de 21/25 a 22/25, con un 6,0% menos de tokens medianos de salida. Es adecuado para pipelines que priorizan precision sobre velocidad en problemas dificiles.
- Asistentes de programacion con tool calling en produccion: la puerta de herramientas pasa 20/20 sin desviaciones, por lo que el adaptador puede integrarse en flujos de function calling y esquemas estructurados sin regresiones respecto al modelo base.
- Razonamiento agentico de varios pasos: con `T=3` y LoopCD se evaluo en `Agentic19` (11/19 frente a 12/19 de stock, empate estadistico con 1.643 tokens menos en total), util para agentes que necesitan reducir consumo de tokens en tareas largas.
- Analisis de repositorios y documentos extensos: el contexto de 1M tokens con 4 slots permite procesar codebases o documentacion larga en una sola pasada, aunque con el coste de latencia de las pasadas recurrentes en esfuerzos altos.
- Investigacion en arquitecturas recurrentes en profundidad: el repositorio incluye un fixture de paridad de identidad cero (`v41-1214-zero-identity.tar.gz`, 69 MiB) pensado para validar ports de runtime personalizados, lo que lo hace util como banco de pruebas de implementaciones propias.
- Evaluacion comparativa de tecnicas de decodificacion contrastiva: los logs JSONL paso a paso (`logs/r5a_1214_log.jsonl`, `logs/v41_1214_graft60_log.jsonl`) permiten reproducir el efecto de LoopCD y de las distintas etapas de entrenamiento.
- Despliegue en hardware de borde de gama alta: el diseno apunta a 2x NVIDIA DGX Sparks con TensorFold v1.5.1, por lo que encaja en entornos con dos nodos DGX Spark y red dual-rail 200 GbE RoCE.

## Benchmarks y rendimiento

Evaluados en 2x NVIDIA DGX Sparks con EXL3 2.9 bpw (`1214-DERISKED`), TensorFold v1.5.1 + loop, DSpark activo, contexto 1M y 4 slots:

| Benchmark | Stock `1214-DERISKED` (`T=1`) | `v41-1214` (`T=3`, `ω=0.0`) | `v1.5.1 + v41-1214` (`T=3`, LoopCD `ω=0.15`) | Delta vs stock |
|---|---:|---:|---:|---:|
| Val NLL (24 filas) | 0.4404 | 0.4023 | 0.4023 | -0.0381 nats |
| Paridad identidad cero (`T=3`) | Referencia | PASS | PASS | Paridad greedy exacta |
| `tool_gate.py` (20 estrictas) | 20/20 (30,1 s) | 20/20 (42,9 s) | 20/20 (41,3 s, 0 desviaciones) | Sin regresion |
| LiveCodeBench v6 all33 @ 32K | 29/33 (87,9%) | 29/33 (87,9%) | 30/33 (90,9%) | +3,0% (+1 acierto, 0 regresiones) |
| LCB v6 Hard (25 items) | 21/25 (84,0%) | 21/25 (84,0%) | 22/25 (88,0%) | +4,0% |
| LCB v6 Medium (8 items) | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) | — |
| LCB v6 AtCoder (24 items) | 20/24 (83,3%) | 21/24 (87,5%) | 21/24 (87,5%) | +4,2% (resolvio `abc390_g`) |
| LCB v6 LeetCode (9 items) | 9/9 (100%) | 8/9 (88,9%) | 9/9 (100%) | — |
| LCB v6 tokens medianos (33) | 10.483 | 10.360 | 9.855 | -6,0% tokens |
| `Agentic19` (8K, 4 slots) | 12/19 (63,2%) | 11/19 (57,9%) | — | Empate estadistico (-1.643 tokens totales) |
| Codigo mono-flujo (`T=1`, `off`/`low`/`med`) | ~102-112 tok/s | 46-52 tok/s (siempre) | 102-112 tok/s (`LOOP_MODE=effort`) | Velocidad de stock preservada |
| Codigo mono-flujo (`T=3`, `high`/`max`) | ~102-112 tok/s | 46-52 tok/s | ~65,5 tok/s (grafo v1.5.1) | 3 pasadas por L24-35 |

La aceptacion especulativa de `DSpark` se mantiene en 0.53 (`T=3`) frente a 0.52 (`T=1`). La tabla de concurrencia multi-flujo (`tools/bench.py`, `LOOP_MODE=effort`, 512 tokens de prosa, `temp=0`) aparece truncada en la informacion proporcionada: solo se muestra el encabezado con columnas `T=1` y `T=3 + LoopCD 0.15`, sin filas de datos.

## Requisitos de hardware

- Configuracion de referencia: 2x NVIDIA DGX Sparks con TensorFold v1.5.1 + parche nativo Zig/CUDA `0900`, red dual-rail 200 GbE RoCE, 4 slots concurrentes y contexto de 1M tokens.
- Cuantizacion usada en las evaluaciones: EXL3 a 2.9 bpw (`1214-DERISKED`). No se documentan requisitos de VRAM exactos por cuantizacion.
- Entrenamiento: Colab Pro+ con una RTX PRO 6000 Blackwell de 96 GB mediante `mlx-stq-trainer`.
- No se indica si el adaptador cabe en GPUs de consumo (RTX 4090, etc.); el checkpoint pesa 111 MiB, pero el modelo base de 1M de contexto y las pasadas recurrentes condicionan el despliegue.
- Opciones de despliegue documentadas: TensorFold v1.5.1 con el parche Zig/CUDA `0900` y el repositorio `Looped-DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento mono-flujo en codigo: ~102-112 tok/s en `T=1` (`off`/`low`/`med`), ~65,5 tok/s en `T=3` (`high`/`max`) con grafo de v1.5.1, y 46-52 tok/s en `T=3` sin el modo de esfuerzo.
- Latencia de la puerta de herramientas: 41,3 s para 20 pruebas estrictas con `T=3` y LoopCD, frente a 30,1 s de stock.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es contra el propio modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en configuracion `1214-DERISKED` con `T=1`, recogida en la tabla de benchmarks.

| Modelo | Parametros del adaptador | Contexto | LiveCodeBench v6 all33 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock, `T=1`) | No aplica (modelo base) | 1M | 29/33 (87,9%) | No disponible en la informacion | Modelo base referenciado |
| DS4.1-Flash-1214-LoopLoRA (`T=3`, LoopCD 0.15) | ~31,5M entrenables | 1M | 30/33 (90,9%) | MIT | Hugging Face (unpopulist) |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evaluacion multilingue.
- Requiere un runtime especifico (TensorFold v1.5.1 con parche Zig/CUDA `0900`); no es directamente desplegable en vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- El adaptador no es autonomo: necesita el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y su cuantizacion EXL3 2.9 bpw para reproducir los resultados.
- El modo `T=3` reduce el throughput mono-flujo de ~102-112 tok/s a ~65,5 tok/s (o 46-52 tok/s sin el modo de esfuerzo), un coste relevante en produccion.
- En `Agentic19` el resultado con `T=3` es inferior al stock (11/19 frente a 12/19), aunque se reporta como empate estadistico.
- En LiveCodeBench v6 LeetCode, `T=3` sin LoopCD baja de 9/9 a 8/9; la mejora depende de activar LoopCD.
- El corpus de entrenamiento es pequeno (390 filas, 796.630 tokens); el riesgo de sobreajuste a las tareas evaluadas no se puede descartar con los datos disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no dispone de validacion externa conocida.
- La tabla de concurrencia multi-flujo aparece truncada en la model card, por lo que no se pueden verificar los datos de rendimiento agregado.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/unpopulist/DS4.1-Flash-1214-LoopLoRA
- Repositorio de runtime: https://github.com/unpopulist/Looped-DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks
- Modelo base: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (referenciado en la model card; no se proporciona URL directa)
- Paper de LoopCD: arXiv:2610.02185 (referenciado en la model card; no se proporciona URL directa)
