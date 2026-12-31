# YuYangSheng/Look-Ahead-Together-Act-Locally

## Resumen

Look Ahead Together, Act Locally es un sistema de politicas de difusion para manipulacion robotica multi-robot desarrollado por Yu-Yang Sheng y colaboradores (equipo de Yu-Chiang Frank Wang), presentado en el paper arXiv:2612.45387 y aceptado en OpenReview. El modelo resuelve el problema de coordinar varios brazos roboticos que deben actuar de forma cooperativa en tareas de manipulacion (apilar cubos, colocar comida, alinear camaras, levantar barreras), combinando un "cerebro" predictivo compartido con expertos de accion por brazo.

La arquitectura se divide en tres componentes: un Brain compartido construido sobre Prismatic Qwen2.5-0.5B (con torres de vision congeladas DINOv2 y SigLIP 2), 16 expertos de accion por brazo con adaptadores de guiado, y un experto compartido sin cerebro resultante de un preentrenamiento de un solo robot (Stage A). El Brain se entrena para predecir caracteristicas de VGGT-1B, un modelo de reconstruccion 3D, lo que aporta una representacion predictiva compartida entre robots.

Es relevante ahora porque propone una separacion limpia entre percepcion/prediccion compartida y actuacion local por robot, con resultados de tasa de exito del 86,8 % de media en seis tareas del benchmark RoboFactory, y porque publica checkpoints, codigo y dataset de forma abierta, algo poco comun en manipulacion multi-robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cerebro predictivo compartido (Prismatic Qwen2.5-0.5B + torres de vision congeladas DINOv2 y SigLIP 2) mas 16 expertos de accion de difusion por brazo con adaptadores de guiado; experto compartido Stage A sin cerebro |
| Parametros totales | No disponible (el Brain parte de Qwen2.5-0.5B; el total agregado de los 16 expertos no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en punto flotante PyTorch `.pt`; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (las instrucciones se codifican con embeddings de SigLIP 2 congelados en `lang_cache/`) |
| Licencia | Mixta: expertos de accion, adaptadores y experto Stage A bajo MIT; el Brain deriva de Prismatic (MIT, Qwen2.5-0.5B Apache-2.0) y se entreno para predecir caracteristicas de VGGT-1B (CC-BY-NC-4.0), por lo que su uso comercial requiere revisar esos terminos |
| Formato de pesos | PyTorch `.pt` (`brain/brain.pt`, `experts/dp_<Task>_arm<i>.pt`, `stage_a/ae_shared.pt`, `lang_cache/<fingerprint>.pt`) |

## Arquitectura y entrenamiento

El sistema sigue un esquema "mirar juntos hacia delante, actuar localmente". El Brain compartido es un modelo Prismatic basado en Qwen2.5-0.5B con torres de vision DINOv2 y SigLIP 2 congeladas (descargadas de `timm` al construir el modelo); se entrena el modelo de lenguaje, el proyector y un decodificador de alineamiento que solo se usa durante el entrenamiento. El objetivo de entrenamiento del Brain es predecir caracteristicas de VGGT-1B, un modelo de reconstruccion 3D de 1B parametros, lo que proporciona una representacion predictiva compartida entre todos los robots. Los expertos de accion son politicas de difusion, uno por brazo y tarea (16 en total), con adaptadores de guiado que condicionan la accion local sobre la representacion del Brain.

El entrenamiento se estructura en etapas: un preentrenamiento Stage A de un solo robot que produce el experto compartido `ae_shared.pt` sin cerebro, seguido del entrenamiento conjunto con el Brain y los expertos por brazo. Las instrucciones de lenguaje se precomputan como embeddings congelados de SigLIP 2 almacenados en `lang_cache/`. No se han publicado en la informacion disponible datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO; el entrenamiento es de tipo imitacion con politicas de difusion sobre el dataset RoboFactory y el dataset propio `YuYangSheng/Look-Ahead-Together-Act-Locally`.

## Capacidades

- Manipulacion robotica multi-robot cooperativa: tareas con dos y tres robots (TwoRobotsStackCube, ThreeRobotsStackCube) y tareas de un solo brazo en escenarios compartidos (LiftBarrier, PlaceFood, CameraAlignment, TakePhoto).
- Politicas de accion de difusion condicionadas por instruccion en lenguaje natural codificada con embeddings de SigLIP 2.
- Prediccion de representaciones 3D futuras mediante el Brain entrenado contra caracteristicas de VGGT-1B.
- Percepcion visual multimodal con torres DINOv2 y SigLIP 2 congeladas.
- Guiado local por brazo mediante adaptadores que traducen la representacion compartida en acciones especificas de cada robot.
- Evaluacion y despliegue reproducibles mediante scripts de descarga y evaluacion incluidos en el repositorio.
- Soporte de tool calling, agentes, modo pensamiento, audio o generacion de texto general: no disponibles (el modelo esta especializado en control robotico, no en tareas de NLP general).

## Casos de uso

- Apilado cooperativo de cubos con dos brazos: el modelo coordina dos robots mediante el Brain compartido y expertos locales, adecuado porque la tarea TwoRobotsStackCube alcanza un 80,8 % de exito en el benchmark RoboFactory.
- Apilado cooperativo con tres brazos: escenario de mayor complejidad donde el reparto de roles entre robots es critico; el modelo obtiene un 85,4 % en ThreeRobotsStackCube.
- Levantamiento conjunto de barreras (LiftBarrier): tarea de coordinacion precisa con un 97,0 % de exito, util para entornos de laboratorio o almacen donde varios robots deben sostener y mover un objeto rigido.
- Colocacion de alimentos (PlaceFood): manipulacion de objetos deformables o pequenos con un 81,3 % de exito, aplicable a entornos de manipulacion de comida o laboratorio.
- Alineacion de camaras entre robots (CameraAlignment): el Brain predictivo permite coordinar poses relativas con un 97,4 % de exito, util en tareas de calibracion o vision multi-camara cooperativa.
- Toma de fotografias coordinada (TakePhoto): un robot sujeta o posiciona mientras otro captura, con un 78,6 % de exito; aplicable a inspeccion y documentacion automatizada.
- Investigacion en politicas de difusion multi-robot: los checkpoints y el codigo de evaluacion permiten reproducir el benchmark y servir de base para nuevos experimentos con el Brain o los adaptadores.

## Benchmarks y rendimiento

Resultados de tasa de exito (%) en seis tareas de RoboFactory, segun la Tabla 1 del paper (media de tres ejecuciones de entrenamiento, 300 episodios por tarea). Los checkpoints publicados corresponden a una sola ejecucion, por lo que cabe esperar unos puntos de variacion por tarea.

| Tarea | Tasa de exito (%) |
|---|---|
| LiftBarrier | 97,0 |
| PlaceFood | 81,3 |
| TwoRobotsStackCube | 80,8 |
| CameraAlignment | 97,4 |
| ThreeRobotsStackCube | 85,4 |
| TakePhoto | 78,6 |
| Media | 86,8 ± 3,0 |

No se han publicado en la informacion disponible comparaciones numericas con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 12,4 GB, lo que da una cota superior del espacio en disco necesario para todos los checkpoints (Brain, 16 expertos, Stage A y cache de lenguaje); la VRAM real depende de cuantos expertos se carguen simultaneamente y del tamano de las torres de vision congeladas.
- GPU recomendadas: no disponibles. El Brain parte de Qwen2.5-0.5B con torres DINOv2 y SigLIP 2, y el entrenamiento se hace contra caracteristicas de VGGT-1B, pero no se publican requisitos de GPU.
- Cabe en GPU de consumo: no disponible; no se indica.
- Opciones de despliegue: scripts de evaluacion del repositorio (`run/00_setup.sh`, `run/download_pretrained.sh`, `run/06_eval.sh`) con configuracion mediante `BRAIN_CKPT` y `DP_DIR`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con modelos similares. Como referencia del propio sistema, el articulo reporta la media de 86,8 ± 3,0 % en las seis tareas de RoboFactory, pero no se incluyen resultados de lineas base ni de alternativas.

| Modelo | Parametros | Contexto | Rendimiento (RoboFactory) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Look Ahead Together, Act Locally | No disponible (Brain sobre Qwen2.5-0.5B + 16 expertos) | No disponible | 86,8 ± 3,0 % medio en 6 tareas | Mixta (MIT + CC-BY-NC-4.0 en el Brain) | Checkpoints, codigo y dataset publicos |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo entrenado en un benchmark acotado de manipulacion, cabe esperar sesgos hacia las condiciones y objetos de RoboFactory.
- Riesgo de alucinacion o fallo: no disponible; en politicas de difusion el fallo se manifiesta como acciones no validas, no como texto inventado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se indican; las instrucciones se codifican con embeddings de SigLIP 2 congelados, por lo que el modelo no genera lenguaje.
- Restricciones de licencia para uso comercial: el Brain se entreno para predecir caracteristicas de VGGT-1B, cuyos pesos son CC-BY-NC-4.0; hay que revisar esos terminos antes de cualquier uso comercial del Brain. Los expertos, adaptadores y el experto Stage A son MIT.
- Produccion: los checkpoints publicados corresponden a una sola ejecucion de entrenamiento, con una variacion esperada de unos puntos por tarea respecto a la media de tres ejecuciones del paper; no se publican requisitos de hardware ni latencias.
- El modelo esta especializado en manipulacion robotica multi-robot y no es un modelo de lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/YuYangSheng/Look-Ahead-Together-Act-Locally
- Paper (OpenReview): https://openreview.net/forum?id=zt2ptiGCWN
- arXiv: https://arxiv.org/abs/2612.45387
- Pagina del proyecto: https://look-ahead-together.github.io
- Codigo: https://github.com/y-y-sheng/Look-Ahead-Together-Act-Locally
- Dataset: https://huggingface.co/datasets/YuYangSheng/Look-Ahead-Together-Act-Locally
- Dataset RoboFactory: https://huggingface.co/datasets/FACEONG/RoboFactory_Dataset
- Checkpoint Prismatic base: https://huggingface.co/Stanford-ILIAD/prism-qwen25-extra-dinosiglip-224px-0_5b
- Modelo VGGT-1B: https://huggingface.co/facebook/VGGT-1B
