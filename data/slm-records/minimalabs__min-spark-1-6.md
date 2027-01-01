# SLM-Records/MinimaLabs__min-spark-1.6

## Resumen

min-spark 1.6 es un modelo de lenguaje de 9,96 millones de parametros desarrollado por MinimaLabs, publicado en el Hub bajo el espacio de nombres SLM-Records. Su rasgo distintivo es una arquitectura "looped": un bloque de preludio, un nucleo de cinco bloques transformer compartidos que se ejecutan entre dos y cuatro veces en bucle y un bloque de coda, con un adaptador LoRA independiente por cada pasada sobre todas las proyecciones de los bloques compartidos. El modelo expone niveles de esfuerzo (low, medium, high) que ajustan el numero de pasadas por el nucleo, en lugar de un presupuesto de tokens de razonamiento como en los modelos grandes.

El modelo se entrena desde cero con 20.000 millones de tokens, mas una fase previa de calentamiento por superposicion que lee 28.300 millones de tokens con el coste computacional de 3.500 millones. Segun la model card, encabeza la Open SLM Leaderboard en el tramo de modelos por debajo de 10 millones de parametros con un Intelligence Index de 11,08, por delante de ForgePlex-M2.1-10M (10,70) y de su predecesor min-spark 1.5 (9,79). Es relevante para quienes investigan modelos sub-10M, arquitecturas con compartimiento de pesos y tecnicas de entrenamiento de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con nucleo compartido en bucle: preludio, 5 bloques transformer compartidos ejecutados 2-4 veces, coda; LoRA por pasada en cada proyeccion de los bloques compartidos (rango 33) |
| Parametros totales | 9.956.756 |
| Parametros activos | no disponible (no es MoE; los parametros usados por token varian segun el nivel de esfuerzo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

min-spark 1.6 hereda la arquitectura de min-spark 1.5: un bloque de preludio, cinco bloques transformer compartidos que se recorren entre dos y cuatro veces y un bloque de coda. Cada pasada por los bloques compartidos usa su propio adaptador LoRA en todas las proyecciones. El unico cambio arquitectonico respecto a la version 1.5 es el rango de los adaptadores, que sube de 24 a 33; eso anade 0,6 millones de parametros y el rango 33 es el maximo que mantiene el total por debajo de 10 millones. Los niveles de esfuerzo `low`, `medium` (por defecto) y `high` corresponden a 2, 3 y 4 pasadas por el nucleo, respectivamente.

El entrenamiento se realizo desde cero en cuatro fases: emparejamiento de corchetes (96 pasos, 25 millones de tokens sinteticos de corchetes anidados), calentamiento por superposicion (13.500 pasos, 28.300 millones de tokens de Nemotron-ClimbMix, prediciendo el siguiente grupo de 8 tokens ignorando su orden), fase estable (61.152 pasos, 16.000 millones de tokens a tasa de aprendizaje completa) y fase de decaimiento (15.052 pasos, 3.900 millones de tokens con la tasa bajando al 10%). En total, 89.800 pasos con 512 secuencias de 512 tokens, en bf16 con autocast y optimizadores Muon (matrices, lr 0,01) mas NAdamW para el resto de parametros. La perdida en held-out cae de 3,07 tras los primeros 1.000 millones de tokens a 2,87 al final. El calentamiento sigue el metodo Token-Superposition Training de Peng, Gigant y Quesnelle (arXiv:2605.06546), cuyo modelo mas pequeno tiene 270M de parametros; la model card advierte de que no se hizo una comparacion controlada del beneficio de esta fase. Ademas de ClimbMix, la mezcla de datos incluye IFM/TxT360-v2, smollm-corpus, dclm-baseline-1.0, OpenMathInstruct-2 y dolma3_dolmino_mix-100B-1025.

## Capacidades

- Generacion de texto autoregresiva en ingles, con prediccion de siguiente token.
- Niveles de esfuerzo configurables (`effort="low"|"medium"|"high"`) que determinan el numero de pasadas por el nucleo compartido; `high` es experimental, una pasada mas de las usadas en entrenamiento, y obtiene la mejor puntuacion en ArithMark-3.
- Razonamiento aritmetico basico (evaluado con ArithMark-3).
- Resolucion de tareas de conocimiento comun y sentido comun de opcion multiple (ARC-Easy, ARC-Challenge, HellaSwag, PIQA).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con tokens de pensamiento.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion de arquitecturas con compartimiento de pesos: el modelo sirve como banco de pruebas barato para estudiar el efecto del numero de pasadas (2 frente a 3 frente a 4) sobre la calidad, sin necesidad de reentrenar. Es adecuado por su tamano sub-10M y su diseno looped explicito.
- Experimentos de destilacion y aprendizaje curricular: su fase de calentamiento por superposicion documentada y reproducible permite comparar metodologias de entrenamiento con coste de GPU de un solo consumidor.
- Pruebas de infraestructura de inferencia: al ser un modelo diminuto con codigo remoto y parametro `effort` en `generate()`, resulta util para validar pipelines de transformers, scripts de generacion y despliegues sin consumir recursos significativos.
- Educacion y demostraciones didacticas: permite ilustrar en clase o talleres como un modelo de 9,96M de parametros procesa texto, que capacidades adquiere con 20.000 millones de tokens y donde falla, con tiempos de ejecucion muy cortos.
- Evaluacion comparativa de modelos pequenos: integrable en suites de evaluacion tipo lm-eval 0.4.12 junto a ForgePlex-M2.1-10M o heron1i-flash-lite para estudios de escalado en el tramo sub-10M.
- Generacion de texto de bajo coste en entornos de recursos limitados: completado rapido con `effort="low"` para prototipos de texto en ingles donde la calidad exacta no es critica (por ejemplo, generacion de continuaciones en pruebas A/B de interfaz), aprovechando que cabe en memoria de CPU o GPU de gama baja.

## Benchmarks y rendimiento

Todos los resultados son zero-shot y normalizados por longitud. ARC, HellaSwag y PIQA se evaluaron con lm-eval 0.4.12; ArithMark-3 con su script oficial. min-spark 1.6 se puntua en el mejor nivel de esfuerzo para cada tarea.

| Modelo | Parametros | Tokens de entrenamiento | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | ArithMark-3 |
|-------|--------|-----------------|----------|---------------|-----------|------|-------------|
| min-spark 1.6 | 9,96M | 20B + 28B calentamiento | 38,30% | 22,44% | 28,52% | 59,14% | 36,90% |
| ForgePlex-M2.1-10M | 9,99M | no disponible | 36,45% | 22,87% | 29,09% | 59,14% | 35,50% |
| heron1i-flash-lite | 9,92M | 24B | 36,20% | 24,15% | 28,36% | 58,54% | 35,60% |
| min-spark 1.5 | 9,36M | 2,0B | 38,64% | 23,55% | 28,27% | 57,34% | 34,90% |
| GPT-S3-3M | 2,97M | 26,5B | 34,76% | 23,12% | 27,68% | 57,02% | 39,10% |

Desglose por nivel de esfuerzo de min-spark 1.6:

| Esfuerzo | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | ArithMark-3 |
|--------|----------|---------------|-----------|------|-------------|
| low | 37,50% | 22,44% | 28,52% | 58,60% | 35,90% |
| medium | 38,30% | 21,67% | 28,24% | 59,14% | 36,00% |
| high | 37,63% | 22,01% | 28,48% | 58,65% | 36,90% |
| mejor por tarea | 38,30% | 22,44% | 28,52% | 59,14% | 36,90% |

Intelligence Index en la Open SLM Leaderboard: 11,08 (el mayor del tramo sub-10M, segun la model card).

## Requisitos de hardware

- VRAM estimada: con 9,96M de parametros (unos 20 MB en bf16/fp16 y unos 10 MB en int8), el modelo cabe sobradamente en cualquier GPU o incluso en CPU; el cuello de botella es el codigo remoto y el bucle de pasadas, no la memoria.
- GPUs recomendadas: cualquier GPU moderna con CUDA; no se requiere A100, H100 ni RTX 4090. El ejemplo oficial usa `.to("cuda")` sin requisitos especiales.
- Cabe en GPU de consumo y tambien en CPU; no hay datos de latencia ni throughput publicados.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (unico metodo documentado), API `pipeline` con parametro `effort` y script incluido `generate.py` (`python generate.py -p "..." -e medium`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Precision de entrenamiento: bf16 con autocast; no se documentan recetas de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | Contexto | Intelligence Index (Open SLM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| min-spark 1.6 | 9,96M | 20B + 28B calentamiento | no disponible | 11,08 | Apache 2.0 | Hugging Face (SLM-Records) |
| ForgePlex-M2.1-10M | 9,99M | no disponible | no disponible | 10,70 | no disponible | Hugging Face (ForgeWorks) |
| heron1i-flash-lite | 9,92M | 24B | no disponible | no disponible | no disponible | Hugging Face (Heronetic) |
| min-spark 1.5 | 9,36M | 2,0B | no disponible | 9,79 | no disponible | Hugging Face (MinimaLabs) |
| GPT-S3-3M | 2,97M | 26,5B | no disponible | no disponible | no disponible | Hugging Face (AxiomicLabs) |

## Limitaciones y advertencias

- Rendimiento absoluto bajo: 22,44% en ARC-Challenge y 28,52% en HellaSwag son cifras cercanas o por debajo del azar en tareas de opcion multiple; no es adecuado para uso en produccion donde se espere precision factual.
- Solo ingles: no hay soporte multilingue documentado, y en particular no hay evaluacion en castellano.
- No se han evaluado capacidades de codigo, tool calling, razonamiento multi-paso ni agentes; no hay evidencia de que las soporte.
- Riesgo alto de alucinacion por el tamano del modelo y la ausencia de alineamiento documentado (no se menciona RLHF ni DPO; la model card solo describe preentrenamiento y las fases de datos).
- El nivel de esfuerzo `high` (4 pasadas) es experimental, una pasada mas de las vistas en entrenamiento, y puede degradar tareas que no sean ArithMark-3 (por ejemplo, ARC-Challenge baja a 22,01% frente a 22,44% en `low`).
- La fase de calentamiento por superposicion no cuenta con comparacion controlada, segun admite el autor; no se puede atribuir a esta tecnica una mejora concreta.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del autor; hay que auditar ese codigo antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un lanzamiento muy reciente (creado y actualizado el 2026-12-31) sin validacion independiente de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el codigo remoto y los datos de entrenamiento (con sus propias licencias, que no se detallan aqui) deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/MinimaLabs__min-spark-1.6
- Modelo predecesor: https://huggingface.co/MinimaLabs/min-spark-1.5
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-3.0
- Paper de Token-Superposition Training: https://arxiv.org/abs/2605.06546
- ForgePlex-M2.1-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M
- heron1i-flash-lite: https://huggingface.co/Heronetic/heron1i-flash-lite
- GPT-S3-3M: https://huggingface.co/AxiomicLabs/GPT-S3-3M
