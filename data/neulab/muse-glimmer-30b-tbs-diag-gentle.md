# neulab/muse-glimmer-30b-tbs-diag-gentle

## Resumen

`neulab/muse-glimmer-30b-tbs-diag-gentle` es un checkpoint de ajuste fino supervisado (SFT) de `meta-models/Muse-Glimmer-30B`, un modelo de aproximadamente 29.770 millones de parámetros en precisión bf16. Lo desarrolla el laboratorio neulab con un propósito estrictamente interno: comprobar si un esquema de learning rate más suave (warmup lineal seguido de tasa constante) reduce la pérdida sobre trayectorias reservadas de las mismas tareas, en lugar de incrementarla en primer lugar, en comparación con un chequeo de sobreajuste anterior.

No se trata de un modelo de resultados ni de un modelo destinado a producción. El propio autor lo etiqueta como "diagnostic checkpoint" y advierte que sus puntuaciones en las 41 tareas de entrenamiento miden el ajuste a esas tareas, no la capacidad del modelo. Los datos de entrenamiento no se publican y no se reclama ningún resultado de benchmark.

Su relevancia es, por tanto, metodológica: documenta un experimento controlado de estabilidad de entrenamiento sobre un modelo base de 30B, con trazabilidad completa de hiperparámetros, hardware y conversión de pesos, y con un manifiesto que registra el cambio relativo de cada tensor respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Muse-Glimmer-30B; no se detalla en la informacion proporcionada) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (conversion desde Megatron torch-DCP con TP4) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-models/Muse-Glimmer-30B` en la revision base `a4e59da52a7bc87ae7251dd5545c0dd437c44b68`. La conversion de Megatron torch-DCP (tensor parallel 4) a safetensors de Hugging Face se realizo con el mismo conversor que la exportacion v2, manteniendo nombres de tensor, formas y dtype (bf16) identicos a los del base; el config, el tokenizer y la plantilla de chat se copiaron del modelo base.

El entrenamiento consistio en un SFT de parametros completos sobre las propias trayectorias exitosas del modelo base en OpenHands para las 41 tareas de entrenamiento de rft-pilot-01: identificadores exactos de tokens de prompt y salida del servidor, recompensa 1 asignada por el grader de la tarea y finalizacion limpia, excluyendo las 6 respuestas que el parser de servicio no pudo convertir en llamada de herramienta. El conjunto resultante son 72 datos con supervision completa de los turnos del propio modelo, incluido el canal de razonamiento. Con 4 epocas se generan 288 filas y 72 actualizaciones, equivalentes a 4.586.732 tokens supervisados. El esquema "gentle" usa warmup lineal del learning rate durante las primeras 7 actualizaciones hasta 3e-6 y despues tasa constante, con batch 4, semilla 42 y recorte de gradiente de 1.0; las 4 epocas son una epoca de Platoon sobre 288 filas dispuestas de forma que el recorrido equivale a 4 pasadas barajadas. El entrenamiento se ejecuto en AMD 8xMI350X (job 596638, run G-full). La perdida NLL se midio sobre 38 trayectorias exitosas reservadas de 24 de las mismas tareas, antes de la primera actualizacion y despues de cada epoca.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base, aunque el ajuste se limita a 41 tareas de interaccion con herramientas.
- Uso de herramientas en entorno de agente: el entrenamiento se realizo sobre trayectorias OpenHands con llamadas a herramientas y canal de razonamiento supervisado, por lo que el formato de tool calling esta presente en los datos.
- Razonamiento multi-paso: las trayectorias de OpenHands implican secuencias de acciones encadenadas, pero no hay evaluacion publicada de esta capacidad.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: los datos incluyen supervision del canal de razonamiento (etiquetas think), si bien no se documenta un modo explicito conmutable.
- Cualquier otra capacidad especial (vision, audio): no disponible.

## Casos de uso

- Auditoria de estabilidad de entrenamiento: replicar el experimento comparando el esquema de warmup suave con el esquema anterior para determinar si la perdida en trayectorias reservadas baja de forma monotona; es el proposito declarado del checkpoint.
- Investigacion sobre sobreajuste en SFT de modelos de 30B: usar el par de checkpoints (este y el del chequeo previo) para estudiar como un conjunto de solo 72 datos y 4 epocas afecta a la perdida en datos reservados de las mismas tareas.
- Analisis de deriva de pesos: el `export-manifest.json` incluye el cambio relativo por tensor respecto al base, lo que permite estudiar que capas se mueven mas bajo un learning rate bajo y pocas actualizaciones.
- Validacion de pipelines de conversion Megatron a HF: el checkpoint sirve como referencia de que la conversion TP4 a safetensors conserva nombres, formas y dtype, util para probar conversores propios.
- Reproduccion de entornos de entrenamiento en AMD: documenta una ejecucion completa en 8xMI350X, util para equipos que validan stacks de entrenamiento en hardware AMD.
- Estudio de parsers de tool calling: las 6 respuestas descartadas por el parser de servicio son un caso concreto para analizar fallos de parseo en formatos de llamada a herramienta.
- No es adecuado para despliegue en produccion, atencion al cliente ni generacion de codigo real: el autor lo declara explicitamente como checkpoint diagnostico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se reclama ningun resultado de benchmark y que las puntuaciones en las 41 tareas miden ajuste a las tareas de entrenamiento, no capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 60 GB solo para pesos (29,8B parametros x 2 bytes), mas memoria para cache KV y activaciones; el repositorio ocupa 59,6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 30 GB de pesos; en 4 bits, alrededor de 15-16 GB de pesos, mas overhead. No se publican variantes cuantizadas oficiales.
- GPU recomendadas: para bf16, A100 80GB, H100 80GB o MI300X/MI350X; en consumer, una RTX 4090 (24 GB) solo seria viable con cuantizacion de 4 bits y contexto corto.
- Cabe en consumer GPU: unicamente con cuantizacion agresiva (4 bits) y asumiendo perdida de calidad no evaluada.
- Opciones de despliegue: al ser safetensors en formato HF, es compatible con vLLM, TGI y transformers; para cuantizacion en consumer, llama.cpp u Ollama requeririan conversion previa a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-diag-gentle | ~29,8B | no disponible | no reclamados | other | Hugging Face (0 descargas) |
| meta-models/Muse-Glimmer-30B (base) | ~29,8B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ~30B de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria; la informacion proporcionada no incluye benchmarks ni especificaciones del modelo base mas alla de su identificador.

## Limitaciones y advertencias

- Checkpoint diagnostico: el autor advierte explicitamente que no es un modelo de resultados y que sus puntuaciones miden ajuste a las tareas de entrenamiento, no capacidad.
- Sobreajuste probable: el entrenamiento usa 72 datos durante 4 epocas (288 filas, 72 actualizaciones); el propio experimento nace de un chequeo de sobreajuste previo.
- Datos de entrenamiento no publicados: no es posible auditar la composicion del conjunto ni reproducir el entrenamiento desde cero.
- Sesgos conocidos: no documentados; al derivar de un ajuste sobre trayectorias de agente en 41 tareas concretas, puede presentar sesgo hacia esos formatos y dominios.
- Riesgo de alucinacion: no evaluado; sin benchmarks no hay medida de fiabilidad factica.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia "other": no se detallan los terminos; es imprescindible revisar las condiciones del modelo base antes de cualquier uso comercial.
- Uso en produccion desaconsejado: no hay evaluacion de robustez, seguridad ni calidad fuera de las tareas de entrenamiento.
- Trazabilidad parcial: se documentan hiperparametros, hardware y conversion, pero no se publican curvas de perdida ni resultados numericos del experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neulab/muse-glimmer-30b-tbs-diag-gentle
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Manifiesto de exportacion: `export-manifest.json` en el repositorio del modelo (sha256 por fichero y cambio relativo por tensor respecto al base)
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
