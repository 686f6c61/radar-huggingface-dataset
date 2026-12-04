# pci-lab/epic-world-model

## Resumen

EpicWorldModel es una coleccion de checkpoints preentrenados de modelos del mundo (world models) latentes estocasticos, publicada por el Princeton Computational Imaging Lab (pci-lab) junto al articulo "EpicWorldModel: Exploration-driven Planning with Latent World Models", aceptado en NeurIPS 2026. No es un modelo de lenguaje: es un conjunto de modelos del mundo orientados a planificacion y control predictivo (model-predictive control) en entornos visuales de refuerzo, entrenados sobre tareas de OGBench, Car Racing, LabMaze y RoboCasa.

Los checkpoints siguen la arquitectura LeWM_FM (world model latente con predictor generativo) y se distribuyen en dos variantes por tarea: una con predictor de flow matching (`fm`) y otra con predictor iMeanFlow (`imf`). El repositorio ocupa 1,1 GB y contiene doce subcarpetas, cada una con un `config.json` y un `weights.pt` que se cargan mediante la libreria `stable-worldmodel`.

Su relevancia actual radica en que proporciona pesos listos para evaluar planificacion guiada por exploracion en tareas de navegacion y control visual, un area donde la mayoria de publicaciones no liberan checkpoints. La licencia Apache 2.0 facilita su reutilizacion, con la excepcion del codificador DINOv3 que usan los modelos de RoboCasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model latente estocastico LeWM_FM con predictor de flow matching o iMeanFlow |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `weights.pt`, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de control visual, no linguistico) |
| Licencia | Apache 2.0 (pesos); el codificador DINOv3 de los modelos RoboCasa se rige por la DINOv3 License de Meta |
| Formato de pesos | `weights.pt` (PyTorch) mas `config.json` por checkpoint |

## Arquitectura y entrenamiento

Los checkpoints pertenecen a la familia LeWM_FM, un world model latente estocastico que aprende la dinamica del entorno en un espacio latente y genera predicciones futuras mediante un predictor generativo. Cada tarea se publica con dos predictores alternativos: flow matching (`fm`), que modela la transicion latente como un flujo continuo, e iMeanFlow (`imf`), una variante del anterior. Los modelos de RoboCasa incorporan ademas un codificador visual congelado DINOv3-ViT-S/16, cuyos pesos no se incluyen en el repositorio y se descargan desde `facebook/dinov3-vits16-pretrain-lvd1689m` al construir el modelo.

El entrenamiento se realiza sobre tareas de OGBench (Visual PointMaze Giant, Visual AntMaze Giant, Visual Scene), Car Racing, LabMaze y RoboCasa NavigateKitchen. La model card indica la epoca de cada checkpoint (entre 63 y 100), pero no detalla el numero de tokens, la composicion exacta de los datasets ni si se emplearon tecnicas de ajuste tipo RLHF o DPO. La innovacion central del trabajo es la planificacion guiada por exploracion (exploration-driven planning) sobre el world model latente, evaluada con presets `*_explore` en el script `eval_wm.py`.

## Capacidades

- Prediccion de dinamica futura en entornos visuales: dado un estado observado, el modelo genera trayectorias latentes y reconstruye observaciones futuras.
- Planificacion por control predictivo (model-predictive control): selecciona acciones optimizando recompensas predichas en el espacio latente.
- Planificacion guiada por exploracion: los presets `*_explore` permiten politicas que priorizan la reduccion de incertidumbre del world model.
- Navegacion visual en laberintos y escenas: tareas PointMaze, AntMaze, Scene, LabMaze y Car Racing.
- Control de robot movil en interiores: tarea RoboCasa NavigateKitchen con observaciones visuales codificadas por DINOv3.
- Aprendizaje por refuerzo basado en modelo: los checkpoints sirven como base para entrenamiento RL con `stable-worldmodel`.
- No soporta generacion de texto, tool calling, agentes linguisticos ni capacidades multilingues.

## Casos de uso

- Navegacion de robot movil en interiores: los checkpoints `robocasa_nav_kitchen_*_dino3` permiten planificar rutas en una cocina simulada usando observaciones visuales, adecuados para prototipar politicas de navegacion antes de transferir a un robot real.
- Investigacion en model-based RL: sirven como world model preentrenado para comparar algoritmos de planificacion (MPC, CEM, planificacion por exploracion) sin entrenar desde cero.
- Evaluacion de predictores generativos: la pareja `fm`/`imf` por tarea permite medir el impacto del predictor de flow matching frente a iMeanFlow en la calidad de la planificacion.
- Benchmark de navegacion en OGBench: los checkpoints de PointMaze Giant y AntMaze Giant permiten reproducir los resultados del articulo con los presets de evaluacion publicados.
- Simulacion de conduccion: el checkpoint `car_racing_fm` sirve para estudiar control visual en un entorno de conduccion 2D con dinamica continua.
- Desarrollo de entornos de evaluacion: la integracion con `stable-worldmodel` y `eval_wm.py` facilita construir pipelines de evaluacion estandarizados para nuevos world models.
- Docencia y divulgacion: el tamano del repositorio (1,1 GB) y la licencia Apache 2.0 permiten desplegar los modelos en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (retorno medio, tasa de exito, error de prediccion) ni comparaciones numericas con otros world models.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 1,1 GB en total, por lo que cada checkpoint individual es sustancialmente menor, pero no se especifica el numero de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de los pesos sugiere que podrian caber en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: libreria `stable-worldmodel` (carga via `swm.wm.utils.load_pretrained`), script `scripts/plan/eval_wm.py` del repositorio de codigo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requisito adicional: mantener `transformers` por debajo de la version 5.8, ya que versiones posteriores renombran los pesos de atencion del ViT y los checkpoints fallan al cargar.
- Los modelos de RoboCasa requieren aceptar la licencia de DINOv3, ejecutar `hf auth login` y disponer de un entorno Python propio para el simulador RoboCasa.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros world models comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse en entornos simulados concretos, el modelo puede no generalizar fuera de la distribucion de esas tareas.
- Riesgo de alucinacion: como world model generativo, puede producir predicciones latentes plausibles pero incorrectas, especialmente en estados poco representados durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica soporte linguistico; el modelo no procesa texto.
- Restricciones de licencia: los pesos son Apache 2.0, pero el codificador DINOv3 de los modelos RoboCasa se distribuye bajo la DINOv3 License de Meta y no esta incluido en el repositorio.
- Dependencia de version: cargar los checkpoints con `transformers` 5.8 o superior provoca fallos por el renombrado de pesos del ViT.
- Entorno de ejecucion: el simulador RoboCasa necesita un entorno Python aislado; la evaluacion de esas tareas no es trivial.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion externa.
- Fecha de publicacion: los metadatos indican creacion en diciembre de 2026, coherente con la aceptacion en NeurIPS 2026, pero conviene verificar la version definitiva del articulo antes de citar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pci-lab/epic-world-model
- Pagina del proyecto: https://princeton-computational-imaging.github.io/epic-world-model/
- Codigo: https://github.com/princeton-computational-imaging/epic-world-model
- Datasets: https://huggingface.co/datasets/pci-lab/epic-world-model
- Codificador DINOv3 (RoboCasa): https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Guia de RoboCasa: `docs/guides/robocasa.md` en el repositorio de codigo
