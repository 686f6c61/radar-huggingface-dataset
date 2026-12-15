# riaandebeer/SELVEDGE

## Resumen

SELVEDGE es un proyecto de investigación experimental publicado por el usuario riaandebeer en Hugging Face, no un modelo base convencional listo para producción. Su objetivo es estudiar si es posible obtener cómputo neuronal útil pagando en bytes de almacenamiento en lugar de FLOPs, con un techo duro de 1.000.000.000 de parámetros aprendidos únicos por token de salida y un sustrato de almacenamiento que puede residir en NVMe, RAM de host o VRAM.

La model card documenta sobre todo resultados negativos reproducibles: la omisión estática de grupos completos de parámetros produce una caída brusca de calidad, y la selección post-hoc por token no escapa de ese problema. También describe infraestructura de medición (oráculo docente con hash, contabilidad exacta, reconstrucción de shards de checkpoints Qwen3-0.6B y Qwen3-1.7B, simulador de ejecución y runtime de inferencia en CPU).

La rama entrenada T2 se evaluó con cinco brazos (adaptador denso D, memoria hasheada M, especialistas enrutados X, híbrido ingenuo H e híbrido dirigido por error H*) partiendo de un núcleo congelado Qwen3-0.6B. El repo ocupa 0,6 GB y no incluye pesos de un modelo entrenado listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo final; el proyecto trabaja sobre checkpoints Qwen3-0.6B y Qwen3-1.7B con mecanismos de selección y ejecución dispersa |
| Parametros totales | No disponible (techo declarado de 1.000.000.000 parámetros aprendidos únicos activos por token de salida) |
| Parametros activos | Hasta 1.000.000.000 por token (presupuesto duro declarado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (según tags del repo); tamaño del repo 0,6 GB |

## Arquitectura y entrenamiento

El proyecto explora una arquitectura de selección y ejecución causalmente disponible y con coste físico explícito, con el sustrato de parámetros almacenado en NVMe, RAM de host o VRAM. La pregunta científica se plantea de forma falsable: si un camino de selección aprendido supera la frontera de calidad, parámetros activos, bytes por token y latencia que ya alcanzan la inferencia dispersa post-hoc y el offloading.

El entrenamiento documentado corresponde al piloto T2, con cinco brazos entrenados desde un núcleo congelado Qwen3-0.6B, un presupuesto y una semilla, evaluados con un instrumento registrado de siguiente token (KL, NLL y top-1 frente al docente) y con una suite de tareas verificadas. La regla registrada se disparó contra el enrutado dirigido por error (K15/K16) y contra X (K18) por una regresión de KL agrupada que violaba el margen de no regresión. También se describe una etapa WS19 stage-2b con destilación completa ponderada en matemáticas de 20M de tokens y 9.765 pasos.

## Capacidades

- Generación de texto y evaluación de siguiente token frente a un docente congelado (Qwen3-0.6B).
- Evaluación en tareas verificadas mediante una suite en Rust con comprobador acotado y CIs estratificados por categoría.
- Medición de matemáticas y conocimiento en los hitos de la etapa WS19 (GSM8K, Minerva Math500, MMLU, MMLU-Pro).
- Infraestructura de contabilidad exacta y reconstrucción bit a bit de shards de checkpoints Qwen3.
- Runtime de inferencia en CPU con testigo por token y fila de contabilidad.
- Simulador de ejecución guiado por trazas, calibrado con mediciones reales.
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Investigación sobre inferencia dispersa: el repositorio permite reproducir los resultados negativos de omisión estática y selección post-hoc por token, útil para grupos que quieran validar o refutar mecanismos de selección antes de invertir en entrenamiento.
- Evaluación de mecanismos de enrutamiento: los cinco brazos T2 (D, M, X, H, H*) sirven como referencia para comparar adaptadores densos, memoria hasheada y especialistas enrutados bajo un mismo presupuesto y semilla.
- Auditoría de contabilidad de parámetros: la infraestructura de contabilidad exacta y reconstrucción de shards permite verificar cuántos parámetros únicos se activan realmente por token en checkpoints Qwen3.
- Simulación de sistemas con offloading: el simulador calibrado con mediciones de RAM de host y NVMe permite estimar latencia y bytes movidos antes de desplegar un sistema real.
- Benchmarking de matemáticas y conocimiento: los hitos m5, m10 y m20 de WS19 ofrecen cifras de GSM8K, Minerva Math500, MMLU y MMLU-Pro para seguir la evolución de la destilación.
- Desarrollo de runtimes de inferencia en CPU: el runtime con testigo por token puede usarse como base para prototipos de ejecución controlada y reproducible.

## Benchmarks y rendimiento

Resultados publicados en la model card para la etapa WS19 stage-2b (destilación completa ponderada en matemáticas, 20M de tokens, 9.765 pasos):

| Hito | Tokens / pasos | GSM8K (strict) | Minerva Math500 (math_verify) | MMLU | MMLU-Pro |
|---|---|---|---|---|---|
| m5 | 4.999.168 / 2.441 | 29,5 % | 12,8 % | 46,0 % | 18,1 % |
| m10 | 9.998.336 / 4.882 | 37,1 % | 14,2 % | 46,6 % | 18,3 % |
| m20 | 19.998.720 / 9.765 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks del modelo SELVEDGE como tal en la información disponible; las cifras anteriores corresponden a los hitos de la etapa de destilación sobre el núcleo Qwen3-0.6B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el proyecto contempla sustratos en NVMe, RAM de host y VRAM, con un techo de 1.000.000.000 de parámetros activos por token.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime de inferencia en CPU propio del proyecto; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; existen mediciones de líneas base de RAM de host y NVMe con varianza de tres repeticiones, pero no cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SELVEDGE | Techo de 1.000.000.000 activos por token; sustrato mayor | No disponible | Resultados negativos en selección; hitos WS19 sobre Qwen3-0.6B | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen3-0.6B | 0,6B | No disponible | Núcleo docente congelado del proyecto | No disponible | Usado como base en el repo |
| Qwen3-1.7B | 1,7B | No disponible | Checkpoint usado para contabilidad y reconstrucción de shards | No disponible | Usado como base en el repo |

No se dispone de comparativas con modelos de la misma categoría (selección dispersa aprendida con coste físico) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado listo para uso general; es un proyecto de investigación con resultados mayoritariamente negativos.
- La omisión estática de grupos completos de parámetros produce una caída brusca de calidad, por debajo de los umbrales aceptables registrados.
- La selección post-hoc por token no supera ese problema; los selectores con mejor puntuación leen todos los canales de gate/up y no son físicamente conformes.
- El brazo X mostró una ganancia en el compuesto primario acompañada de una regresión de KL agrupada que violaba el margen de no regresión registrado.
- La licencia no está declarada, por lo que no se puede asumir uso comercial.
- No hay información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto.
- El repo tiene 0 descargas y 0 likes, y no se ha validado externamente.
- Las cifras de benchmarks corresponden a hitos intermedios de destilación, no a un modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/SELVEDGE
- Documentación referenciada en la model card (rutas dentro del repo): `docs/PROGRAM-PLAN.md`, `docs/ARCHITECTURE.md`, `docs/SHARD-FORMAT.md`, `docs/STORAGE.md`, `docs/SIMULATOR.md`, `docs/RUNTIME.md`, `docs/CAPABILITY-COURT.md`, `docs/EXPERIMENT-CONTRACT.md`, `docs/MODELS.md`, `docs/TRAINING.md`, `docs/M2-CORRECTION.md`
- Resultados referenciados en la model card: `results/M1-FRONTIER.md`, `results/M2-SELECTORS.md`, `results/REPORT.md`, `results/t2/pilot-state.json`, `results/stage2/runs/s50-bar-20m-lr1e-5`
- Scripts referenciados: `scripts/status_consistency.py`
