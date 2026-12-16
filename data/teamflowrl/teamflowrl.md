# teamflowrl/TeamFlowRL

## Resumen

TeamFlowRL es un metodo de aprendizaje por refuerzo multiagente (MARL) que combina politicas generativas de flow matching con optimizacion online mediante MAPPO. Lo desarrolla un equipo de la Universidad Sun Yat-sen (Guowei Zou, Beiwen Zhang, Haitao Wang, Hong Hong, Zhiquan Chen y Hejun Wu) y se publica como articulo en arXiv (2611.32645) junto con el repositorio de codigo y este repositorio de checkpoints en Hugging Face.

El problema que aborda es la coordinacion descentralizada de agentes: cada agente actua solo con su observacion local, sin comunicacion explicita, y debe aprender politicas coordinadas. La propuesta preentrena offline una politica de flow matching por agente y despues la ajusta online con MAPPO, ponderando el ratio de la trayectoria completa de denoising con una ventaja compartida de equipo y recortando cada ratio por separado.

El repositorio contiene 50 configuraciones: 45 de benchmarks multiagente (SMAC, MPE, MaMuJoCo, OMIGA-MaMuJoCo y SMACv2) y 5 de robots simulados (ManiSkill3 y RoboFactory), con checkpoints `pretrained.pt` (politica offline) y `teamflowrl_step<N>.pt` (politica tras N pasos online). El tamano del repositorio es de 2,5 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de flow matching descentralizada por agente (trayectoria de denoising de diez pasos) optimizada online con MAPPO |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de entorno) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, cargables con `torch.load(path, map_location="cpu", weights_only=False)`) |

## Arquitectura y entrenamiento

Cada agente dispone de una politica de flow matching descentralizada que genera acciones a partir de su observacion local mediante una trayectoria de denoising de diez pasos. El entrenamiento se divide en dos fases: un preentrenamiento offline sobre los datasets publicos de cada benchmark (OG-MARL para SMAC, SMACv2 y MaMuJoCo; datasets OMIGA; datasets de MPE usados en trabajos previos de MARL offline) y un ajuste online con MAPPO. En la actualizacion online, el ratio de la trayectoria completa de cada agente se pondera con una ventaja compartida de equipo y se recorta de forma independiente por agente.

En robotica, el preentrenamiento usa demostraciones exitosas de ManiSkill3 y demostraciones grabadas de un experto PPO para RoboFactory. La politica con camara se destila de un profesor basado en estado mediante DAgger. Los checkpoints de benchmark se toman en el paso online del resultado reportado (como maximo 50 millones de pasos) y los de robot son los checkpoints finales del ajuste online.

## Capacidades

- Control y coordinacion multiagente en entornos de simulacion: SMAC, SMACv2, MPE, MaMuJoCo y OMIGA-MaMuJoCo.
- Politicas descentralizadas: cada agente actua solo con su observacion local, sin comunicacion explicita entre agentes.
- Generacion de acciones mediante flow matching con trayectoria de denoising de diez pasos.
- Ajuste online desde una politica preentrenada offline (esquema offline-to-online).
- Manipulacion bimanual simulada en ManiSkill3 (TwoRobotPickCube, TwoRobotStackCube, TwoRobotStackCube-HandsAway) y RoboFactory (TwoRobotsStackCube).
- Politicas basadas en estado y en camara (la variante de camara se obtiene por destilacion con DAgger).
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Investigacion en MARL: punto de partida reproducible para comparar metodos offline-to-online en SMAC, SMACv2, MPE y MaMuJoCo usando los checkpoints `pretrained.pt` y `teamflowrl_step<N>.pt`.
- Coordinacion de equipos en entornos de simulacion tipo StarCraft: evaluar politicas descentralizadas en tareas como `5m_vs_6m` con el script `eval.evaluate_main_table` y las semillas de evaluacion 10000, 80000 y 90000.
- Manipulacion bimanual en robotica simulada: usar los checkpoints de ManiSkill3 (`TwoRobotStackCube` en variantes de estado y camara) para estudiar politicas de dos brazos antes de transferir a hardware.
- Destilacion estado-a-camara: reutilizar la receta DAgger del proyecto para obtener politicas que actuan a partir de imagenes en tareas de manipulacion.
- Ajuste fino online desde politicas offline: apuntar `source_checkpoint` o `CKPT_ROOT` a `pretrained.pt` para continuar el entrenamiento con MAPPO en un entorno o tarea concreta.
- Reproduccion de resultados: el repositorio incluye `checkpoints.csv` con configuracion, ejecucion, pasos online, tamano y SHA-256, lo que permite verificar integridad y reproducir las celdas de la tabla principal.
- Estudio de variantes de algoritmo: el proyecto documenta variantes (`bounded_mean`, `rev2`, `rev1_kl_backtrack`, `minibatch_kl`, `chunked_rollout_kl`) asociadas a celdas concretas, utiles para analisis de ablacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona una tabla principal de resultados y animaciones de benchmarks multiagente y manipulacion bimanual, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 2,5 GB, pero el tamano por checkpoint no se detalla en la informacion proporcionada; `checkpoints.csv` incluye el tamano de cada fichero.
- GPU recomendadas: no disponible. Los checkpoints son ficheros PyTorch estandar y pueden cargarse en CPU con `map_location="cpu"`; la evaluacion se ejecuta en los simuladores de cada benchmark.
- Cabe en GPU consumer: no disponible, al no publicarse el tamano por checkpoint ni los requisitos de los simuladores.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) y evaluacion mediante los scripts del repositorio de codigo (`eval.evaluate_main_table` para benchmarks y `robots/core/evaluate.py` para robots). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, la model card menciona BC+MAPPO en el contexto de manipulacion bimanual, pero sin cifras que permitan una comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeamFlowRL | no disponible | no aplica | no disponible | MIT | Hugging Face + GitHub |
| BC+MAPPO | no disponible | no aplica | no disponible | no disponible | no disponible |
| Alternativas MARL offline-to-online | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision general ni multilingues; su uso se limita a control y coordinacion en los entornos soportados.
- Los checkpoints dependen de los simuladores y datasets de cada benchmark (SMAC, SMACv2, MPE, MaMuJoCo, OMIGA-MaMuJoCo, ManiSkill3, RoboFactory), que no se incluyen en el repositorio y deben configurarse segun el codigo.
- Las rutas guardadas en las configuraciones son relativas (`outputs/`, `${DATA_ROOT}/`), por lo que es necesario respetar la estructura de directorios del proyecto.
- Algunas celdas de benchmark se entrenaron con variantes de codigo del repositorio; es obligatorio pasar el mismo `--variant` al evaluar o los resultados no seran comparables.
- Los checkpoints de benchmark corresponden al paso online del resultado reportado (hasta 50 millones de pasos) y los de robot al checkpoint final; no son necesariamente los mejores en todos los casos.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento ni sobre los simuladores empleados.
- No se publican datos de sesgos, robustez fuera de distribucion ni riesgos de alucinacion, que no aplican en el sentido habitual al no ser un modelo generativo de texto.
- El articulo esta fechado en 2026 y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de usuarios y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/teamflowrl/TeamFlowRL
- Pagina del proyecto: https://teamflowrl.github.io/
- Articulo (arXiv): https://arxiv.org/abs/2611.32645
- Codigo: https://github.com/teamflowrl/TeamFlowRL
- Video: https://youtu.be/LGSe9EpH0lU
- Perfil de Guowei Zou: https://guowei-zou.github.io/Guowei-Zou/
- Perfil de Beiwen Zhang: https://beiwenzhang.github.io/BeiwenZhang/
- Perfil de Haitao Wang: https://scholar.google.com/citations?user=UxDBK_MAAAAJ&hl=en
- Perfil de Zhiquan Chen: https://github.com/jasonZQ-C
- Perfil de Hejun Wu: https://cse.sysu.edu.cn/teacher/WuHejun
