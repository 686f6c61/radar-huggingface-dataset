# pci-lab/epic-world-model

## Resumen

EpicWorldModel es una coleccion de checkpoints de modelos del mundo latentes estocasticos preentrenados, publicada por el laboratorio PCI (Princeton Computational Imaging) junto con el articulo "EpicWorldModel: Exploration-driven Planning with Latent World Models", aceptado en NeurIPS 2026. No es un modelo de lenguaje: es un world model orientado a robótica y control predictivo basado en modelos (MPC), que aprende la dinamica del entorno en un espacio latente y la usa para planificar acciones mediante exploracion.

La familia combina dos componentes tecnicos: un predictor de dinamica basado en JEPA (Joint Embedding Predictive Architecture) y un modulo de generacion de transiciones latentes con flow matching. Se publican dos variantes por tarea, `imf` (predictor iMeanFlow) y `fm` (predictor flow matching), entrenadas sobre entornos de OGBench (Visual PointMaze Giant, Visual AntMaze Giant, Visual Scene), Car Racing, LabMaze y RoboCasa NavigateKitchen.

El repositorio ocupa 1,1 GB y contiene 12 subcarpetas, cada una con un `config.json` y un `weights.pt` en el formato que lee `stable_worldmodel.wm.utils.load_pretrained`. Es relevante porque ofrece checkpoints listos para usar en planificacion guiada por exploracion con world models latentes, un area donde la mayoria de publicaciones solo liberan codigo y no pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model latente estocastico (LeWM_FM) con predictor JEPA y modulo de flow matching / iMeanFlow |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de dinamica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (pesos); el encoder DINOv3 de los modelos RoboCasa se distribuye bajo DINOv3 License de Meta |
| Formato de pesos | `weights.pt` (PyTorch) + `config.json` por subcarpeta, cargados con la libreria `stable_worldmodel` |

## Arquitectura y entrenamiento

Cada checkpoint es un `LeWM_FM`, un world model latente que predice la evolucion del entorno en un espacio de representacion en lugar de reconstruir pixeles. El predictor de dinamica se implementa de dos formas: iMeanFlow (`imf`) y flow matching (`fm`), dos variantes de generacion de transiciones latentes estocasticas. Los modelos de RoboCasa NavigateKitchen incorporan ademas un encoder visual congelado DINOv3-ViT-S/16, cuyos pesos no forman parte del repositorio y se descargan del repositorio oficial `facebook/dinov3-vits16-pretrain-lvd1689m` al construir el modelo.

El entrenamiento se realiza por tarea sobre entornos de benchmark: Visual PointMaze Giant, Visual AntMaze Giant y Visual Scene (OGBench), Car Racing, LabMaze y RoboCasa NavigateKitchen. La model card indica la epoca de cada checkpoint (63, 69 o 100, segun la variante). No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO, que no aplican a este tipo de modelo. La innovacion principal es el esquema de planificacion guiada por exploracion (exploration-driven planning) descrito en el articulo, que utiliza el world model latente dentro de un bucle de control predictivo por modelos.

## Capacidades

- Prediccion de la dinamica del entorno en espacio latente para tareas de control y navegacion.
- Planificacion mediante control predictivo por modelos (MPC) con el world model como simulador interno.
- Planificacion guiada por exploracion (exploration-driven planning), con presets de evaluacion especificos por checkpoint.
- Aprendizaje por refuerzo asistido por world model (entorno simulado para entrenamiento de politicas).
- Soporte de tareas visuales: los checkpoints `visual_*` y `robocasa_*` procesan observaciones visuales; los de RoboCasa usan el encoder DINOv3-ViT-S/16 congelado.
- Evaluacion en entornos discretos y continuos: laberintos 2D (PointMaze, AntMaze, LabMaze), conduccion (Car Racing) y navegacion robotica de interior (RoboCasa NavigateKitchen).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Navegacion robotica en interiores: los checkpoints `robocasa_nav_kitchen_*_dino3` permiten planificar trayectorias en cocinas simuladas de RoboCasa usando observaciones visuales codificadas con DINOv3 y el world model como simulador de transiciones.
- Control de robots moviles en laberintos: los modelos `visual_pointmaze_giant` y `visual_antmaze_giant` sirven para evaluar y desarrollar algoritmos de planificacion en entornos OGBench con observaciones visuales y recompensas dispersas.
- Investigacion en model-based reinforcement learning: los checkpoints actuan como entorno latente para entrenar politicas sin interaccion real con el simulador, reduciendo el coste de muestreo en tareas de control.
- Desarrollo de algoritmos de MPC con world models: el par `imf`/`fm` por tarea permite comparar dos predictores de dinamica estocastica bajo el mismo protocolo de evaluacion.
- Benchmarking de planificacion guiada por exploracion: los presets `+experiment=*_explore` permiten reproducir los resultados del articulo en Car Racing, LabMaze y OGBench con un solo comando.
- Prototipado de conduccion autonoma en simulacion: el checkpoint `car_racing_fm`/`car_racing_imf` sirve como base para experimentos de planificacion en entornos de conduccion 2D antes de escalar a simuladores mas complejos.
- Evaluacion comparativa de arquitecturas JEPA frente a predictores de flujo: util para grupos que investigan representaciones latentes para control y quieren una linea base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo de NeurIPS 2026 y a la pagina del proyecto para los resultados experimentales, pero no incluye tablas de metricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,1 GB, por lo que cada checkpoint individual es del orden de decenas o cientos de megabytes, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible. Al tratarse de modelos con encoder visual ViT y predictor latente, se espera que quepan en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible (sin datos oficiales).
- Opciones de despliegue: la libreria `stable_worldmodel` (carga con `swm.wm.utils.load_pretrained`) y el script `scripts/plan/eval_wm.py` del repositorio de codigo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Nota de dependencias: es necesario mantener `transformers` por debajo de la version 5.8, ya que versiones posteriores renombran los pesos de atencion del ViT y los checkpoints fallan al cargar. Los modelos de RoboCasa requieren aceptar la licencia de DINOv3 y ejecutar `hf auth login`, ademas de un entorno Python propio para el simulador RoboCasa.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la familia EpicWorldModel se situa en la categoria de world models latentes para control (JEPA + flow matching), donde alternativas habituales son DreamerV3 e Iris, pero no se han proporcionado parametros, contextos ni resultados que permitan una comparacion cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EpicWorldModel (pci-lab) | no disponible | no aplica | no disponible | Apache 2.0 (DINOv3 aparte) | Hugging Face, 12 checkpoints |
| Alternativas JEPA/flow matching | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades conversacionales ni multilingues.
- Los checkpoints estan especializados por tarea y entorno; no se ha documentado su generalizacion fuera del benchmark para el que fueron entrenados.
- Los modelos de RoboCasa dependen de un encoder DINOv3 externo con licencia propia de Meta, sujeto a aceptacion de terminos y a un repositorio con acceso restringido.
- La version de `transformers` debe ser inferior a 5.8; versiones posteriores rompen la carga de pesos del ViT.
- El simulador RoboCasa necesita un entorno Python independiente, lo que anade complejidad de despliegue.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni robustez fuera de distribucion en la informacion disponible.
- El uso comercial esta permitido por la licencia Apache 2.0 de los pesos, pero el encoder DINOv3 de los modelos RoboCasa queda fuera de esa licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/pci-lab/epic-world-model
- Articulo (arXiv): https://arxiv.org/abs/2610.05996
- Pagina del proyecto: https://princeton-computational-imaging.github.io/epic-world-model/
- Codigo: https://github.com/princeton-computational-imaging/epic-world-model
- Datasets: https://huggingface.co/datasets/pci-lab/epic-world-model
- Encoder DINOv3: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
