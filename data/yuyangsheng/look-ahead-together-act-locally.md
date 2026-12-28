# YuYangSheng/Look-Ahead-Together-Act-Locally

## Resumen
Look Ahead Together, Act Locally es un conjunto de checkpoints para manipulacion multi-robot desarrollado por Yu-Yang Sheng y colaboradores (NVidia Research y Universidad Nacional de Taiwan segun la afiliacion del paper). El trabajo propone un "cerebro predictivo compartido" (Brain) que procesa observaciones e instrucciones de lenguaje y genera representaciones latentes que guian a un conjunto de expertos de accion por brazo, entrenados con difusion (diffusion policy). El objetivo es resolver tareas de manipulacion cooperativa en las que varios brazos roboticos deben coordinarse bajo una instruccion comun.

El Brain se construye sobre el backbone Prismatic Qwen2.5-0.5B (con torres de vision congeladas DINOv2 y SigLIP 2 descargadas de `timm`) y se entrena para predecir caracteristicas de VGGT-1B. El conjunto incluye 16 Action Experts por brazo (`experts/dp_<Task>_arm<i>.pt`), un experto compartido sin cerebro tras pretraining monorobot (`stage_a/ae_shared.pt`) y una cache de embeddings de instrucciones congelados. El repositorio ocupa 12,4 GB y se publica bajo licencia mixta: MIT para los expertos y adaptadores, con restricciones heredadas de VGGT-1B (CC-BY-NC-4.0) para el Brain.

Es relevante porque demuestra que un modelo de vision-lenguaje pequeno (0,5B) puede actuar como planificador predictivo compartido entre varios robots, alcanzando una tasa de exito media del 86,8 % en seis tareas de RoboFactory, sin necesidad de un VLM de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (Prismatic Qwen2.5-0.5B con vision towers DINOv2 + SigLIP 2 congeladas) como Brain + diffusion policy experts por brazo |
| Parametros totales | No disponible (Brain ~0,5B; 16 Action Experts por brazo; tamano de repo 12,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | No disponible (instrucciones en ingles segun dataset RoboFactory) |
| Licencia | Mixta: MIT para Action Experts, adaptadores y Stage-A expert; el Brain hereda restricciones de VGGT-1B (CC-BY-NC-4.0). Ver model card |
| Formato de pesos | PyTorch `.pt` (brain.pt, experts/dp_<Task>_arm<i>.pt, stage_a/ae_shared.pt, lang_cache/<fingerprint>.pt) |

## Arquitectura y entrenamiento
El sistema se organiza en dos niveles. Un Brain compartido, inicializado desde Prismatic Qwen2.5-0.5B con torres DINOv2 y SigLIP 2 congeladas, procesa la instruccion de lenguaje y las observaciones visuales y produce representaciones predictivas que se pasan a los expertos. Cada brazo dispone de un Action Expert entrenado con diffusion policy que consume esas representaciones a traves de adaptadores de guia (`guidance adapters`). Durante el entrenamiento se anade un decodificador de alineamiento que solo se usa en la fase de entrenamiento y no se despliega en inferencia.

El Brain se entrena para predecir caracteristicas de VGGT-1B, lo que introduce una senal de supervision de representaciones geometricas sin necesidad de etiquetas manuales. El pipeline incluye una etapa previa (Stage A) de pretraining monorobot que produce `ae_shared.pt`, un experto compartido sin cerebro que sirve como inicializacion. El trabajo no reporta el numero de tokens ni la composicion exacta del dataset de entrenamiento en la informacion disponible.

## Capacidades
- Generacion de acciones por brazo para manipulacion robotica multibrazo mediante diffusion policy.
- Interpretacion de instrucciones en lenguaje natural (embeddings SigLIP 2 cacheados).
- Prediccion de representaciones visuales y geometricas (alineacion con VGGT-1B).
- Coordinacion multi-robot: el Brain comparte plano y los expertos ejecutan localmente.
- Tareas cooperativas verificadas en RoboFactory: LiftBarrier, PlaceFood, TwoRobotsStackCube, CameraAlignment, ThreeRobotsStackCube y TakePhoto.
- No soporta tool calling, agentes genericos, vision generativa ni audio.

## Casos de uso
- Manipulacion cooperativa de dos brazos: el Brain genera el contexto compartido y cada expert ejecuta su accion para tareas como TwoRobotsStackCube o PlaceFood, con tasas de exito del 80,8 % y 81,3 % respectivamente.
- Lineas de ensamblaje con tres robots: ThreeRobotsStackCube valida la coordinacion de tres expertos bajo un mismo Brain (85,4 %).
- Control de barreras y mecanismos moviles: LiftBarrier, con 97,0 % de exito, sirve como caso de estudio de tareas con contacto fisico prolongado.
- Orientacion de camaras y sensores: CameraAlignment (97,4 %) demuestra el uso del Brain para tareas que requieren accion sobre el propio equipo de percepcion.
- Investigacion en diffusion policy multi-agente: el repositorio incluye configuracion de evaluacion (`run/06_eval.sh`) que permite reproducir los resultados y comparar variantes de guidance adapters.
- Transferencia a partir de pretraining monorobot: `stage_a/ae_shared.pt` puede usarse como punto de partida para nuevos brazos antes de entrenar con un Brain compartido.
- Benchmark academico de representaciones predictivas: la alineacion con VGGT-1B sirve para estudiar el uso de modelos de vision-lenguaje pequenos como planificadores en robotica.
- Fotografia autonomica multi-robot: TakePhoto (78,6 %) es aplicable a flujos donde varios brazos deben posicionar camaras o muestras.

## Benchmarks y rendimiento

Tasas de exito (%) en seis tareas de RoboFactory segun la Tabla 1 del paper (media de tres entrenamientos, 300 episodios por tarea). Los checkpoints publicados corresponden a una sola ejecucion; espere una variabilidad de unos pocos puntos por tarea.

| Tarea | Success rate (%) |
|---|---:|
| LiftBarrier | 97,0 |
| PlaceFood | 81,3 |
| TwoRobotsStackCube | 80,8 |
| CameraAlignment | 97,4 |
| ThreeRobotsStackCube | 85,4 |
| TakePhoto | 78,6 |
| **Media** | **86,8 ± 3,0** |

No se han publicado resultados en otros benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- El Brain (~0,5B) mas 16 Action Experts y torres de vision congeladas implican un consumo de VRAM no cuantificado en la model card; el repo pesa 12,4 GB en `.pt`.
- No hay datos de latencia ni throughput publicados.
- Despliegue previsto segun el repo: entorno Python con `bash run/00_setup.sh`, `run/download_pretrained.sh` y `run/06_eval.sh`; no se mencionan vLLM, llama.cpp ni Ollama.
- El checkpoint no incluye pesos de DINOv2 ni SigLIP 2: se descargan de `timm` al construir el modelo.
- No se indica compatibilidad con GPUs consumer; la inferencia de diffusion policy suele ejecutarse en GPU, pero el paper no reporta minimos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Look Ahead Together, Act Locally | Brain ~0,5B + 16 expertos | No disponible | 86,8 ± 3,0 % media en RoboFactory | Mixta: MIT (expertos) / CC-BY-NC-4.0 (Brain via VGGT-1B) |
| Diffusion Policy (estandar) | No disponible | No disponible | No disponible en esta ficha | MIT (referencia comun) |
| Act / ACT (Action Chunking Transformer) | No disponible | No disponible | No disponible en esta ficha | MIT (referencia comun) |
| Prismatic Qwen2.5-0.5B (base del Brain) | ~0,5B | No disponible | No disponible en esta ficha | MIT (Qwen2.5 Apache-2.0) |

No se dispone de comparativas cuantitativas publicadas en la informacion proporcionada frente a other Diffusion Policy o ACT en las mismas tareas de RoboFactory.

## Limitaciones y advertencias
- Sesgos y dominio: entrenado exclusivamente sobre RoboFactory y coordinacion multi-robot; no hay evidencia de generalizacion a entornos fuera de distribucion.
- Alucinacion: al ser un modelo predictivo de caracteristicas y un policy de difusion, no genera texto libre, pero puede producir acciones no validas ante observaciones fuera del dominio de entrenamiento.
- El Brain se entreno para predecir caracteristicas de VGGT-1B, cuyos pesos son CC-BY-NC-4.0; la model card advierte de revisar dichos terminos antes de cualquier uso comercial del Brain. Los Action Experts y adaptadores si son MIT.
- No se declara ninguna linea base cuantitativa sobre datos fuera de RoboFactory; los resultados son de una sola ejecucion en los checkpoints publicados.
- No se dispone de contexto maximo, idiomas, cuantizaciones ni datos de latencia que permitan estimar despliegue en GPU consumer.
- El checkpoint depende de `timm` para DINOv2 y SigLIP 2, y de la cache de embeddings de instrucciones `lang_cache/<fingerprint>.pt`; sin ellos el modelo no puede ejecutarse.
- Los resultados del paper son media de tres ejecuciones; los checkpoints publicados pueden diferir ligeramente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YuYangSheng/Look-Ahead-Together-Act-Locally
- Dataset: https://huggingface.co/datasets/YuYangSheng/Look-Ahead-Together-Act-Locally
- Dataset RoboFactory: dataset FACEONG/RoboFactory_Dataset (referenciado en la model card, sin URL completa)
- Paper: https://openreview.net/forum?id=zt2ptiGCWN
- Project page: https://look-ahead-together.github.io
- Codigo: https://github.com/y-y-sheng/Look-Ahead-Together-Act-Locally
- Prismatic checkpoint base: https://huggingface.co/Stanford-ILIAD/prism-qwen25-extra-dinosiglip-224px-0_5b
- VGGT-1B: https://huggingface.co/facebook/VGGT-1B
