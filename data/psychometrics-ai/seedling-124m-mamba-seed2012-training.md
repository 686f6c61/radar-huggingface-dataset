# psychometrics-ai/seedling-124m-mamba-seed2012-training

## Resumen

`seedling-124m-mamba-seed2012-training` es un repositorio de estado de entrenamiento (checkpoint recuperable) asociado al modelo `seedling-124m-mamba-seed2012`, desarrollado por psychometrics-ai dentro de su coleccion de modelos Seedling. No es un modelo para inferencia directa, sino el conjunto de ficheros necesarios para reanudar el entrenamiento desde el paso 76.293: pesos del modelo, estado del optimizador AdamW, posicion del data-loader y estado del generador aleatorio.

El modelo base es un Mamba de 124 millones de parametros entrenado sobre un flujo de 40.000 millones de tokens derivado de `fineweb-mix`. La relevancia de esta publicacion es metodologica: expone de forma trazable la configuracion de la ejecucion (semillas 2012 y 1974), las metricas por paso, evaluaciones de validacion cada 250 pasos y comprobaciones de conversion de cada checkpoint, lo que permite reproducir o continuar el entrenamiento de forma determinista.

Se publica bajo licencia MIT, con fecha de creacion el 27 de diciembre de 2026, y esta dirigido a investigadores interesados en psicometria de modelos y en el analisis de dinamicas de entrenamiento de arquitecturas de espacio de estados (SSM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados) |
| Parametros totales | 124 millones (segun el nombre del modelo; no se detalla desglose en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio de entrenamiento en PyTorch; no se publican pesos GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`); tamano del repo 1,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba, basada en modelos de espacio de estados selectivos en lugar de la atencion cuadratica de los transformers. El entrenamiento se realizo con un tamaño "small" y un horario "dense", segun los comandos de continuacion documentados, hasta el paso 76.293. El flujo de datos se construyo con `tokenization.py --source fineweb-mix --tokens 40e9`, es decir, 40.000 millones de tokens de `fineweb-mix` con versiones de dataset fijadas (pinned), lo que permite reconstruir exactamente la secuencia de entrenamiento.

Las semillas registradas son 2012 (semilla de inicializacion) y 1974 (semillas de datos, entrenamiento y muestreo). El repositorio de estado incluye `latest.pt` con pesos y estado de AdamW, `run/run.json` con configuracion y calendario de checkpoints, `run/metrics.jsonl` con perdida, tasa de aprendizaje, norma del gradiente y throughput por paso, `run/evals.jsonl` con perdida de validacion cada 250 pasos (incluida perdida por posicion y muestras de texto), `run/attention/` con resumenes de atencion cada 250 pasos y `run/verification/` con la comprobacion de conversion de cada checkpoint. No se documenta el uso de RLHF ni DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles como tarea principal del modelo base (`pipeline: text-generation`).
- Modelado de lenguaje autoregresivo con arquitectura de espacio de estados.
- No se documentan capacidades de razonamiento explicito, matematicas o codigo en la informacion disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun el campo de idiomas.
- El repositorio de estado permite reanudar y auditar el entrenamiento, no realizar inferencia directa.

## Casos de uso

- Reanudacion exacta de entrenamiento: cargar `latest.pt` con `torch.load(path, weights_only=False)` y ejecutar `training.py` con `--resume` permite continuar desde el paso 76.293 conservando estado del optimizador, posicion del data-loader y semillas, util para interrumpir y retomar ejecuciones largas sin perdida de reproducibilidad.
- Reproduccion de experimentos: combo de `run/run.json`, semillas fijadas y datasets con versiones pinned permite reproducir la perdida y el throughput de cada paso, algo necesario para estudios de reproducibilidad en IA abierta.
- Analisis psicometrico del aprendizaje: `run/evals.jsonl` con perdida de validacion cada 250 pasos y perdida por posicion permite estudiar como varia la prediccion a lo largo de la secuencia durante el entrenamiento, relevante para investigar sesgos de posicion.
- Estudio de dinamicas de atencion en SSM: `run/attention/` con resumenes cada 250 pasos sirve para analizar la evolucion de representaciones internas a lo largo del entrenamiento en arquitecturas Mamba.
- Investigacion sobre curvas de escala: un modelo de 124M entrenado con 40.000 millones de tokens encaja en estudios comparativos frente a variantes del mismo proyecto (por ejemplo, la version GPT-2), con el mismo flujo de datos y manifiesto compartido.
- Verificacion de conversiones de checkpoint: `run/verification/` contiene comprobaciones de conversion de cada checkpoint, util como referencia para pipelines de exportacion y validacion de pesos.
- Base para comparativas de arquitecturas: al compartir el manifiesto de datos con `seedling-124m-gpt2-training`, permite contrastar Mamba frente a transformer con el mismo presupuesto de tokens y corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye metricas de entrenamiento (perdida, tasa de aprendizaje, norma del gradiente y throughput por paso) y perdida de validacion cada 250 pasos, pero no resultados de evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia geenrica para un modelo de 124M en BF16, el peso del modelo ronda unos 0,25 GB, pero el fichero `latest.pt` incluye ademas el estado de AdamW, lo que eleva el tamano del repo a 1,6 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumer: no disponible como dato explicito; por tamano de parametros, un modelo de 124M es compatible en principio con GPUs de consumer, pero no se documenta en el repositorio.
- Opciones de despliegue: el flujo documentado es PyTorch mediante `torch.load` y scripts de entrenamiento propios; no se mencionan vLLM, llama.cpp, Ollama ni TGI. No se publican pesos GGUF.
- Latencia y throughput estimados: no disponible. Se registra throughput por paso en `run/metrics.jsonl`, pero no se han extractado valores en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado en HF |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2012 | 124M | no disponible | no disponible | MIT | modelo base y este repo de estado de entrenamiento |
| seedling-124m-gpt2-training | 124M (por nombre) | no disponible | no disponible | no disponible | training repo compartido (manifiesto de datos) |
| Alternativas Mamba de 124M | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay mas datos comparativos en la informacion proporcionada. La referencia mas directa es `seedling-124m-gpt2-training`, que comparte documento orden y manifiesto de datos con esta version Mamba, lo que sugiere una comparativa directa de arquitectura dentro del mismo proyecto.

## Limitaciones y advertencias

- Este repositorio no sirve para inferencia: la model card indica explicitamente que para usar el modelo se debe cargar el repositorio del modelo, no este repositorio de estado.
- `latest.pt` debe cargarse con `torch.load(path, weights_only=False)`, lo que implica ejecucion de codigo potencialmente no seguro en el pickle; conviene cargarlo solo en entornos controlados y verificados.
- El modelo esta entrenado exclusivamente en ingles; no se documenta soporte multilingue.
- No se han publicado resultados de benchmarks ni evaluaciones de calidad, por lo que no es posible estimar fiabilidad, alucinacion o rendimiento en tareas especificas.
- No se documenta la longitud de contexto efectiva del modelo, dato necessario para planificar despliegues.
- No se documentan sesgos conocidos ni analisis de seguridad, aunque el proyecto se enmarca en psicometria, por lo que podrian existir publicaciones complementarias no recogidas aqui.
- La licencia MIT permite uso comercial y modificacion sin restricciones, pero no exime de las limitaciones tecnicas descritas.
- La fecha de creacion (27 de diciembre de 2026) y las 0 descargas y 0 likes indican una publicacion muy reciente y sin validacion comunitaria.
- El pipeline declarado (`text-generation`) corresponde al modelo base; no se confirma que el estado de entrenamiento sea utilizable directamente por `transformers` sin converter o cargar los scripts propios.

## Enlaces

- Repositorio de estado de entrenamiento en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2012-training
- Modelo base: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2012
- Repositorio de datos compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo del proyecto: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/mamba/seedling-124m-mamba-seed2012
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
