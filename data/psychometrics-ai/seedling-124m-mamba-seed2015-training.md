# psychometrics-ai/seedling-124m-mamba-seed2015-training

## Resumen

Repositorio de estado de entrenamiento (training state) del modelo seedling-124m-mamba-seed2015, desarrollado por psychometrics-ai dentro de su familia de modelos Seedling orientados a estudios de psicometria de modelos de lenguaje. No contiene pesos listos para inferencia: contiene `latest.pt`, el estado final del entrenamiento en el paso 76.293, con pesos del modelo, estado del optimizador AdamW, posicion del data loader y estado del generador aleatorio, ademas de los registros de configuracion, metricas, evaluaciones y comprobaciones de conversion.

El modelo base es un Mamba de 124 millones de parametros entrenado sobre una mezcla de FineWeb (fineweb-mix) con un presupuesto operativo de 40.000 millones de tokens segun el script de tokenizacion documentado. La arquitectura Mamba (modelo de espacio de estados selectivo) es relevante porque ofrece coste de inferencia y memoria lineales con la longitud de secuencia, en lugar del coste cuadratico de la atencion estandar, lo que la convierte en una alternativa estudiada frente a transformers para contextos largos.

Este repositorio es util para reproducibilidad y para continuar el entrenamiento desde el paso exacto en que se detuvo, no para desplegar el modelo: la model card indica explicitamente que para usar el modelo hay que cargar el repositorio del modelo base. La semilla del experimento (2015) y las metricas por paso permiten reproducir curvas de entrenamiento y analizar estabilidad del optimizador en una arquitectura SSM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state space model selectivo), segun el nombre del repositorio |
| Parametros totales | 124 millones (aprox., segun el nombre del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

La ficha del repositorio identifica un modelo Mamba de 124 millones de parametros. Mamba es una arquitectura de espacio de estados selectivo que sustituye la atencion por una recurrencia con parametrizacion dependiente de la entrada, con coste lineal en la longitud de secuencia durante el entrenamiento y la inferencia. El repositorio de estado confirma el uso de AdamW como optimizador (se guarda su estado completo) y de un data loader con posicion y estado aleatorio persistidos, lo que permite reanudar el entrenamiento sin deriva.

El entrenamiento se realizo sobre un flujo de tokens construido a partir de `fineweb-mix` con un presupuesto objetivo de 40.000 millones de tokens (40e9) segun el comando documentado `python tokenization.py --source fineweb-mix --tokens 40e9`. Los datos se leen con versiones fijadas de los datasets, de modo que el flujo es reproducible. El estado guardado corresponde al paso 76.293; los registros incluyen perdida de entrenamiento, tasa de aprendizaje, norma del gradiente y throughput por paso (`run/metrics.jsonl`), perdida de validacion cada 250 pasos con desglose por posicion y muestras de texto (`run/evals.jsonl`), resumenes de atencion cada 250 pasos y una comprobacion de conversion de cada checkpoint. No se documenta en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline declarado: text-generation).
- Reanudacion exacta del entrenamiento: pesos, optimizador AdamW, posicion del data loader y estado RNG.
- Trazabilidad experimental completa: semillas de inicializacion y de datos fijadas (init-seed 2015, data-seed/train-seed/sample-seed 1974), curvas de perdida, norma de gradiente y throughput por paso.
- Evaluacion reproducible: perdida de validacion cada 250 pasos, con perdida por posicion y muestras de texto.
- Comprobaciones de conversion de checkpoints para verificar la integridad de cada guardado.
- No hay informacion disponible sobre tool calling, function calling, modo de razonamiento, capacidades de agente, vision, audio ni multilingueismo mas alla del ingles listado.

## Casos de uso

- Reproducibilidad de experimentos: cargar `latest.pt` y reanudar con `training.py --resume` permite repetir exactamente el tramo final del entrenamiento y comparar curvas con otros experimentos de la misma familia.
- Estudio de estabilidad de entrenamiento en modelos SSM: `metrics.jsonl` y `evals.jsonl` permiten analizar perdida, norma de gradiente, tasa de aprendizaje y throughput por paso en Mamba a escala de 124M.
- Comparativa de arquitecturas: al compartir manifiesto de datos y orden documental con la variante GPT-2 de la misma familia (`seedling-124m-gpt2-training`), sirve para comparar Mamba frente a transformer con datos equivalentes.
- Investigacion en psicometria de modelos: el prefijo `psychometrics` en el repositorio y la familia Seedling sugieren uso en estudios de medicion de capacidades; las muestras de texto de `evals.jsonl` permiten inspeccionar el comportamiento del modelo durante el entrenamiento.
- Base para ajuste fino posterior: los pesos en `latest.pt` pueden inicializar experimentos de fine-tuning en ingles para tareas de generacion de texto, aunque lo habitual es partir del repositorio del modelo.
- Auditoria de integridad de checkpoints: `run/verification/` documenta la conversion de cada checkpoint, util para validar pipelines de guardado y conversion propios.
- Ensenanza y formacion en IA: el repositorio ilustra de forma completa que artefactos componen el estado de un entrenamiento (pesos, optimizador, RNG, loader, metricas, evaluaciones) y como retomar un run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo indica que existe una metrica de perdida de validacion cada 250 pasos en `run/evals.jsonl`, sin valores publicados en la model card.

## Requisitos de hardware

- VRAM para inferencia del modelo base (124M de parametros, ~0,5 GB en fp32 o ~0,25 GB en fp16/bf16): estimacion no disponible de forma oficial; por tamano, menos de 1 GB de pesos mas memoria para activaciones y cache de estados.
- Carga del estado de entrenamiento: el repositorio ocupa 1,6 GB, que corresponde al mismo estado combinado de pesos, optimizador AdamW y demas ficheros del run; se recomienda disponer de al menos 2 GB de RAM o VRAM libres.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer reciente (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia del modelo base; el reentrenamiento completo a 40.000 millones de tokens requiere una GPU de datacenter (A100, H100) o de gama alta, pero no se publican cifras.
- Cabe en GPU consumer: si, para el modelo base de 124M; para reanudar entrenamiento con el estado del optimizador, el requisito es moderado.
- Opciones de despliegue: el autor carga el modelo con la libreria `transformers` y con pesos PyTorch (`latest.pt`); no se documentan conversiones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada, aunque `run/metrics.jsonl` registra el throughput por paso del entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2015 (este) | 124M | no disponible | Mamba (SSM) | MIT | Modelo base en repo separado; este repo solo contiene el estado de entrenamiento |
| seedling-124m-gpt2-training | 124M (segun nombre) | no disponible | GPT-2 (transformer) | MIT | Estado de entrenamiento de la variante GPT-2 de la misma familia |
| seedling-124m-mamba (modelo base) | 124M | no disponible | Mamba | MIT | Repositorio de pesos para inferencia |

No se dispone de datos de rendimiento para establecer comparaciones numericas con otros modelos Mamba o transformers de tamano equivalente.

## Limitaciones y advertencias

- Este repositorio no es directamente utilizable para inferencia: la model card indica que hay que cargar el repositorio del modelo base y que `latest.pt` se carga con `torch.load(path, weights_only=False)`, lo que conlleva riesgos de seguridad al deserializar ficheros pickle de terceros.
- Solo se documenta soporte de ingles; no hay informacion sobre otros idiomas ni sobre sesgos.
- No se publican datos de benchmarks ni de longitud de contexto; el rendimiento real en tareas concretas no esta verificado en la informacion disponible.
- Riesgo de alucinacion y sesgos propios de un modelo de 124M entrenado con `fineweb-mix`: no cuantificado en la informacion disponible.
- La licencia MIT permite uso comercial y modificaciones, pero sin garantia implicita; como artefacto experimental de un grupo de investigacion, la idoneidad para produccion no esta documentada.
- La reanudacion del entrenamiento depende de reconstruir el flujo de tokens con versiones fijadas de los datasets; cambios en el entorno o en las dependencias podrian impedir la reproduccion exacta.
- Semillas y configuracion estan fijadas (autores, no parametros generales); variar seeds puede cambiar los resultados y no es un ajuste soportado del repositorio.

## Enlaces

- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2015-training
- Repositorio del modelo base: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2015
- Repositorio del manifiesto de datos y orden documental: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo de entrenamiento y tokenizacion: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/mamba/seedling-124m-mamba-seed2015
