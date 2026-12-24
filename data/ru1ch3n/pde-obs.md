# ru1ch3n/PDE-OBS

## Resumen

PDE-OBS es un repositorio de puntos de control (checkpoints) entrenados como linea base para el benchmark homonimo de ecuaciones en derivadas parciales con observaciones parciales. Lo publica el autor ru1ch3n bajo licencia MIT y contiene los modelos finales de una campana experimental en la que se entrenan operadores neuronales (neural operators) sobre distintas familias de EDP, metodos y patrones de observacion del dato de entrenamiento. El objetivo que resuelve es el de proporcionar baselines reproducibles y auditables para la tarea de recuperacion de soluciones cuando solo se dispone de observaciones parciales del campo.

El repositorio ocupa 20,8 GB y aloja 441 configuraciones acreditadas mas 663 ejecuciones adicionales de la revision de octubre de 2026. Los pesos se distribuyen en formato PyTorch nativo (`last.pt` y `weights.pt`), no en safetensors, y no se publican pesos convertidos a GGUF ni a otros formatos de inferencia de proposito general. Cada checkpoint incluye metadatos de procedencia, configuracion resuelta, historial de entrenamiento y manifiestos con hashes SHA-256 por fichero.

Es relevante ahora porque la model card documenta un proceso de desidentificacion de metadatos (rutas, cuentas, nodos, identificadores de GPU) ejecutado en tres pasadas sin modificar los parametros, y porque los resultados se han re-puntuado con un evaluador estricto (`pdeobs-strict-v1`) sobre nueve vistas y 200 identidades retenidas cada una. Este nivel de trazabilidad es poco habitual en repositorios de checkpoints cientificos y facilita comparaciones reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como dato global; los checkpoints usan el preset `paper` del metodo de cada entrada (por ejemplo FNO en la ruta de ejemplo `poisson/fno/random_50pct`); `resolved.yaml` registra `method.name` y `method.kwargs` por checkpoint |
| Parametros totales | No disponible (varia por metodo, familia de EDP y patron de observacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; los datos se organizan en rejillas espaciales, no en secuencias de texto |
| Tipos de cuantizacion | No disponible; solo pesos en precision nativa de PyTorch |
| Idiomas soportados | No disponible; el modelo procesa campos numericos, no texto |
| Licencia | MIT |
| Formato de pesos | PyTorch (`last.pt` con claves `model_state`, `config`, `history`, `epoch`, `scheduler_state`; `weights.pt` con formato `pdeobs-october2026-weights/1`) |

## Arquitectura y entrenamiento

Los checkpoints corresponden a operadores neuronales entrenados mediante la libreria `pdeobs`, que carga la estructura del modelo a partir de una especificacion proporcionada por el llamador (`model={"name": ..., "preset": ...}`) y la contrasta con la configuracion almacenada en el propio checkpoint. El repositorio agrupa los modelos por etiqueta de cluster (`cluster-A`, `cluster-B`, `cluster-C`, sin significado institucional), familia de EDP, metodo y vista de entrenamiento (`train_view`), con una jerarquia `models/<cluster>/<pde>/<method>/<train_view>/`.

Los archivos contienen unicamente pesos: los estados del optimizador, del gradient scaler y del generador de numeros aleatorios se eliminaron, lo que supone aproximadamente dos tercios de cada fichero original; la clave `dropped_keys` del manifiesto documenta este recorte por checkpoint. En consecuencia, los checkpoints admiten inferencia y re-puntuacion, pero no la continuacion exacta del entrenamiento. Las cohortes de entrenamiento no son intercambiables: la model card distingue el protocolo original de 500 epocas, una continuacion recuperada, un presupuesto declarado de 200 epocas, un protocolo con paciencia maxima de 200 epocas y un intento interrumpido recuperado.

La revision de octubre de 2026 (`october2026/`) anade 663 ejecuciones de las cohortes P4, P5, P6, P7, V4C, V4D, V4E, V4P6, V4P7, N3GJ2, N5MXR6, N6, N8, RPB, RPBn y E6, incluidos 12 modelos E6 que son copias de relleno por vecino mas cercano de ejecuciones FNO con relleno de ceros, anadidas el 2026-10-21. Cada entrada incluye `model.json` con cohorte, EDP, vista de entrenamiento, metodo, protocolo, semilla, rejilla, epocas, perdida final de entrenamiento, tasa de aprendizaje, numero de registros de entrenamiento, digests de receta y SHA-256 original y publicado.

## Capacidades

- Inferencia sobre la tarea de recuperacion (`task="recovery"`) de la API `pdeobs`, con paquetes de entrada construidos a partir del conjunto de datos complementario.
- Evaluacion mediante el puntuador estricto `pdeobs-strict-v1`, que produce metricas como `rel_l2_joint_mean` junto con estado y version del scorer.
- Prediccion sobre nueve vistas de prueba con 200 identidades retenidas cada una.
- Registro de procedencia en el predictor, incluyendo SHA-256 del fichero y epoca.
- Carga directa con `torch.load(path, map_location="cpu", weights_only=False)` sin necesidad del benchmark.
- Re-puntuacion desde matrices de prediccion retenidas (`results/prediction_verification_20260924/`).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: los pesos operan sobre campos numericos.

## Casos de uso

- Reproduccion de la linea base del benchmark PDE-OBS: cargar los checkpoints con `api.load_legacy_checkpoint` y re-evaluar con el scorer estricto para verificar resultados publicados frente a las tablas de la revision.
- Auditoria de resultados cientificos: los manifiestos con SHA-256 por fichero y el `scrub-manifest.json` permiten comprobar que los pesos publicados coinciden con los registrados y que la desidentificacion no altero los parametros.
- Comparacion de metodos de operadores neuronales: la estructura por (familia de EDP, metodo, vista de entrenamiento) permite aislar el efecto del metodo manteniendo constante la tarea, con cohortes etiquetadas para no mezclar protocolos.
- Desarrollo de nuevos operadores neuronales: los checkpoints vanilla PyTorch sirven como referencia cuantitativa frente a la cual medir mejoras en el error relativo L2 conjunto.
- Estudio de robustez a observaciones parciales: las distintas vistas de entrenamiento (`random_50pct` y equivalentes) permiten analizar como cambia el error segun la fraccion y el patron de observacion disponible.
- Integracion en pipelines de evaluacion automatizada: la API expone `load_dataset`, `inference_input_from_dataset`, `predict` y `evaluate`, lo que facilita la ejecucion de barridos programaticos sobre las 441 configuraciones acreditadas.
- Analisis de protocolos de presupuesto de entrenamiento: las etiquetas de cohorte permiten comparar el protocolo de 500 epocas frente a los presupuestos de 200 epocas y el protocolo con paciencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas de resultados de la revision de octubre de 2026 y de la verificacion de predicciones del 2026-09-24, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma concreta; el repositorio completo ocupa 20,8 GB y cada checkpoint individual es una fraccion de ese tamano tras eliminar estados del optimizador, gradient scaler y RNG (aproximadamente dos tercios del fichero original).
- GPU recomendadas: no disponibles en la informacion proporcionada. La campana se ejecuto en tres maquinas etiquetadas `cluster-A`, `cluster-B` y `cluster-C`; los identificadores de hardware fueron sustituidos por marcadores como `<NODE>` y placeholders de GPU, por lo que no se puede determinar el hardware empleado.
- Cabe en GPU de consumo: no disponible; los pesos son tensores de PyTorch y pueden cargarse en CPU con `map_location="cpu"`, pero no se documenta el requisito de memoria para las rejillas empleadas.
- Opciones de despliegue: la via soportada es la API de `pdeobs` del benchmark; el fichero es un payload PyTorch estandar que puede cargarse con `torch.load`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, coherente con que no son modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otros repositorios de checkpoints de operadores neuronales ni cifras que permitan una comparacion cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Los checkpoints son el ultimo punto de control registrado de cada intento, no una seleccion realizada sobre error de validacion o de prueba; pueden no representar el mejor estado alcanzado durante el entrenamiento.
- Solo contienen pesos: no permiten reanudar el entrenamiento de forma exacta porque faltan los estados del optimizador, del gradient scaler y del RNG.
- Las cohortes de entrenamiento no son intercambiables y representan protocolos distintos (500 epocas, continuacion recuperada, presupuesto de 200 epocas, paciencia maxima de 200 epocas, intento interrumpido recuperado); cualquier tabla que las agrupe debe indicarlo fila por fila.
- Los 12 modelos de la cohorte E6 son copias de relleno por vecino mas cercano de ejecuciones FNO con relleno de ceros, no modelos entrenados de forma independiente.
- Las ejecuciones fallidas durante el entrenamiento y las de cribado de recetas no tienen modelo publicado, por lo que la cobertura del repositorio no es completa respecto a todas las ejecuciones de la campana.
- Los metadatos fueron desidentificados en tres pasadas; rutas, cuentas, nodos, trabajos de planificador, identificadores de GPU y revisiones de codigo aparecen como marcadores como `<ROOT_A>`, `<USER>`, `<NODE>`, `<JOB>`, `<PYTHON>`, `<ENV>`, `<RUN>` o `<COMMIT-1>`, lo que limita la reconstruccion del entorno experimental.
- Las metricas del evaluador original de la campana residen en un indice de resultados archivado y no son los numeros vigentes del paper; los numeros actuales proceden del re-puntuado con `pdeobs-strict-v1`.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica porque el modelo no trabaja con texto; las limitaciones relevantes son de dominio numerico y de protocolo experimental.
- La licencia MIT permite uso comercial, pero el modelo se distribuye como artefacto de investigacion del benchmark: se requiere la libreria y el conjunto de datos complementarios para cargarlo con la estructura correcta.
- `weights_only=False` en `torch.load` implica que la carga directa de los ficheros debe hacerse solo con archivos de procedencia verificada mediante los manifiestos SHA-256.

## Enlaces

- Repositorio de modelos en Hugging Face: https://huggingface.co/ru1ch3n/PDE-OBS
- Conjunto de datos complementario: https://huggingface.co/datasets/ru1ch3n/PDE-OBS
- Paper (referencia arXiv 2601.01829): https://arxiv.org/abs/2601.01829
- Paper (referencia arXiv 2609.36521): https://arxiv.org/abs/2609.36521
