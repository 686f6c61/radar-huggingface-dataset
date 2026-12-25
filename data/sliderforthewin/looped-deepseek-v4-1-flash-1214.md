# sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214

## Resumen

Looped-DeepSeek-V4.1-Flash-1214 es un adaptador de profundidad recurrente (recurrent-depth loop adapter) desarrollado por el usuario de Hugging Face sliderforthewin sobre el modelo congelado DeepSeek-V4.1-Flash-1214. La idea central es ejecutar el mismo bloque de capas del modelo base dos veces (T=2) con un mecanismo de phase-gating y una cabeza de halting, de modo que el modelo gasta mas computo por token sin aumentar el numero de parametros y sin reentrenar los pesos base. Se distribuye como adaptador sobre una version ya cuantizada a 2,7 bits STQ del modelo base (beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw) y soporta los backends MLX (Apple Silicon) y vLLM (CUDA, Hopper/Blackwell).

El autor reporta que el adaptador se entreno localmente en 5,5 horas sobre un MacBook Pro M5 Max de 128 GB y que, con un techo uniforme de 64K tokens, mejora la precision del modelo base sin adaptador en 383 tareas (91,91% a 92,69%) reduciendo el numero de tokens generados un 1,0%. Frente a la misma arquitectura en bucle desactivado (T=1), la mejora es de +3,39 puntos porcentuales con un 15,7% menos de tokens. Destaca especialmente en depuracion de repositorios multi-turno (Agentic19: 19/19, 100%) y en el split diagnostico dificil de cuantizacion local (de 16,67% a 83,33%).

Es relevante porque propone una via barata de escalar el computo de inferencia en modelos ya desplegados y cuantizados, compatible con hardware de consumo Apple Silicon, y porque publica todas las trazas de entrenamiento y evaluacion. La model card disponible esta truncada y no incluye detalles de arquitectura interna (numero de capas, dimensiones, ventana nativa), por lo que varios campos de especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad (looped-transformer) con phase-gating y halting head; adaptador sobre DeepSeek-V4.1-Flash-1214 congelado |
| Parametros totales | no disponible (adaptador; repositorio de 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K) usados como techo uniforme en evaluacion; ventana nativa del base no disponible |
| Tipos de cuantizacion | 2,7 bits STQ (Sushi); soporte de low-bit quantization |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (libreria mlx); plugin vLLM para CUDA; STQ de Sushi |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente: el bloque del transformer base se ejecuta dos veces (T=2) reutilizando los mismos pesos, con un mecanismo de phase-gating que modula la contribucion de cada iteracion y una cabeza de halting que decide cuando detener la recursion. Los pesos base (DeepSeek-V4.1-Flash-1214, en su version STQ de 2,7 bits) permanecen congelados; solo se entrenan los modulos del adaptador. El autor describe un metodo de decodificacion contrastiva asociado ("loopcd") y un entrenador recurrente con VJP (loop_cd_vjp) para propagar gradientes a traves de las iteraciones.

El entrenamiento se realizo localmente en 5,5 horas sobre un unico MacBook Pro M5 Max de 128 GB, con un dataset de trazas propio (sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214-Traces) que incluye recibos de descontaminacion y evaluacion. En la informacion disponible no se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La evaluacion se hizo con temperatura 0,0 y ventana identica de 65.536 tokens entre las tres variantes (stock T=1, mismo adaptador T=1 y adaptador en bucle T=2 + phase-gate) para aislar el efecto de la recursion.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench, blind_lcb24).
- Depuracion y resolucion de tareas de repositorio en multiples turnos (Agentic19, 19/19).
- Razonamiento cientifico de posgrado (GPQA Diamond, 92,42%).
- Razonamiento matematico de olimpiada (AIME25 + HMMT26).
- Inferencia con control de computo por token mediante recurrencia configurable (T=1, T=2, T=3 con halting).
- Halting adaptativo para reducir tokens generados en tareas faciles.
- Compatibilidad con vLLM en GPU Hopper/Blackwell y con MLX en Apple Silicon.
- Ejecucion sobre pesos cuantizados a 2,7 bits STQ en Mac con 128 GB de memoria unificada.
- Soporte de tool calling y agentes multietapa: no confirmado explicitamente en la informacion disponible, aunque las tareas Agentic19 implican flujos multi-turno.

## Casos de uso

- Depuracion de repositorios en produccion: el adaptador eleva Agentic19 a 19/19 con un 33,8% menos de tokens frente al mismo adaptador sin bucle, lo que lo hace adecuado para tareas de arreglo de codigo en CI donde el numero de turnos es elevado.
- Evaluacion de codigo en entornos restringidos: con 64K de contexto y 2,7 bits STQ puede ejecutarse en un MacBook con memoria unificada, sirviendo para revision de parches sin depender de la nube.
- Inferencia local para programacion competitiva: LiveCodeBench a 92,45% con un 27,4% menos de tokens que la version sin bucle; util como asistente offline de preparacion de concursos.
- Agentes autonomos con presupuesto de tokens ajustado: la cabeza de halting y el phase-gating reducen un 31,7% de errores relativos en el total de 383 tareas, lo que disminuye el coste de reintentos en pipelines agenticos.
- Razonamiento cientifico de dominio (GPQA): util en entornos de investigacion que requieren ejecucion local y trazabilidad completa de las trazas, disponibles en el dataset publicado.
- Servicio de inferencia sobre vLLM a escala: al ser un adaptador sobre modelo base congelado, un operador puede mantener pesos base cargados y aplicar la recursion como capa de computo adicional; el plugin vllm_loop_next esta publicado.
- Ensayos de matematica de competicion: el autor reporta mejoras en el criterio estricto (+3,17 pp frente a T=1), aplicable a pipelines de evaluacion de razonamiento formal.

## Benchmarks y rendimiento

Los benchmarks se ejecutaron a temperature=0.0 con techo uniforme de 65.536 tokens (FP8 en la nube) y un split local STQ en Mac.

| Benchmark | Stock 1214 (T=1) | Mismo adaptador (T=1) | Looped 1214 (T=2 + Phase-Gate) |
|---|---:|---:|---:|
| GPQA Diamond (198) | 91,92% | 89,39% | 92,42% |
| Agentic19 (19) | 78,95% | 78,95% | 100% |
| LiveCodeBench 53 | 92,45% | 88,68% | 92,45% |
| Olympiad Math 63 (fair) | 98,41% | 96,83% | 95,24% |
| panel26 Dev | 92,31% | 88,46% | 92,31% |
| blind_lcb24 | 83,33% | 79,17% | 83,33% |
| Total 6 suites FP8 (n=383) | 91,91% | 89,30% | 92,69% |
| disc6 (STQ local) | 16,67% | 50,00% | 83,33% |
| panel26 (STQ local) | 73,08% | 76,92% | 88,46% |

Consumo de tokens, total de 383 tareas: stock 2.197,4K; adaptador T=1 2.577,9K; looped T=2 2.174,4K (-15,7% frente a T=1, -1,0% frente a stock).

## Requisitos de hardware

- VRAM / memoria unificada: el repositorio del adaptador ocupa 0,1 GB; el modelo base STQ de 2,7 bits cabe en los 128 GB de un M5 Max. Requisitos exactos del modelo base no disponibles en la informacion.
- GPU recomendadas: Apple Silicon con MLX (validado en M5 Max de 128 GB); NVIDIA Hopper, Blackwell y SM121 con el plugin vLLM vllm_loop_next.
- ¿Cabe en GPU de consumo? No hay datos de RTX 4090 ni de tarjetas consumer CUDA en la informacion disponible; la evidencia empirica es sobre hardware Apple Silicon de gama alta.
- Despliegue: MLX y Sushi 1.11.2 en Apple Silicon; vLLM con plugin vllm_loop_next en CUDA; el trainer recurrente es jasontitus/mlx-stq-trainer y el driver de evaluacion es jasontitus/layerstream.
- Latencia y throughput: no disponible. El coste computacional aumenta con T (dos pasadas del bloque base) compensado por la reduccion de tokens generados (hasta -33,8% en Agentic19, -21,1% en panel26 local).
- Tiempo de entrenamiento: 5,5 horas sobre un M5 Max de 128 GB.

## Comparativa con modelos similares

| Version | Parametros | Contexto evaluado | Total 6 suites (n=383) | Tokens | Licencia |
|---|---|---|---|---|---|
| Looped 1214 (T=2 + Phase-Gate) | Adaptador sobre base congelado | 65.536 | 92,69% | 2.174,4K | MIT |
| Adaptador unlooped (T=1) | Igual, sin bucle | 65.536 | 89,30% | 2.577,9K | MIT |
| Stock DeepSeek-V4.1-Flash-1214 (T=1) | Base | 65.536 | 91,91% | 2.197,4K | no disponible |
| panel26 local STQ (looped) | Mismo adaptador en 2,7 bpw | 65.536 | 88,46% | 111,7K | MIT |

La comparativa relevante es contra el propio modelo base y su version sin bucle; no se aportan datos de modelos externos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- La model card disponible esta truncada: no se publican parametros, ventana nativa, idiomas, ni detalles de arquitectura interna en el texto extraido.
- Solo se evalua con DeepSeek-V4.1-Flash-1214 congelado y su cuantizacion STQ 2,7 bpw; no hay garantias de que el adaptador transfiera a otras cuantizaciones o a pesos completos.
- En Olympiad Math el resultado en criterio "fair" empeora (-3,17 pp frente al stock), aunque mejora en "strict"; conviene no extrapolar a tareas matematicas sin revisar la definicion de metrica.
- La cuantizacion a 2,7 bits introduce degradacion sustancial en el modelo base (panel26 local 73,08% frente a 92,31% en FP8); el adaptador recupera parte pero no todo.
- Las ganancias dependen de configurar el bucle (T=2, T=3 + halting, phase-gate); el comportamiento por defecto del backend puede no activarlos.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Licencia MIT; sin restricciones conocidas para uso comercial, aunque el modelo base tiene su propia licencia no disponible en la informacion.
- Repositorio recien creado (0 descargas, 0 likes) y sin revision externa; el codigo asociado (mlx-stq-trainer, layerstream, fork de sushi) es experimental.
- Latencia real y throughput no publicados; el coste de T=2 duplica pasadas del bloque base y solo se compensa en tareas con generacion larga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214
- Dataset de trazas: https://huggingface.co/datasets/sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214-Traces
- Release anterior (Looped-DeepSeek-V4.1-Flash): https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Blog tecnico (arquitectura y resultados): https://blog.tiltastech.com/projects/looped-deepseek-v41-1214-recurrent-depth/
- Entrenador recurrente MLX: https://github.com/jasontitus/mlx-stq-trainer
- Driver de entrenamiento y evaluacion vLLM: https://github.com/jasontitus/layerstream
- Rama de Sushi con phase-gate y halting head: https://github.com/jasontitus/sushi/tree/feat/dsv41-1214-loop-phasegate-halthead
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (no se proporciona URL directa en la informacion)
- Modelo base cuantizado: beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw (no se proporciona URL directa en la informacion)
