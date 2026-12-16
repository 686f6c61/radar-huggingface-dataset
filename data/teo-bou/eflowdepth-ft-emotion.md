# Teo-Bou/eflowdepth-ft-emotion

## Resumen

E-FlowDepth (mamba3) es un modelo de vision por computador orientado a la estimacion conjunta de flujo optico, disparidad estereo y scene flow, desarrollado por el usuario Teo-Bou y publicado en Hugging Face bajo el identificador `Teo-Bou/eflowdepth-ft-emotion`. El modelo combina camaras de eventos (event cameras) con arquitecturas basadas en Mamba-3 para procesar secuencias espacio-temporales y predecir movimiento y profundidad en escenas dinamicas. El repositorio corresponde a una ejecucion concreta de fine-tuning sobre el dataset `emotion` con tarea `both` y longitud de secuencia 1.

El modelo resuelve un problema clasico en robotica, conduccion autonoma y vision 3D: estimar de forma densa el movimiento de la escena y la profundidad a partir de sensores de eventos y flujo optico, donde los metodos tradicionales basados en fotogramas sufren con movimiento rapido y condiciones de iluminacion adversas. La relevancia actual radica en el uso de Mamba-3, una arquitectura de espacio de estados (SSM) con coste computacional lineal en la longitud de secuencia, aplicada a un dominio donde el contexto temporal es critico.

El tamano del repositorio es de 0,6 GB, lo que sugiere un modelo de escala moderada (del orden de decenas o centenares de millones de parametros, aunque el dato exacto no esta disponible). No se proporcionan datos de licencia, idiomas ni pipeline estandar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-3 (state space model) aplicado a vision; etiquetas: event-cameras, optical-flow, stereo-disparity, scene-flow |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (SeqLen de entrenamiento: 1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoints/best.pth`, `checkpoints/latest.pth`, `checkpoints/weights_only.pth`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura basada en Mamba-3, un modelo de espacio de estados (SSM) que procesa secuencias con coste lineal en lugar del coste cuadratico de la atencion estandar. Se aplica a un problema multimodal de vision: estimacion de flujo optico a partir de camaras de eventos, disparidad estereo y scene flow. Las etiquetas del repositorio confirman el uso de `event-cameras`, `optical-flow`, `stereo-disparity` y `scene-flow`, lo que indica que el modelo predice simultaneamente movimiento 2D, profundidad y movimiento 3D de la escena.

El entrenamiento corresponde a una ejecucion de fine-tuning (`ft_emotion`) sobre el dataset `emotion`, con tarea `both` y `SeqLen` igual a 1. La model card reporta una tabla de progreso con 10 pasos registrados (steps 0, 2, 4, 6, 8 y 10). La perdida de entrenamiento oscila entre 1,4993 y 3,4675 sin una tendencia monotona clara. El indicador `IWE Gain` (probablemente una medida de ganancia de warping o error) varia entre 1,76x y 4,03x. No se especifica el numero total de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de vision). Tampoco se detalla si hubo decodificacion especulativa u otras innovaciones de inferencia.

## Capacidades

- Estimacion de flujo optico (optical flow) a partir de camaras de eventos y flujo optico denso.
- Estimacion de disparidad estereo (stereo disparity) para reconstruccion de profundidad.
- Prediccion de scene flow, es decir, movimiento 3D denso de la escena.
- Procesamiento de datos de camaras de eventos (event cameras), sensores asincronos con alta resolucion temporal.
- Modelado temporal mediante Mamba-3 para secuencias espacio-temporales.
- Evaluacion multi-tarea (`both`), combinando flujo y profundidad en una sola ejecucion.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales de tipo vision-lenguaje.

## Casos de uso

- Robotica movil y navegacion: el modelo puede estimar el flujo optico y la profundidad del entorno a partir de camaras de eventos, lo que permite a un robot reaccionar a movimiento rapido con menor latencia que con camaras de fotogramas tradicionales.
- Conduccion autonoma y ADAS: la combinacion de disparidad estereo y scene flow permite detectar obstaculos y estimar su velocidad relativa en escenarios de alta dinamica, donde los metodos basados en fotogramas pierden precision.
- Vision de drones y UAV: en vuelos con movimiento rapido y cambios bruscos de iluminacion, las camaras de eventos ofrecen un rango dinamico alto; el modelo puede alimentar bucles de control y evitacion de obstaculos.
- Reconstruccion 3D y captura de movimiento: la prediccion de scene flow y profundidad permite reconstruir escenas dinamicas y estimar trayectorias de objetos en aplicaciones de realidad aumentada o captura volumetrica.
- Analisis de trafico y vigilancia: el modelo puede procesar secuencias de eventos para estimar el flujo de vehiculos y peatones, con menor consumo energetico que pipelines basados en video convencional.
- Investigacion en vision event-based: sirve como punto de partida (fine-tuning) para experimentos en datasets como DSEC y E-MOTION, tal como refleja la tabla de benchmarks del repositorio.
- Integracion en pipelines de percepcion 3D: los checkpoints `weights_only.pth` permiten cargar el `state_dict` en un modulo de inferencia para estimar flujo y profundidad en tiempo real.

## Benchmarks y rendimiento

La model card incluye una tabla de progreso de entrenamiento con metricas de validacion en los datasets DSEC y E-MOTION. A continuacion se reproduce la informacion disponible:

| Step | Train Loss | IWE Gain | DSEC Flow EPE (px) | DSEC Disp MAE (px) | E-MOTION Flow EPE (px/s) | E-MOTION IMO Flow EPE | E-MOTION Depth MAE (m) | E-MOTION SceneFlow EPE (m/s) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | — | —x | 2.855 | 6.931 | 142.05 | 200.33 | 1.417 | 6.190 |
| 2 | 3.4675 | 2.77x | 2.893 | 6.873 | 135.64 | 192.90 | 1.354 | 6.190 |
| 4 | 1.9938 | 2.68x | 2.810 | 6.305 | 142.05 | 195.38 | 1.121 | 6.092 |
| 6 | 3.0080 | 1.76x | 2.910 | 5.699 | 154.45 | 201.61 | 1.037 | 6.059 |
| 8 | 1.4993 | 4.03x | 2.954 | 5.291 | 173.95 | 197.65 | 0.983 | 6.034 |
| 10 | 2.2830 | 2.04x | 2.968 | 5.214 | 172.03 | 196.04 | 0.969 | 6.013 |

Observaciones: la `DSEC Disp MAE` mejora de forma monotona (de 6,931 a 5,214 px) y la `E-MOTION Depth MAE` tambien (de 1,417 a 0,969 m). Sin embargo, la `E-MOTION Flow EPE` empeora respecto al paso 0 (de 142,05 a 172,03 px/s en el paso 10), y la `DSEC Flow EPE` apenas varia (2,855 a 2,968 px). No hay comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio ocupa 0,6 GB, lo que sugiere que el modelo en precision completa (fp32) podria requerir del orden de 1-3 GB de VRAM, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles. Al ser un modelo de vision con Mamba-3 y SeqLen de entrenamiento igual a 1, es probable que funcione en GPUs consumer, pero no hay datos oficiales.
- Cabe en GPU consumer: no confirmado; por tamano del repositorio es plausible en GPUs con 8-16 GB (RTX 3060, 4070, 4090), pero sin dato verificado.
- Opciones de despliegue: no se documentan. Los checkpoints son archivos `.pth` de PyTorch, por lo que la carga se haria con `torch.load`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion en la informacion proporcionada. Como referencia cualitativa de categoria (modelos de flujo optico y scene flow con camaras de eventos), cabria considerar trabajos como E-RAFT, E-FlowFormer o variantes de scene flow basadas en eventos, pero no se han encontrado resultados de benchmarks comparativos en el repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-FlowDepth (mamba3) | no disponible | no disponible | ver tabla de benchmarks | no disponible | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta especificada, por lo que no se puede garantizar el uso comercial ni la redistribucion.
- El modelo es un checkpoint de fine-tuning con solo 10 pasos registrados; el entrenamiento parece incompleto o muy corto, y las metricas de flujo en E-MOTION empeoran respecto al paso 0.
- La metrica `IWE Gain` no es monotona (oscila entre 1,76x y 4,03x), lo que sugiere inestabilidad en la validacion.
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del dataset `emotion`.
- Al ser un modelo de vision, no aplican consideraciones de idioma, pero si las limitaciones propias de los datasets DSEC y E-MOTION (escenarios de conduccion y motion capture), que pueden no generalizar a otros dominios.
- El riesgo de alucinacion en el sentido linguistico no aplica; sin embargo, las predicciones de flujo y profundidad pueden ser erroneas en escenas fuera de distribucion (oclusiones, texturas repetitivas, iluminacion extrema).
- No se proporcionan instrucciones de uso, preprocesado de entrada ni formato exacto de las entradas de camara de eventos, lo que dificulta la reproducibilidad.
- Los checkpoints `best.pth` y `latest.pth` incluyen estado completo de entrenamiento; solo `weights_only.pth` es adecuado para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Teo-Bou/eflowdepth-ft-emotion
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
