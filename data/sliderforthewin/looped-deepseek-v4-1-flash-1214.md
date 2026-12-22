# sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214

## Resumen

Looped-DeepSeek-V4.1-Flash-1214 es un adaptador de profundidad recurrente (recurrent-depth adapter) publicado por el usuario sliderforthewin sobre el modelo base DeepSeek-V4.1-Flash-1214. Su funcion es convertir el transformer congelado en un modelo "looped": en lugar de ejecutar cada capa una sola vez, el adaptador permite repetir un bloque de capas T veces (T=2 por defecto) con phase-gating y una halting-head que decide cuando detener la recursion. El objetivo es mejorar el razonamiento en tareas de codigo y agentes sin reentrenar los pesos base.

El adaptador se entreno localmente en 5,5 horas sobre un MacBook Pro M5 Max de 128 GB de memoria unificada, partiendo de la cuantizacion STQ de 2,7 bits por peso (2.7bpw) del modelo base. El autor reporta mejoras de +3,30 pp sobre el modelo stock en un conjunto de 333 tareas a 64K de contexto, y hasta 5x la tasa de aprobacion del modelo stock en Macs con cuantizacion 2,7-bit STQ en el split diagnostico disc6.

Es relevante porque demuestra que la profundidad recurrente (una tecnica de bajo coste en parametros adicionales) puede recuperar rendimiento perdido por cuantizaciones agresivas y mejorar tareas agenticas de multiples turnos, con un adaptador pequeno (repo de 0,1 GB) sobre un modelo congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador de profundidad recurrente (looped-transformer, recurrent-depth) y phase-gating; modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | no disponible (el adaptador pesa 0,1 GB; los parametros del modelo base no se detallan) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 65.536 tokens (64K) en la evaluacion reportada; el maximo nativo del modelo base no se indica |
| Tipos de cuantizacion | STQ 2,7 bits por peso (2.7bpw) en el modelo base; compatibilidad con cuantizaciones low-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (libreria mlx); el modelo base tambien se distribuye en STQ; compatibilidad con vLLM via plugin vllm_loop_next |

## Arquitectura y entrenamiento

El adaptador introduce un bucle recurrente sobre un bloque de capas del transformer congelado. En cada iteracion se aplica phase-gating para modular la contribucion de la capa repetida y una halting-head que decide si continuar o detener la recursion (configuracion T=2 por defecto, con variantes T=3+Halt evaluadas). La decodificacion contrastiva (loopcd) se usa como mecanismo auxiliar. El entrenamiento se realizo con el trainer loop_cd_vjp (backpropagacion a traves del bucle) sobre el modelo base cuantizado a 2,7 bits por peso, en 5,5 horas sobre un M5 Max de 128 GB. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion principal es que el adaptador es pequeno (0,1 GB) y se aplica sobre pesos congelados, de modo que la mejora de rendimiento proviene de la profundidad computacional adicional en tiempo de inferencia y no de reentrenar el modelo base. El autor reporta que el modo looped con phase-gate supera tanto al modelo stock sin adaptador como al mismo adaptador ejecutado sin bucle (T=1).

## Capacidades

- Generacion de texto y razonamiento de grado cientifico (GPQA Diamond: 92,42% en modo looped).
- Generacion y depuracion de codigo en competicion (LiveCodeBench 53: 92,45%; blind_lcb24: 83,33%).
- Razonamiento matematico de olimpiada (Olympiad Math 63: 95,24% fair / 60/63).
- Tareas agenticas multi-turno sobre repositorios (Agentic19: 19/19, 100%).
- Profundidad recurrente configurable (T=1, T=2, T=3 con halting-head) y decodificacion contrastiva (loopcd).
- Compatibilidad con Apple Silicon via Sushi 1.11.2 y con NVIDIA Hopper/Blackwell via plugin vLLM vllm_loop_next.
- Soporte de cuantizacion low-bit (STQ 2,7bpw) para ejecucion en memoria unificada de 128 GB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no se menciona explicitamente en la model card.

## Casos de uso

- Depuracion agentica de repositorios: el modelo alcanza 19/19 en Agentic19 en modo looped frente a 15/19 del modelo stock, con un 16,8% menos de tokens, lo que lo hace adecuado para agentes que inspeccionan y corrigen codigo en multiples turnos dentro de una ventana de 64K.
- Generacion de codigo de competicion: con 92,45% en LiveCodeBench 53 y 83,33% en blind_lcb24, puede usarse como generador de soluciones en pipelines de evaluacion o como asistente de programacion competitiva.
- Razonamiento cientifico de posgrado: GPQA Diamond al 92,42% con 844,1K tokens consumidos en 198 preguntas, util para asistentes de investigacion que requieren cadenas de razonamiento largas.
- Ejecucion local en Mac con memoria unificada: el pack STQ de 2,7 bits permite ejecutar el modelo en un M5 Max de 128 GB con Sushi 1.11.2, obteniendo 88,46% en panel26 frente al 73,08% del modelo stock, lo que habilita asistencia de codigo offline en portatiles Apple.
- Razonamiento matematico de olimpiada: 60/63 en Olympiad Math (AIME25 + HMMT26), adecuado para tutoria o generacion de soluciones paso a paso en problemas de alta dificultad.
- Despliegue en servidores NVIDIA con vLLM: el plugin vllm_loop_next permite servir el adaptador en GPUs Hopper/Blackwell con la misma logica de bucle y phase-gating, util para equipos que ya tienen infraestructura vLLM.
- Evaluacion de tecnicas de profundidad recurrente: el adaptador sirve como referencia reproducible para investigadores que quieran medir el efecto de T y del halting-head sobre un modelo congelado.

## Benchmarks y rendimiento

Resultados reportados por el autor bajo una ventana uniforme de 65.536 tokens y temperature=0.0:

| Suite (64K) | Stock 1214 (T=1) | T=1 mismo adaptador | Looped T=2 + Phase-Gate | Delta vs T=1 adaptador | Delta vs stock |
|---|---:|---:|---:|---|---|
| GPQA Diamond (198) | 91,92% | 89,39% | 92,42% | +3,03 pp, -17,9% tok | +0,51 pp, +2,9% tok |
| Agentic19 (19) | 78,95% | 78,95% | 100,0% | +21,05 pp, -33,8% tok | +21,05 pp, -16,8% tok |
| LiveCodeBench 53 | 92,45% | 88,68% | 92,45% | +3,77 pp, -27,4% tok | 0,00 pp, -0,5% tok |
| Olympiad Math 63 | 98,41% fair | 96,83% fair | 95,24% | -1,59 pp fair (+3,17 pp strict) | -3,17 pp fair (+1,59 pp strict) |
| panel26 Dev (26) | 92,31% | 88,46% | 92,31% | +3,85 pp, -0,8% tok | 0,00 pp @64K (+7,69 pp @16K) |
| blind_lcb24 (24) | 83,33% | 79,17% | 83,33% | +4,17 pp, -7,1% tok | 0,00 pp, -10,1% tok |
| Total 4 suites publicas (333) | 92,49% | 90,09% | 93,39% | +3,30 pp, -18,5% tok | +0,90 pp, -1,5% tok |
| Total 6 suites FP8 (383) | 91,91% | 89,30% | 92,69% | +3,39 pp, -15,7% tok | +0,78 pp fair, -1,0% tok |

Resultados locales en Apple Silicon con STQ 2,7bpw (Sushi 1.11.2, M5 Max 128 GB):

| Benchmark local | Stock 1214 (T=1) | T=1 mismo adaptador | Looped T=2 + Phase-Gate | Delta vs stock |
|---|---:|---:|---:|---|
| disc6 (6) | 16,67% | 50,00% | 83,33% | +66,67 pp (5,0x), -35,8% tok |
| panel26 (26) | 73,08% | 76,92% | 88,46% | +15,38 pp, -22,6% tok |

## Requisitos de hardware

- VRAM/memoria estimada: el pack STQ 2,7bpw esta disenado para ejecutarse en 128 GB de memoria unificada en Apple Silicon (M5 Max). No se indica el requisito exacto en GB para GPU NVIDIA.
- GPU recomendadas: NVIDIA Hopper y Blackwell (SM121) mediante el plugin vLLM vllm_loop_next; Apple Silicon con 128 GB o mas de memoria unificada.
- Cabe en GPU consumer: no se especifica; el modelo base en cuantizacion 2,7bpw esta orientado a Mac con memoria unificada alta, no a GPUs consumer de 24 GB.
- Opciones de despliegue: Sushi 1.11.2 (rama feat/dsv41-1214-loop-phasegate-halthead) en Apple Silicon; vLLM con el plugin vllm_loop_next en NVIDIA; el repositorio usa la libreria mlx.
- Latencia y throughput: no disponibles; solo se reportan cifras de tokens consumidos por benchmark, no de velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped DeepSeek-V4.1-Flash-1214 (este) | no disponible (adaptador 0,1 GB) | 64K evaluado | 92,69% en 6 suites FP8 (n=383) | MIT | Hugging Face, MLX/vLLM |
| DeepSeek-V4.1-Flash-1214 stock (T=1) | no disponible | 64K evaluado | 91,91% en 6 suites FP8 (n=383) | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | no disponible | 64K evaluado | 73,08% en panel26 local | no disponible | Hugging Face (beamster) |
| Looped-DeepSeek-V4.1-Flash (version 1017) | no disponible | no disponible | no disponible | no disponible | Hugging Face (sliderforthewin) |

La comparativa con modelos de otros laboratorios (Llama, Qwen, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado especificamente sobre la cuantizacion STQ 2,7bpw del modelo base; su comportamiento sobre pesos en otra precision no esta documentado.
- En Olympiad Math 63 el modo looped obtiene 95,24% fair frente al 98,41% del modelo stock, es decir, empeora en esa suite concreta.
- La evaluacion se realizo con temperature=0.0 y ventana uniforme de 64K; no se reportan resultados con sampling ni con contextos mayores.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion: no se reporta una evaluacion especifica de factualidad; al tratarse de un adaptador recurrente sobre un modelo base, el riesgo es el del modelo base, no cuantificado en la informacion disponible.
- La licencia MIT cubre el adaptador; la licencia del modelo base DeepSeek-V4.1-Flash-1214 debe verificarse por separado antes de uso comercial.
- El despliegue en NVIDIA requiere el plugin vllm_loop_next y versiones concretas de vLLM; no se especifican versiones minimas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base cuantizado STQ: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Version anterior 1017: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Blog tecnico: https://blog.tiltastech.com/projects/looped-deepseek-v41-1214-recurrent-depth/
- Trainer y plugin vLLM: https://github.com/jasontitus/mlx-stq-trainer
- Driver de evaluacion: https://github.com/jasontitus/layerstream
- Rama Sushi con phase-gate y halting-head: https://github.com/jasontitus/sushi/tree/feat/dsv41-1214-loop-phasegate-halthead
