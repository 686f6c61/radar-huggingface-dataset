# nishankgite/towel-fold-praxis-1-bimanual

## Resumen

Praxis-1 bimanual UMI towel folding es un ajuste fino (post-entrenamiento) del modelo world-action `runwayml/praxis-1-yam` de RunwayML, especializado en la tarea robotica de doblar toallas con dos brazos. Lo desarrolla el usuario nishankgite y se publica bajo licencia Apache 2.0. El modelo parte de la receta oficial `finetune_base` del repositorio praxis-1-oss y se entrena sobre el split de entrenamiento del dataset `nishankgite/umi-towel-folding-annotated`, compuesto por 285 episodios (unos 102.700 fotogramas a 15 Hz) con el prompt "Fold the towel.".

La relevancia de esta ficha es doble. Por un lado, demuestra como adaptar un world-action model de proposito general a una tarea bimanual concreta mediante ajuste fino supervisado con datos UMI (Universal Manipulation Interface). Por otro, expone de forma transparente las desviaciones necesarias para sortear las limitaciones del codigo abierto original, que solo soporta ajuste fino de un unico brazo. El checkpoint servible ocupa 54,4 GB en bf16 y requiere, ademas de los pesos, el VAE de Wan2.2 y el codificador de texto Qwen3.5-2B para la inferencia.

La validacion publicada mide error de posicion en lazo abierto sobre 18 episodios retenidos, no tasa de exito en tarea real, lo que conviene tener presente al interpretar las cifras. El modelo se posiciona como una referencia practica para investigacion en manipulacion bimanual con politicas de accion basadas en video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (Praxis-1) con cabezas bimanuales; objetivo conjunto de video y accion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards bf16 en `model/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `runwayml/praxis-1-yam`, un world-action model que combina un objetivo de prediccion de video con un objetivo de prediccion de acciones, y que en este caso incorpora cabezas bimanuales. La inferencia requiere componentes auxiliares: el VAE de Wan2.2 para el espacio latente de video y el codificador de texto Qwen3.5-2B para procesar el prompt de la tarea. Las acciones se representan en un layout bimanual YAM de 20 dimensiones, donde por cada brazo la traslacion xyz y la rotacion rot6d son relativas a la pose del brazo al inicio de cada chunk, y el gripper se codifica como 0 = abierto (0,08523 m) y 1 = cerrado.

El ajuste fino sigue la receta `configs/finetune_base.yaml` mediante `scripts/finetune.py`: optimizador AdamW (0,9, 0,95), weight decay 1e-4, clipping 1.0, learning rate 2,5e-5 plano tras 200 pasos de calentamiento, 5.000 pasos con 32 ventanas, y objetivo estandar (video 1.0 + accion 1.0) sin EMA. Los pasos 0-2.000 se ejecutaron en 4 GPUs con acumulacion de gradiente 8, y los pasos 2.000-5.000 en 8 GPUs con acumulacion 4. Dado que praxis-1-oss solo soporta ajuste fino de un brazo, el autor introduce cuatro desviaciones documentadas en `REPORT.md`: arranque desde `praxis-1-yam` con normalizacion sustituida por `norm_stats.json`, un modulo de dataset bimanual propio (`code/towel_data.py`) en lugar del de DROID, un tile de camara superior constante en negro (el montaje no tiene camara de cabeza) y `video.antialias: false`, recortando cada fotograma de muneca de 252x448 a 252x410 y redimensionandolo a 256x416.

## Capacidades

- Prediccion de acciones bimanuales de robot a partir de observaciones visuales y un prompt de tarea en lenguaje natural.
- Generacion de trayectorias de chunk de accion (posicion, rotacion rot6d y estado de gripper por brazo).
- Modelado conjunto de video y accion (world-action model), lo que permite representar la dinamica visual de la escena.
- Ejecucion de la tarea especifica de doblado de toallas con dos brazos sobre el montaje UMI descrito.
- Inferencia en linea con latencia de 183 ms p50 por llamada en una B200 (serve sampler, 2 pasos).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni razonamiento textual; el modelo esta acotado a robotica.

## Casos de uso

- Investigacion en manipulacion bimanual: sirve como punto de partida reproducible para estudiar politicas de accion bimanuales sobre datos UMI, ya que publica configuracion, normalizacion e informe de desviaciones.
- Doblado de toallas en laboratorio: el modelo ejecuta la tarea concreta para la que fue entrenado, con el prompt "Fold the towel.", sobre el montaje UMI de dos brazos.
- Reproduccion de experimentos: la disponibilidad de `train_config.yaml`, `norm_stats.json` y los scripts de entrenamiento y evaluacion permite replicar el ajuste fino y comparar resultados.
- Comparacion de recetas de ajuste fino: al sustituir una version anterior entrenada con `towel_fold_v1` (175 episodios) por la actual (285 episodios), facilita analisis de escalado de datos en tareas roboticas.
- Base para ajuste fino en tareas bimanuales similares: el modulo de dataset bimanual y el wrapper de entrenamiento pueden adaptarse a otras tareas de dos brazos con datos UMI.
- Evaluacion de error de prediccion en lazo abierto: util para medir la calidad de las trayectorias predichas a distintos horizontes (k=1 a k=16) antes de desplegar en hardware.
- Docencia y prototipado en robotica: el modelo y su informe tecnico sirven como ejemplo documentado de adaptacion de un world-action model a una tarea fisica concreta.

## Benchmarks y rendimiento

Validacion sobre 18 episodios retenidos (1.625 fotogramas), error medio de posicion en mm por mano (izquierda / derecha) a k pasos por delante a 15 Hz. Son errores de chunk en lazo abierto, no tasa de exito de tarea.

| Modelo | k=1 | k=4 | k=8 | k=16 | rot @16 (grados) | grip @16 (mm) |
|---|---|---|---|---|---|---|
| Este modelo (paso 5.000) | 6,3 / 6,5 | 22,7 / 22,0 | 39,0 / 39,4 | 62,0 / 67,5 | 12,4 / 10,8 | 7,4 / 5,4 |
| pi0.5 #1, mismos datos | 5,1 / 5,0 | 20,4 / 19,4 | 37,1 / 35,3 | 59,0 / 56,2 | 10,4 / 9,6 | 7,3 / 5,1 |
| Referencia "hold still" | 15,5 / 14,5 | 57,3 / 53,9 | 98,6 / 92,4 | 147,8 / 136,5 | 20,8 / 17,7 | 20,2 / 12,7 |

Latencia: 183 ms p50 por llamada en una B200 (serve sampler, 2 pasos). El checkpoint corresponde al paso final del calendario y el conjunto de validacion no se uso para seleccionarlo. Todas las cifras estan en `validation_metrics.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint servible en bf16 ocupa 54,4 GB en el repositorio, por lo que se requiere una GPU con memoria suficiente para los pesos mas el VAE de Wan2.2 y el codificador Qwen3.5-2B.
- GPU recomendadas: la validacion reporta latencia en una NVIDIA B200; no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no disponible; el tamano del checkpoint en bf16 hace improbable su ejecucion en GPU de consumo sin cuantizacion, que no se documenta.
- Opciones de despliegue: el autor referencia el "serve sampler" del ecosistema praxis-1-oss; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 183 ms p50 por llamada en una B200 con serve sampler y 2 pasos; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (error k=16, mm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | no disponible | no disponible | 62,0 / 67,5 | Apache 2.0 | Hugging Face |
| pi0.5 #1 (mismos datos) | no disponible | no disponible | 59,0 / 56,2 | no disponible en la informacion | Referencia en la model card |
| `runwayml/praxis-1-yam` (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar parametros, contexto ni tasa de exito de tarea con alternativas; las unicas cifras comparables son los errores en lazo abierto de la tabla anterior.

## Limitaciones y advertencias

- Las metricas publicadas son errores de chunk en lazo abierto, no tasa de exito de la tarea; un error bajo no garantiza que el doblado se complete.
- El modelo esta entrenado para una unica tarea ("Fold the towel.") y un montaje UMI concreto; no generaliza a otras tareas ni a otras configuraciones de camara o robot sin reentrenamiento.
- El tile de camara superior es una imagen negra constante porque el montaje no tiene camara de cabeza; esto limita la informacion visual disponible respecto al modelo base.
- Las desviaciones respecto a la receta oficial (modulo de dataset propio, arranque desde un checkpoint bimanual, recorte y redimensionado de fotogramas) pueden afectar a la reproducibilidad exacta.
- La validacion usa 18 episodios retenidos, una muestra pequena; la significancia estadistica de las diferencias frente a pi0.5 no se documenta.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue, al no ser un modelo de lenguaje general.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los componentes auxiliares (VAE de Wan2.2 y Qwen3.5-2B) y los avisos LICENSE y NOTICE del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishankgite/towel-fold-praxis-1-bimanual
- Modelo base: https://huggingface.co/runwayml/praxis-1-yam
- Dataset de entrenamiento: https://huggingface.co/datasets/nishankgite/umi-towel-folding-annotated
- Dataset equivalente para pi0.5: https://huggingface.co/nishankgite/pi05-umi-towel-folding
