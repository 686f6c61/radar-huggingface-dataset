# ShimingWang/RVLoss

## Resumen

RVLoss es un metodo de entrenamiento auto-supervisado para la estimacion de flujo de escena (scene flow) en nubes de puntos LiDAR, presentado en NeurIPS 2026 por investigadores de la Universidad de Delft (TU Delft). Este repositorio de Hugging Face no contiene un modelo de lenguaje, sino los checkpoints preentrenados de dos backbones de vision 3D (DeltaFlow y DeFlow) entrenados con la funcion de perdida Runoff Vote Loss sobre el split de entrenamiento del sensor de Argoverse 2, sin utilizar ninguna etiqueta de flujo real.

El problema que resuelve es la ausencia de ground-truth de flujo en datos LiDAR reales: RVLoss permite entrenar estimadores de flujo de escena sin anotaciones, lo que facilita el escalado a grandes volumenes de datos de conduccion autonoma. Los checkpoints alcanzan un error de punto final (EPE) normalizado dinamico medio de 0,163 en el test de AV2 con el backbone DeltaFlow y de 0,256 con DeFlow.

Es relevante ahora porque el flujo de escena LiDAR es una pieza clave para la percepcion y prediccion en vehiculos autonomos, y estos pesos permiten reproducir los resultados del paper y servir como punto de partida para nuevos desarrollos. El repositorio ocupa 0,3 GB y se distribuye bajo licencia BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones de vision 3D para scene flow LiDAR: DeltaFlow (5 frames de entrada) y DeFlow (2 frames de entrada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de 2 o 5 frames LiDAR) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch Lightning en punto flotante) |
| Idiomas soportados | en (la model card solo declara ingles; no es un modelo linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints Lightning `.ckpt` (PyTorch), compatibles con OpenSceneFlow |

## Arquitectura y entrenamiento

El repositorio contiene dos checkpoints correspondientes a dos backbones distintos de estimacion de flujo de escena LiDAR. DeltaFlow toma 5 frames de entrada y DeFlow toma 2 frames; ambos son arquitecturas de vision 3D especializadas en registrar correspondencias entre nubes de puntos consecutivas para estimar el movimiento de cada punto. Los pesos siguen el formato estandar de checkpoints Lightning de OpenSceneFlow, por lo que el numero de frames y la configuracion del modelo se leen directamente del checkpoint.

El entrenamiento es completamente auto-supervisado con la perdida RVLoss (Runoff Vote Loss) sobre el split de entrenamiento del sensor de Argoverse 2, sin ninguna etiqueta de flujo real. La innovacion principal es precisamente esa funcion de perdida, que permite prescindir de ground-truth de flujo. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni el uso de RLHF/DPO (no aplicable en este dominio). La evaluacion en validacion se realizo con `eval.py` y `leaderboard_version=1` sobre los 4.680 pares oficiales de validacion.

## Capacidades

- Estimacion de flujo de escena LiDAR auto-supervisada: predice el vector de movimiento de cada punto entre frames consecutivos.
- Procesamiento de secuencias de 2 frames (DeFlow) o 5 frames (DeltaFlow) de nubes de puntos LiDAR.
- Segmentacion implicita por clases de objetos en la evaluacion: coches, otros vehiculos, peatones y usuarios vulnerables de la via con ruedas.
- Integracion con el ecosistema OpenSceneFlow para entrenamiento, evaluacion y guardado de checkpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- Capacidades multilingues: no aplicables; la model card solo declara ingles y el modelo opera sobre datos de sensores, no sobre texto.
- Capacidades especiales: ninguna de tipo thinking mode, vision 2D, audio o similar; su unica funcion es el scene flow 3D.

## Casos de uso

- Percepcion para conduccion autonoma: estimar el movimiento de todos los puntos LiDAR de la escena para alimentar modulos de prediccion de trayectorias y evitacion de obstaculos, aprovechando que el modelo funciona sin etiquetas de flujo.
- Preentrenamiento de backbones de scene flow: usar los checkpoints como inicializacion para afinar en dominios o datasets propios con pocas anotaciones, reduciendo el coste de etiquetado.
- Reproduccion de resultados de investigacion: ejecutar `eval.py` sobre AV2 val para verificar los numeros del paper (EPE dinamico normalizado de 0,179 en DeltaFlow y 0,262 en DeFlow) y comparar variantes.
- Benchmarking de nuevos metodos de scene flow: emplear estos pesos como baseline auto-supervisado frente a alternativas supervisadas en el reto AV2 2026 Scene Flow Challenge.
- Analisis de movimiento de usuarios vulnerables de la via: la evaluacion por clases (peatones 0,242 y usuarios con ruedas 0,141 en DeltaFlow) permite medir la calidad especifica en estos colectivos, critica para sistemas de seguridad.
- Investigacion en robotica movil y vehiculos autonomos en entornos urbanos: estimar el flujo de la escena a partir de secuencias LiDAR para tareas de odometria y comprension dinamica del entorno.
- Desarrollo de pipelines de datos a gran escala: al ser auto-supervisado, permite procesar grandes volumenes de grabaciones LiDAR sin anotacion manual para generar pseudo-etiquetas de flujo.

## Benchmarks y rendimiento

Resultados publicados en la model card (EPE dinamico normalizado medio, menor es mejor):

| Modelo | Frames de entrada | AV2 test ↓ | AV2 val ↓ |
|---|---|---:|---:|
| DeltaFlow + RVLoss | 5 | 0,163 | 0,179 |
| DeFlow + RVLoss | 2 | 0,256 | 0,262 |

Desglose por clase en AV2 test (DeltaFlow + RVLoss): coche 0,116; otros vehiculos 0,154; peaton 0,242; usuario vulnerable con ruedas 0,141; EPE de tres vias 2,95 cm. Para DeFlow + RVLoss: coche 0,160; otros vehiculos 0,254; peaton 0,391; usuario vulnerable con ruedas 0,218; EPE de tres vias 3,63 cm. No se han publicado en la informacion disponible resultados comparativos frente a otros metodos fuera de los incluidos en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,3 GB, por lo que los pesos son ligeros y caben holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; al ser un modelo de vision 3D sobre nubes de puntos, se recomienda una GPU con soporte CUDA (por ejemplo, RTX 3090/4090 o A100/H100) para procesar lotes de secuencias LiDAR con comodidad.
- Cabe en GPU de consumo: si, dado el tamano reducido de los checkpoints; se requiere confirmar los requisitos exactos de memoria segun el tamano de lote.
- Opciones de despliegue: el codigo oficial (repositorio `tudelft-iv/RVLoss`) con entorno conda `opensf`, scripts `eval.py` y `save.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Frames | AV2 test EPE ↓ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| RVLoss (DeltaFlow) | DeltaFlow | 5 | 0,163 | BSD-3-Clause | Hugging Face + GitHub |
| RVLoss (DeFlow) | DeFlow | 2 | 0,256 | BSD-3-Clause | Hugging Face + GitHub |
| DeFlow (sin RVLoss) | DeFlow | 2 | no disponible | no disponible | paper arXiv 2401.16122 |
| DeltaFlow (sin RVLoss) | DeltaFlow | 5 | no disponible | no disponible | paper arXiv 2508.17054 |

La informacion disponible no incluye resultados de otros metodos de scene flow comparables (por ejemplo, baselines supervisados del reto AV2), por lo que la comparativa se limita a los dos backbones incluidos y sus papers de referencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso fuera de scene flow LiDAR no es aplicable.
- Entrenado exclusivamente en Argoverse 2 (split de entrenamiento del sensor); el rendimiento puede degradarse en otros sensores, condiciones meteorologicas o dominios geograficos distintos.
- Al ser auto-supervisado, puede heredar sesgos de la distribucion de escenas de AV2 y presentar errores sistematicos en clases poco representadas.
- Riesgo de predicciones de flujo erroneas en objetos ocluidos, en movimiento no rigido o en puntos con poca informacion geometrica; la evaluacion por clases muestra un EPE notablemente mayor en peatones (0,242 en DeltaFlow) que en coches (0,116).
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la clausula de exencion de responsabilidad; se debe citar tambien OpenSceneFlow y el backbone correspondiente.
- Los checkpoints dependen del codigo y del entorno `opensf` de OpenSceneFlow; cambios de version pueden afectar a la carga de los pesos.
- No se han publicado datos de latencia, throughput ni requisitos exactos de VRAM, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ShimingWang/RVLoss
- Paper (arXiv): https://arxiv.org/abs/2608.18864
- Codigo: https://github.com/tudelft-iv/RVLoss
- Pagina del proyecto: https://tudelft-iv.github.io/RVLoss/
- OpenSceneFlow: https://github.com/KTH-RPL/OpenSceneFlow
- Paper DeFlow: https://arxiv.org/abs/2401.16122
- Paper DeltaFlow: https://arxiv.org/abs/2508.17054
