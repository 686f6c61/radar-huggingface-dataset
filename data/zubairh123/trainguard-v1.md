# zubairH123/TrainGuard-v1

## Resumen

TrainGuard-v1 es un modelo temporal ligero de 1.484.293 parametros desarrollado por Zubair Hussain, disenado para predecir fallos, eventos de out-of-memory (OOM), anomalias de gradiente y reproducibilidad en ejecuciones de entrenamiento de machine learning, ademas de estimar la utilizacion de GPU del siguiente paso. No es un modelo de lenguaje: se trata de un clasificador tabular/secuencial que consume ventanas de telemetria de 16 pasos con 8 caracteristicas cada una y produce cuatro logits de clasificacion mas un valor de regresion.

Su arquitectura combina una capa `Conv1d(8 -> 128)` con activacion GELU, seguida de una GRU de dos capas (`128 -> 384`) y una capa lineal final (`384 -> 5`). Fue entrenado sobre el split de entrenamiento del dataset sintetico TrainGuard-10M, generado por un simulador, con ventanas no solapadas de 16 pasos y normalizacion calculada solo sobre las filas de entrenamiento.

La relevancia actual radica en su aplicacion a MLOps: permite anticipar fallos de entrenamiento y picos de memoria antes de que ocurran, lo que puede integrarse en sistemas de monitorizacion y orquestacion de jobs. Su licencia Apache-2.0 y su tamano reducido (5,9 MB en safetensors) facilitan su despliegue en entornos de produccion, aunque sus metricas provienen exclusivamente de datos sinteticos y deben validarse sobre telemetria real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1d(8 -> 128) + GELU + GRU de 2 capas (128 -> 384) + Linear(384 -> 5) |
| Parametros totales | 1.484.293 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 16 pasos temporales con 8 caracteristicas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del Hub; el modelo no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5,9 MB) |

## Arquitectura y entrenamiento

El modelo procesa tensores de entrada con forma `[batch, 16, 8]`, donde 16 es la longitud de la ventana temporal y 8 el numero de caracteristicas de telemetria (definidas en `config.json`). La primera capa `Conv1d` proyecta las 8 caracteristicas a 128 canales con activacion GELU; a continuacion, una GRU de dos capas con tamano oculto 384 modela la dependencia temporal de la ventana; finalmente, una capa lineal produce 5 salidas: cuatro logits de clasificacion (a los que se aplica sigmoid) y un valor de regresion para la utilizacion de GPU del siguiente paso. Las etiquetas son `0 FAILURE_NEXT_10`, `1 OOM_NEXT_10`, `2 ANOMALY`, `3 REPRODUCIBLE` y `4 NEXT_GPU_UTILIZATION`.

El entrenamiento se realizo sobre el split de entrenamiento de TrainGuard-10M, un dataset sintetico generado por un simulador el 21 de diciembre de 2026. Se extrajeron seis ventanas no solapadas de 16 pasos por ejecucion, sin que ninguna ventana cruce el limite de una ejecucion. La normalizacion (media y desviacion tipica) se calculo solo con las filas de entrenamiento. Se uso el optimizador AdamW con learning rate 3e-4, batch size 512, 10 epocas, clipping de norma de gradiente a 1.0 y semilla 42. La funcion de perdida combina entropia cruzada binaria para las cuatro tareas de clasificacion y error cuadratico medio para la utilizacion de GPU. El checkpoint seleccionado fue el de menor perdida de validacion, y el split de test se evaluo una sola vez tras la seleccion.

## Capacidades

- Prediccion de fallo en los proximos 10 pasos (`FAILURE_NEXT_10`) mediante clasificacion binaria.
- Prediccion de eventos OOM en los proximos 10 pasos (`OOM_NEXT_10`).
- Deteccion de anomalias de gradiente (`ANOMALY`).
- Clasificacion de reproducibilidad de la ejecucion (`REPRODUCIBLE`).
- Regresion de la utilizacion de GPU del siguiente paso (`NEXT_GPU_UTILIZATION`).
- Procesamiento de series temporales tabulares de telemetria de entrenamiento con ventana fija de 16 pasos.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue: no aplica; el modelo opera sobre caracteristicas numericas.

## Casos de uso

- Monitorizacion proactiva de jobs de entrenamiento: el modelo consume ventanas de telemetria de 16 pasos y emite una probabilidad de fallo u OOM en los proximos 10 pasos, lo que permite lanzar alertas o checkpointing preventivo antes de que el job se caiga.
- Orquestacion con reinicio anticipado: integrado en un scheduler de MLOps, si la probabilidad de OOM supera un umbral configurable se puede reducir el batch size o migrar el job a un nodo con mas VRAM antes de que ocurra el fallo.
- Deteccion de inestabilidad en el entrenamiento: la salida `ANOMALY` permite identificar ventanas con gradientes anomalos (por ejemplo, explosiones de gradiente) y detener o ajustar el learning rate automaticamente.
- Planificacion de capacidad en clusters de GPU: la regresion de utilizacion de GPU del siguiente paso (`NEXT_GPU_UTILIZATION`) sirve para estimar demanda futura y balancear cargas entre nodos.
- Filtrado de ejecuciones no reproducibles: la salida `REPRODUCIBLE` puede usarse para marcar experimentos con baja probabilidad de reproducibilidad y priorizar su revision antes de incluirlos en informes o comparativas.
- Sistemas de alertas en pipelines de CI/CD de ML: el modelo puede ejecutarse como un paso ligero (5,9 MB) que evalua la telemetria de un job de entrenamiento y decide si continuar, pausar o abortar, sin requerir GPU dedicada.
- Analisis post-mortem asistido: aplicar el modelo sobre telemetria historica para localizar las ventanas previas a un fallo y correlacionarlas con eventos del sistema.

## Benchmarks y rendimiento

Resultados medidos en el split de test (60.000 ventanas de ejecuciones simuladas no vistas):

| Tarea | Metrica | TrainGuard-v1 | Mejor baseline simple |
|---|---|---:|---:|
| Fallo en los proximos 10 pasos | F1 | 0.958 | 0.330 |
| OOM en los proximos 10 pasos | F1 | 0.934 | 0.300 |
| Anomalia de gradiente | F1 | 1.000 | 0.542 |
| Reproducibilidad | F1 | 0.822 | 0.831 |
| Utilizacion de GPU del siguiente paso | MAE (menor es mejor) | 0.080 | 0.104 |

Metricas adicionales del split de test:

| Metrica | Valor |
|---|---:|
| Loss | 0.1532 |
| Accuracy `failure_next_10` | 0.9970 |
| Accuracy `oom_next_10` | 0.9974 |
| Accuracy `anomaly` | 1.0000 |
| Accuracy `reproducible` | 0.7275 |
| GPU MAE | 0.0799 |

El modelo no supera al baseline simple en reproducibilidad (F1 0.822 frente a 0.831), segun el autor porque esa etiqueta es mayoritariamente aleatoria por diseno.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; los pesos en safetensors ocupan 5,9 MB y el modelo tiene 1,48 millones de parametros.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problemas. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `safetensors.torch.load_file`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. TrainGuard-v1 es un modelo especifico de prediccion de fallos de entrenamiento sobre telemetria sintetica, y la model card solo lo compara con baselines simples (cuyos resultados se recogen en la seccion de benchmarks), no con otros modelos publicados.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por un simulador; las metricas pueden reflejar la estructura del simulador y no establecen rendimiento sobre ejecuciones de entrenamiento reales. Es necesario validar sobre telemetria real antes de usarlo en produccion.
- El dataset no cubre ningun periodo temporal, ubicacion ni hardware real.
- La tarea de reproducibilidad tiene un F1 de 0.822, por debajo del baseline simple (0.831), y el autor indica que la etiqueta es mayoritariamente aleatoria por diseno; no debe usarse como unica senal para descartar ejecuciones.
- Las probabilidades de clasificacion requieren aplicar sigmoid a los cuatro primeros logits; la quinta salida es un valor de regresion y no una probabilidad.
- La entrada debe respetar el orden de caracteristicas de `config.json` y normalizarse con la media y desviacion tipica de entrenamiento; usar solo las ocho columnas de caracteristicas y excluir `run_id`, `step`, `source` y los targets.
- Ventana fija de 16 pasos: no se soportan secuencias de otra longitud sin adaptacion.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia.
- Riesgo de alucinacion: no aplica en el sentido habitual (no genera texto), pero si existe riesgo de falsos positivos o negativos en las predicciones de fallo y OOM.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zubairH123/TrainGuard-v1
- Dataset TrainGuard-10M en Hugging Face: https://huggingface.co/datasets/zubairH123/TrainGuard-10M
- Documentacion completa: https://zubair-hussain.github.io/TrainGuard-10M/
- Repositorio GitHub: https://github.com/Zubair-hussain/TrainGuard-10M
- Codigo de entrenamiento: https://github.com/Zubair-hussain/TrainGuard-10M/blob/main/train.py
- Guia de entrenamiento: https://zubair-hussain.github.io/TrainGuard-10M/training/
- Documentacion de baselines: https://zubair-hussain.github.io/TrainGuard-10M/baselines/
- Dataset en Kaggle: https://www.kaggle.com/datasets/zubairhussain786/trainguard-10m
- Web del autor: https://zubairhussain.xyz
- Paper GRU (Cho et al., 2014): https://arxiv.org/abs/1406.1078
- Paper GELU (Hendrycks y Gimpel, 2016): https://arxiv.org/abs/1606.08415
- Paper AdamW (Loshchilov y Hutter, 2017): https://arxiv.org/abs/1711.05101
- Paper gradient norm clipping (Pascanu et al., 2012): https://arxiv.org/abs/1211.5063
