# sliderforthewin/Looped-DeepSeek-V4.1-Flash

## Resumen

Looped-DeepSeek-V4.1-Flash es un adaptador recurrente de profundidad («looped transformer» / recurrent-depth) de aproximadamente 33 millones de parametros (~126 MiB en FP32, ~66 MB en BF16) que se acopla sobre las capas decoder centrales L24-L35 de DeepSeek-V4.1-Flash-1017 (552B de parametros totales, congelado). Lo desarrolla el usuario sliderforthewin a partir del trabajo de Jason Titus (jasontitus), y su objetivo es mejorar el razonamiento iterativo en tareas de programacion sin reentrenar el modelo base: aplica un bucle recurrente sobre un bloque de capas y una «coda» LoRA en L36-L37, manteniendo L38-L39 completamente congeladas como readout.

El adaptador introduce dos innovaciones tecnicas: un mecanismo de decodificacion contrastiva denominado LoopCD-Hidden y un esquema de cuantizacion de muy bajo bit (mxfp4 / STQ a 1,75 bpw y 2,7 bpw) orientado a Apple Silicon (via la libreria MLX y el decoder `sushi`) y a CUDA (via un plugin `vllm_loop` para vLLM con CUDA Graphs completas). Segun la model card, eleva LiveCodeBench v6 (53 problemas) de 79,2% a 84,9% con ventana de 32k y hasta 90,6% con 64k sin limite, reduciendo ademas el numero medio de tokens de razonamiento entre un 19% y un 23% (mediana -37,4%).

Es relevante ahora porque demuestra que un adaptador de ~0,006% del tamano del modelo base puede aportar mejoras medibles de precision en codigo y reducir coste de inferencia, ademas de habilitar despliegue en hardware de consumo (Apple Silicon) y en GPUs CUDA mediante vLLM, con soporte de decodificacion especulativa DSpark a 1,50x-1,58x de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (recurrent-depth) sobre decoder de DeepSeek-V4.1-Flash-1017; bucle sobre L24-L35, coda LoRA en L36-L37, readout congelado en L38-L39 |
| Parametros totales | ~33M en el adaptador (0,006% de los 552B del modelo base) |
| Parametros activos | no disponible (no es MoE el adaptador; el base es DeepSeek-V4.1-Flash) |
| Longitud de contexto | 32k y 64k evaluados en la model card (contexto nativo del base no disponible) |
| Tipos de cuantizacion | mxfp4, STQ a 1,75 bpw y 2,7 bpw (checkpoints base cuantizados); adaptador en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`entry.safetensors`, directorios `core/` y `coda/`), libreria MLX |

## Arquitectura y entrenamiento

El adaptador implementa un transformer con profundidad recurrente: en lugar de apilar mas capas, itera un bloque de 12 capas decoder (L24-L35) un numero configurable de veces (`depth=2` o `depth=3`), con un parametro de mezcla `omega` (0.0 para latencia minima, 0.3 con `ref=prev` para codigo dificil a 64k). Sobre ese bucle se anade una coda LoRA en L36-L37 y se mantiene L38-L39 congelado como capa de lectura, lo que segun el autor elimina los atascos de cierre de etiquetas think en turnos agenticos con cuantizacion de bajo bit (0/37 frente a los del checkpoint legacy R5-A) y preserva el drafter especulativo DSpark de DeepSeek a pleno rendimiento (1,50x-1,58x de aceleracion, 1,67 tokens aceptados por ronda a T=2).

El entrenamiento se realizo en 60 pasos con un esquema «Dual Progressive Margin» (checkpoint `v41-000060`), sobre el modelo base cuantizado a 1,75 bpw y 2,7 bpw (STQ). La decodificacion emplea LoopCD-Hidden, una variante de decodificacion contrastiva sobre estados ocultos que combina las salidas de las pasadas del bucle. El autor publica un kit de evaluacion reproducible de 6 brazos (`jasontitus/dsv41-loop-eval`) y un entrenador recurrente con plugin CUDA-Graph para vLLM (`jasontitus/mlx-stq-trainer`). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6, problemas Hard y Medium).
- Razonamiento iterativo con modo de pensamiento (etiquetas think), con reduccion del numero de tokens de razonamiento frente al modelo base.
- Decodificacion especulativa compatible con el drafter DSpark de DeepSeek (1,50x-1,58x de speedup).
- Soporte de despliegue en vLLM con CUDA Graphs completas (`FULL_DECODE_ONLY`) y en Apple Silicon via MLX/sushi.
- Compatibilidad con cuantizacion de muy bajo bit (mxfp4, STQ 1,75 bpw / 2,7 bpw).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (la model card menciona uso agentico y turnos de agente).
- Vision, audio: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el adaptador mejora la precision en problemas de programacion (84,9% a 32k, 90,6% a 64k en LiveCodeBench v6) y puede integrarse en pipelines de CI/CD como paso de sintesis o reparacion de codigo, manteniendo el modelo base congelado y solo el adaptador entrenable.
- Asistentes de programacion con ventana larga: con 64k de contexto y `depth=3, omega=0.3, ref=prev` el modelo resuelve problemas de codigo dificiles que requieren razonamiento extenso, reduciendo la mediana de tokens de pensamiento un 37,4%.
- Despliegue en equipos Apple Silicon: gracias a la integracion con MLX y el decoder `sushi` (PR beamivalice/sushi#280), el modelo puede ejecutarse en Mac con cuantizacion de 1,75 bpw, adecuado para prototipado local y evaluacion sin GPU dedicada.
- Servicio de inferencia en GPU con vLLM: el plugin `vllm_loop` permite servir el modelo con CUDA Graphs completas, alcanzando 57,6 tok/s en decodificacion en frio de una secuencia y 685-1.136 tok/s en batch, adecuado para cargas de generacion de codigo en produccion.
- Agentes multi-paso: el checkpoint `v41-000060` elimina los atascos de cierre de etiquetas think en turnos agenticos con cuantizacion de bajo bit (0/37), lo que lo hace apto para bucles de agente con tool calling y razonamiento encadenado.
- Investigacion sobre adaptadores recurrentes: el kit de evaluacion de 6 brazos y los checkpoints historicos (`r5a-*`, `r4bp-*`) permiten reproducir ablaciones sobre profundidad recurrente, decodificacion contrastiva y cuantizacion de bajo bit.
- Aceleracion de inferencia con decodificacion especulativa: al mantener intacto el drafter DSpark, el adaptador se puede combinar con speculative decoding para reducir latencia en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismo motor vLLM + dsv41_loop, `--effort high`, temp=1.0, top_p=1.0, seed=42):

| Brazo | lcb53 (32k) | hard45 (32k) | lcb53 (64k) | hard45 (64k) | hard20_disjoint (64k) | Tokens medios / medianos (64k) |
|---|---:|---:|---:|---:|---:|---:|
| Stock Base (T=1, sin LoRA) | 79,2% (42/53) | 75,6% (34/45) | 88,7% (47/53) | 86,7% (39/45) | 80,0% (16/20) | 18.121 / 16.413 |
| 1-Pass Same-LoRA (T=1, LoRAs v4.1 ON) | 75,5% (40/53) | 71,1% (32/45) | 84,9% (45/53) | 82,2% (37/45) | 80,0% (16/20) | 14.852 / 10.752 |
| Anchor-Only (T=2, gs=0) | 77,4% (41/53) | 73,3% (33/45) | 83,0% (44/53) | 80,0% (36/45) | 80,0% (16/20) | 15.416 / no disponible |
| Looped v4.1 (v41-000060) | 84,9% (45/53) | no disponible en el extracto | 90,6% (48/53) | 88,9% (40/45) | 90,0% (18/20) | no disponible en el extracto |

Otros datos reportados: `Agentic19` (evaluacion agentica legacy, previa al arreglo #6) 15,8% (3/19) para Stock Base y 21,1% (4/19) para 1-Pass Same-LoRA; velocidad de decodificacion 57,6 tok/s en frio (1 secuencia) y 685-1.136 tok/s en batch; speedup DSpark 1,50x-1,58x.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa ~126 MiB en FP32 o ~66 MB en BF16, pero el modelo base DeepSeek-V4.1-Flash-1017 tiene 552B de parametros; en cuantizacion de 1,75 bpw el peso del base ronda ~120 GB, y a 2,7 bpw ~186 GB (estimacion a partir de los bpw declarados; no confirmada en la model card).
- GPU recomendadas: configuraciones multi-GPU de datacenter (H100, A100 80GB en nodos multiples) para el base a bajo bit; el autor menciona despliegue en 2x DGX Spark con TensorFold y en AMD Strix Halo con `libosmos`.
- Apple Silicon: soportado via MLX + `sushi` con cuantizacion de 1,75 bpw; la viabilidad en un Mac concreto depende de la memoria unificada disponible (no se especifica).
- GPU de consumo (RTX 4090, 24 GB): no cabe el modelo base completo ni siquiera a 1,75 bpw; no disponible como opcion practica.
- Opciones de despliegue: vLLM con plugin `vllm_loop` (CUDA Graphs completas), MLX/sushi en Apple Silicon, `libosmos` en AMD Strix Halo, TensorFold en 2x DGX Spark.
- Latencia y throughput: 57,6 tok/s en decodificacion en frio de 1 secuencia; 685-1.136 tok/s en batch (vLLM, CUDA Graphs completas); speedup DSpark 1,50x-1,58x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LiveCodeBench v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash (v41-000060) | ~33M adaptador sobre 552B base | 32k / 64k evaluados | 84,9% (32k), 90,6% (64k) | MIT | Hugging Face, MLX + vLLM |
| DeepSeek-V4.1-Flash-1017 (Stock Base) | 552B | no disponible | 79,2% (32k), 88,7% (64k) | no disponible en la informacion | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | 552B cuantizado 1,75 bpw | no disponible | no disponible | no disponible en la informacion | Hugging Face (beamster) |
| DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw | 552B cuantizado 2,7 bpw | no disponible | no disponible | no disponible en la informacion | Hugging Face (beamster) |

No se dispone de datos de benchmarks de otros modelos de la misma categoria (adaptadores recurrentes sobre modelos de codigo) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador depende completamente del modelo base DeepSeek-V4.1-Flash-1017 y de sus checkpoints cuantizados de beamster; no es un modelo autonomo.
- Los resultados de benchmarks son del propio autor y se han obtenido con un stack concreto (vLLM + dsv41_loop, CUDA Graphs completas, `--effort high`, temp=1.0, seed=42); la reproducibilidad fuera de ese entorno no esta garantizada.
- El checkpoint legacy `r5a-*` presenta atascos de cierre de etiquetas think con cuantizacion de bajo bit en turnos agenticos; la model card recomienda no usarlo en produccion.
- El resultado `Agentic19` citado (21,1% para 1-Pass Same-LoRA) proviene de un harness previo al arreglo #6 y esta marcado como roto por el propio autor; no debe tomarse como referencia.
- La cuantizacion a 1,75 bpw y 2,7 bpw introduce perdida de precision; los datos de benchmarks a 32k/64k se han medido en «Full-Precision» segun la model card, por lo que el rendimiento real en bajo bit puede diferir.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de programacion.
- Licencia MIT del adaptador: permisiva para uso comercial, pero el uso del modelo base queda sujeto a la licencia de DeepSeek-V4.1-Flash-1017, no disponible en la informacion proporcionada.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El repositorio tiene 0 descargas y 42 likes en el momento de la consulta; es un proyecto de investigacion reciente (creado el 2026-12-02) sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint cuantizado 1,75 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Checkpoint cuantizado 2,7 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Blog tecnico: https://blog.tiltastech.com/projects/looped-deepseek-v41-recurrent-depth/
- Kit de evaluacion: https://github.com/jasontitus/dsv41-loop-eval
- Entrenador y plugin vLLM: https://github.com/jasontitus/mlx-stq-trainer
- Integracion sushi (PR): https://github.com/beamivalice/sushi/pull/280
- Issue sobre atascos en bajo bit: https://github.com/jasontitus/dsv41-loop-eval/issues/3
- Paper referenciado: arXiv:2610.02185
