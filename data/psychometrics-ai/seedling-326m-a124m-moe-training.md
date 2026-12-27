# psychometrics-ai/seedling-326m-a124m-moe-training

## Resumen

seedling-326m-a124m-moe-training es un repositorio de estado de entrenamiento (checkpoint completo) del modelo seedling-326m-a124m-moe, desarrollado por psychometrics-ai dentro del proyecto Seedling, una serie de modelos pequeños orientados a experimentos de psicometría computacional y al estudio didáctico del entrenamiento de LLM. No se distribuyen aquí los pesos finales para inferencia, sino el material necesario para reanudar el entrenamiento desde el paso 76.293.

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de 326 millones de parámetros totales y 124 millones activos por token, según indica su propio identificador. Se entrenó sobre una mezcla FineWeb de aproximadamente 40.000 millones de tokens. La publicación de todo el estado de entrenamiento (pesos, estado del optimizador AdamW, posición del data loader, estado del generador aleatorio, métricas por paso, evaluaciones y resúmenes de atención) es un caso poco habitual que facilita la reproducibilidad y el análisis de la dinámica de entrenamiento.

Su relevancia reside en dos frentes: por un lado, sirve como caso de estudio reproducible de entrenamiento MoE de escala reducida; por otro, permite a investigadores inspeccionar la evolución de pérdidas, gradientes y patrones de atención a lo largo del entrenamiento. El repositorio asociado del modelo para uso en inferencia es psychometrics-ai/seedling-326m-a124m-moe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 326 M |
| Parametros activos | 124 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los archivos son de entrenamiento en PyTorch, no formatos de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas de mezcla de expertos (MoE), con 326 millones de parámetros totales y 124 millones activos por token. El repositorio contiene el estado final de entrenamiento en el paso 76.293, incluyendo los pesos del modelo, el estado del optimizador AdamW, la posición del data loader y el estado del generador de números aleatorios, lo que permite reanudar el entrenamiento de forma exacta.

El flujo de datos se construye con `tokenization.py --source fineweb-mix --tokens 40e9`, lo que indica un presupuesto de entrenamiento de aproximadamente 40.000 millones de tokens procedentes de FineWeb Mix, con versiones de dataset fijadas (pinned) para garantizar la reproducción del flujo de tokens. El repositorio de entrenamiento incluye, además del checkpoint, las configuraciones y semillas del experimento (`run/run.json`), métricas por paso de pérdida, tasa de aprendizaje, norma del gradiente y throughput (`run/metrics.jsonl`), evaluaciones de pérdida de validación cada 250 pasos con pérdida por posición y muestras de texto (`run/evals.jsonl`), resúmenes de atención cada 250 pasos (`run/attention/`) y verificaciones de conversión de cada checkpoint (`run/verification/`). No se indica en la información disponible si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación.

El código de entrenamiento y del modelo está disponible en el repositorio GitHub `mistr3ated/ai-psychometrics`, en la ruta `part2-how-llms-learn/seedling/moe`, y el manifiesto de orden de documentos y datos, compartido por todos los modelos Seedling, se encuentra en psychometrics-ai/seedling-124m-gpt2-training.

## Capacidades

- Repositorio de reanudación de entrenamiento: permite continuar el entrenamiento desde el paso 76.293 con exactitud de estado (pesos, optimizador, data loader y RNG).
- Inspección de métricas de entrenamiento: pérdida, tasa de aprendizaje, norma del gradiente y throughput por paso.
- Análisis de dinámica de atención: resúmenes de atención cada 250 pasos.
- Evaluación de validación periódica cada 250 pasos con pérdida por posición y muestras de texto.
- Verificación de conversión de checkpoints en cada paso de guardado.
- No es un repositorio de inferencia: para generar texto con el modelo se debe cargar el repositorio del modelo (psychometrics-ai/seedling-326m-a124m-moe), no este estado de entrenamiento.
- Capacidades de generación de texto, tool calling, agentes, visión o audio: no disponibles en la información proporcionada (el repositorio no documenta capacidades de inferencia).

## Casos de uso

- Reproducción de experimentos de entrenamiento MoE de escala reducida: cargar `latest.pt` en `runs/small/` y ejecutar `python training.py --size small --resume` para continuar el entrenamiento desde el paso 76.293 con el estado exacto del optimizador y del data loader.
- Estudio de la dinámica de entrenamiento: analizar `run/metrics.jsonl` para correlacionar evolución de la pérdida, tasa de aprendizaje y norma del gradiente a lo largo de 76.293 pasos.
- Análisis de atención: usar `run/attention/` para estudiar cómo evolucionan los patrones de atención cada 250 pasos y detectar cambios de régimen durante el entrenamiento.
- Investigación en psicometría computacional: el repositorio pertenece a la serie Seedling, orientada a medir y analizar propiedades de modelos pequeños con entrenamiento reproducible y datos fijados.
- Validación de pipelines de conversión de checkpoints: `run/verification/` documenta la comprobación de conversión de cada checkpoint, útil como referencia para implementar verificaciones propias.
- Base para experimentos de ajuste fino o curricula: al disponer de checkpoints intermedios y del flujo de tokens reproducible (`--source fineweb-mix --tokens 40e9`), se pueden entrenar variantes desde un punto intermedio del entrenamiento en lugar de desde cero.
- Auditoría de reproducibilidad: el conjunto de configuración, semillas, estado RNG y versiones de dataset fijadas permite replicar exactamente el entrenamiento y comprobar la consistencia de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 4,0 GB en disco e incluye pesos, estado del optimizador AdamW, data loader, RNG y registros de entrenamiento; no es un formato de inferencia cuantizado.
- VRAM estimada para reanudar entrenamiento con estado completo (pesos + optimizador AdamW + activaciones): no disponible en la información proporcionada; el tamaño del estado del optimizador suele ser varias veces el de los pesos, por lo que conviene prever espacio en GPU o en CPU según la configuración del código.
- Memoria estimada solo para cargar los pesos con `torch.load(path, weights_only=False)`: del orden de 1,3 GB en precisión de 32 bits para 326 millones de parámetros, sin contar el estado del optimizador ni las activaciones (estimación a partir del número de parámetros, no dato explícito del autor).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; un modelo de 326 millones de parámetros totales (124 millones activos) es de escala pequeña, pero el estado de entrenamiento completo puede requerir más memoria que la inferencia.
- Opciones de despliegue: no aplica para este repositorio (es un estado de entrenamiento en PyTorch); para inferencia debe usarse el repositorio del modelo psychometrics-ai/seedling-326m-a124m-moe, cuyos formatos de despliegue no se detallan en la información disponible.
- Latencia y throughput estimados: no disponibles como medidas independientes; `run/metrics.jsonl` registra el throughput por paso durante el entrenamiento.

## Comparativa con modelos similares

No se dispone de datos suficientes sobre modelos comparables en la información proporcionada (arquitecturas MoE de escala similar con estado de entrenamiento publicado). Se indica "no disponible" para los campos de parámetros, contexto, rendimiento y disponibilidad de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-326m-a124m-moe-training | 326 M totales / 124 M activos | no disponible | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio no es un modelo listo para inferencia: contiene el estado de entrenamiento, no los pesos finales para generar texto. Para usar el modelo hay que cargar psychometrics-ai/seedling-326m-a124m-moe.
- `latest.pt` se carga con `torch.load(path, weights_only=False)`, lo que implica ejecutar código Python al deserializar; solo debe cargarse desde fuentes de confianza.
- No se documentan idiomas soportados, longitud de contexto, sesgos ni tasas de alucinación en la información disponible.
- El entrenamiento parece limitado a un presupuesto de unos 40.000 millones de tokens de FineWeb Mix, lo que condiciona la calidad y cobertura lingüística del modelo resultante.
- La licencia MIT permite uso comercial y modificación, pero no implica garantías de calidad ni idoneidad para producción.
- No hay resultados de benchmarks publicados que permitan evaluar el rendimiento del modelo frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria documentada.
- El contenido de `run/attention/`, `run/evals.jsonl` y `run/verification/` no se detalla en la información disponible; conviene revisarlo antes de extraer conclusiones sobre el entrenamiento.

## Enlaces

- Repositorio de entrenamiento en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-training
- Repositorio del modelo para inferencia: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe
- Repositorio con el manifiesto de datos compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código del modelo y del entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/moe
