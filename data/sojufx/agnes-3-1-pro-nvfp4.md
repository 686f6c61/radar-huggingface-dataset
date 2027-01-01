# sojufx/Agnes-3.1-Pro-NVFP4

## Resumen
Agnes-3.1-Pro-NVFP4 es un checkpoint cuantizado del modelo Agnes-AI/Agnes-3.1-Pro (198 000 millones de parametros totales, 8 300 millones activos), preparado por el usuario sojufx para ejecutarse en una unica NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada) mediante SGLang con `modelopt_mixed`. Combina NVFP4 (W4A16) para los 56 x 512 expertos enrutados del MoE, MXFP8 para las proyecciones densas y la cabeza de salida, FP8 E4M3 para la tabla de n-gramas Engram (PLE) mapeada desde SSD e hiperconexiones en BF16.

El modelo resuelve el problema de desplegar un MoE multimodal de 198B en hardware de escritorio con memoria unificada, manteniendo vision, tool calling y un contexto de hasta 262 144 tokens en la receta medida. Es relevante porque demuestra un pipeline de cuantizacion mixta reproducible (NVFP4 + MXFP8 + FP8 con streaming por mmap) con alineacion de escalas para kernels Marlin de SGLang y deduplicacion de capas repetidas en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal con atencion GDN y QSA, n-gram table Engram (PLE) y tower de vision |
| Parametros totales | 198B (147B LLM + 51B n-gram table + 0.45B vision) |
| Parametros activos | 8.3B |
| Longitud de contexto | Hasta 1M en el modelo base; 262 144 tokens en la receta DGX Spark medida |
| Tipos de cuantizacion | W4A16_NVFP4 (E2M1, grupo 16) en expertos MoE; MXFP8 (UE8M0, grupo 32) en densas y `lm_head`; FP8 E4M3 (escala global) en tabla PLE; BF16 sin tocar en vision, embeddings, routers, norms, hiperconexiones e `in_proj_ba` |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (licencia: other) |
| Formato de pesos | Pesos cuantizados compatibles con SGLang (`modelopt_mixed`); 129.1 GiB en disco |

## Arquitectura y entrenamiento
El modelo base Agnes-3.1-Pro es un MoE multimodal de 56 capas con 512 expertos enrutados y top-10 por token, proyecciones GDN y QSA, y una tabla de n-gramas Engram (PLE) de 51B parametros. El checkpoint cuantizado conserva la estructura de 56 capas: las capas 24–27 y 28–31 son copias byte a byte de las capas 20–23, y la receta de despliegue aplica LoopDedup en carga para liberar 11,25 GiB de memoria unificada para la cache KV.

La cuantizacion alinea `gate_proj.weight_scale_2 == up_proj.weight_scale_2` en los 28 672 expertos enrutados para que el kernel Marlin fusionado `w13_weight` de SGLang cargue sin avisos de precision. La configuracion se traduce de `agnes_pro` a `qwen4_exp` (`Qwen4ExpForConditionalGeneration`) para que SGLang la cargue sin registro personalizado. Precision observada frente a BF16: coseno minimo 0,9952 en los expertos NVFP4 y 0,9996 en MXFP8 y FP8. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento con modo thinking (`reasoning_effort` configurable, incluidos `low` y `xhigh`).
- Codigo y ejecucion de Python segun la suite funcional del autor (6/6 pruebas superadas).
- Matematicas exactas (comprobado en la suite funcional).
- Vision: pipeline image-text-to-text con tower de vision en BF16.
- Tool calling y function calling, validados en la suite de calidad.
- Soporte de agentes y razonamiento multi-paso.
- Contexto largo: la receta medida funciona con 262 144 tokens y cache de prefijo (99,8 % de aciertos en el caso de 19 264 de 19 308 tokens).
- Capacidades multilingues: no disponibles (no se detallan idiomas).

## Casos de uso
- Asistente de programacion local en un DGX Spark: el modelo genera codigo a 70,4–73,8 tok/s en un unico usuario con pensamiento desactivado, apto para bucles de edicion interactivos sin salir a la nube.
- Agentes con salida JSON estructurada: alcanza 83–84 tok/s en carga JSON, lo que permite pipelines de extraccion y tool calling con baja latencia por paso.
- Analisis de documentos largos con vision: combina contexto de 262 144 tokens, cache de prefijo y tower de vision para revisar informes o capturas junto con texto extenso.
- Atencion multi-usuario en un unico nodo: 150,4–160,6 tok/s agregados con 4 usuarios concurrentes (37,6–46,3 tok/s por usuario) es adecuado para un servicio interno de chat.
- Razonamiento por lotes con thinking: 57,1 tok/s en modo `reasoning_effort="low"` permite tareas de analisis y verificacion con traza de razonamiento en equipos de investigacion.
- Validacion de pipelines de cuantizacion: el patron NVFP4/MXFP8/FP8 con escalas alineadas y LoopDedup sirve como referencia reproducible para portar otros MoE a hardware Blackwell sm_121.
- Generacion de prosa y documentacion tecnica: 35,2–38,6 tok/s en texto libre es suficiente para borradores y resumenes en un entorno aislado.

## Benchmarks y rendimiento

| Carga de trabajo | Throughput |
|---|---:|
| C1 Code (`enable_thinking=False`) | 70,4–73,8 tok/s |
| C1 JSON (`enable_thinking=False`) | 83,0–84,0 tok/s |
| C1 Thinking (`reasoning_effort="low"`) | 57,1 tok/s |
| C1 Prose (`enable_thinking=False`) | 35,2–38,6 tok/s |
| C4 Code agregado (4 usuarios concurrentes) | 150,4–160,6 tok/s (37,6–46,3 tok/s/usuario) |
| Prefill (~16K / 19 308 tokens, en frio) | 1 760,2 tok/s (10,97 s) |
| Acierto de cache de prefijo (19 264 / 19 308 en cache) | 99,8 % (3,41 s) |
| Suite funcional / de calidad | 6/6 PASS (matematicas exactas, thinking `low`/`xhigh`, ejecucion de codigo Python, tool calling, vision) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Memoria unificada: 128 GB en 1 x NVIDIA DGX Spark (GB10, sm_121a); 69,4 GiB residentes en RAM con LoopDedup y 129,1 GiB totales en disco.
- Almacenamiento: NVMe recomendado para la tabla PLE de 47,7 GiB (mmap desde SSD, 0 GiB de RAM base).
- GPU: disenado especificamente para GB10 (sm_121a); no hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el checkpoint NVFP4/MXFP8 esta orientado a Blackwell sm_121.
- Despliegue: SGLang con backend `modelopt_mixed`; se requiere la receta del repositorio de sojufx (parches y tacticas FlashInfer para GB10) y el checkpoint complementario `sojufx/Agnes-3.1-Pro-DFlash2-MXFP8` para decodificacion especulativa DFlash2 con `block_size=8`.
- Latencia y throughput: prefill de 19 308 tokens en 10,97 s (1 760,2 tok/s); cache de prefijo con 99,8 % de aciertos en 3,41 s; cache KV en bf16 y contexto de 262 144 tokens.
- Cabe en consumer GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-NVFP4 (este) | 198B totales, 8,3B activos | 1M en base, 262 144 en receta DGX Spark | 70,4–84 tok/s en C1 segun carga; 150,4–160,6 tok/s en C4 | Qwen Community License 1.0 | Hugging Face, pesos cuantizados para SGLang |
| Agnes-AI/Agnes-3.1-Pro (base) | 198B totales, 8,3B activos | 1M | no disponible | no disponible en la informacion | Hugging Face |
| sojufx/Agnes-3.1-Pro-DFlash2-MXFP8 | no disponible | no disponible | Complemento especulativo de este checkpoint | no disponible en la informacion | Hugging Face |

No hay datos de benchmarks frente a otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; los n-gramas Engram pueden introducir sesgos hacia memorizacion de secuencias.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue fuera del ingles.
- Restricciones de licencia: Qwen Community License 1.0 (campo `license: other`), con terminos comunitarios que deben revisarse antes de uso comercial; el checkpoint no esta afiliado ni respaldado por Agnes AI ni por Qwen.
- Dependencia de hardware: solo se ha validado en 1 x DGX Spark GB10 (sm_121a); requiere SGLang con `modelopt_mixed`, parches de la receta y FlashInfer especifico de GB10.
- El contexto de 1M del modelo base no se alcanza en la receta medida: se opera con 262 144 tokens y cache KV en bf16.
- El rendimiento depende de la deduplicacion de capas (LoopDedup) y del mmap de la tabla PLE desde NVMe; sin esos mecanismos no cabe en 128 GB.
- La suite de calidad es de 6 pruebas del autor, no un benchmark academico; no hay resultados de MMLU, HumanEval o GSM8K.
- El modelo es un derivado cuantizado: precision reducida frente a BF16 (coseno minimo 0,9952 en expertos).

## Enlaces
- Hugging Face: https://huggingface.co/sojufx/Agnes-3.1-Pro-NVFP4
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Checkpoint especulativo: https://huggingface.co/sojufx/Agnes-3.1-Pro-DFlash2-MXFP8
- Receta para DGX Spark: https://github.com/sojufx/Agnes-3.1-Pro-NVFP4-DGX-Spark
