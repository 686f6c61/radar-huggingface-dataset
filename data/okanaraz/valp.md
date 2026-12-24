# okanaraz/VALP

## Resumen

VALP (Value-Aware Latent-Space Planning, planificacion en espacio latente consciente del valor) es un conjunto de modelos entrenados para aprendizaje por refuerzo jerarquico y basado en modelos, publicado por M. Okan Araz, Haldun Balim y Na Li en el articulo "Planning with Value-Aware Learned Goals for Hierarchical Reinforcement Learning" (ICLR 2027, arXiv:2612.31641). El repositorio de Hugging Face `okanaraz/VALP` reune los checkpoints de todos los politicas VALP y VALP-WM cuyos rollouts de evaluacion se muestran en la pagina del proyecto.

El objeto no es un modelo de lenguaje, sino un artefacto de investigacion en aprendizaje por refuerzo: redes de actores y criticos jerarquicos entrenadas en tareas de MuJoCo (AntMaze, AntFourRooms, AntPush, AntFall, Car Parking y PushT) en regimen denso, disperso, con observaciones de imagen y en variantes Large. Implementado en JAX/Flax, ocupa 5,0 GB e incluye configuraciones, checkpoints en formato msgpack y modelos del mundo congelados para las variantes VALP-WM.

Su relevancia radica en que permite reproducir y evaluar sin reentrenar tanto las politicas como los modelos del mundo preentrenados, incluyendo experimentos de transferencia de representacion de objetivo, cambios de horizonte de planificacion y variaciones en la dimension del subobjetivo. No esta pensado para despliegue en produccion ni para inferencia de texto: es un recurso de benchmarking y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politicas y modelos del mundo entrenados con el algoritmo VALP; redes implementadas en JAX/Flax; artefactos en formato flax msgpack) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un LLM; horizonte de planificacion configurable H = 5, 10, 15, 20, 25 en los experimentos `antmaze-large-h*`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | flax msgpack (`checkpoints/step_XXXXXXX.msgpack` con `variables` y `ema_variables`); modelos del mundo congelados en directorios orbax |

## Arquitectura y entrenamiento

VALP combina un actor-critico jerarquico con planificacion en un espacio latente aprendido y consciente del valor: un nivel alto genera subobjetivos en representacion latente y un nivel bajo los sigue, mientras el modelo del mundo se usa para planificar con un horizonte H y una dimension de subobjetivo d_g configurables. Las variantes VALP-WM congelan un modelo del mundo preentrenado (probablemente basado en JEPA, a juzgar por el parametro `algo.jepa_dynamics_path`) y planifican sobre el; las variantes `transfer-*` congelan la representacion de objetivo y el modelo del mundo y reentrenan solo el actor y el critico de alto nivel.

Los entrenamientos cubren 5 millones de pasos de entorno con checkpoints cada 1 millon en las tareas Ant (denso, disperso, imagen, Large), 10 millones de pasos con checkpoints cada 1 millon en los experimentos de transferencia, y 1 millon de pasos con checkpoints cada 200.000 en PushT (estado e imagen). En los experimentos `antmaze-large-h*` y `antmaze-large-dg*` se varia un hiperparametro a la vez respecto al valor por defecto H = 10, d_g = 30. No se detallan en la informacion disponible el numero de tokens ni la composicion del dataset (no aplica a RL), ni el uso de RLHF/DPO.

## Capacidades

- Control y navegacion en tareas continuas de MuJoCo: AntMaze (U-maze), AntFourRooms, AntPush, AntFall, Car Parking y PushT.
- Aprendizaje y ejecucion de politicas jerarquicas con subobjetivos en espacio latente.
- Planificacion en espacio latente con control del horizonte H y de la dimension del subobjetivo d_g.
- Aprendizaje basado en modelos con modelo del mundo preentrenado (variantes VALP-WM).
- Transferencia de representacion de objetivo ante cambios de la posicion de reset (variantes `transfer-*`).
- Operacion bajo recompensa densa y dispersa.
- Operacion con observaciones de imagen ademas de observaciones de estado.
- No soporta generacion de texto, tool calling, razonamiento multi-paso en lenguaje natural ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados del articulo: cargar los checkpoints con `load_valp.py` y evaluar las politicas en los mismos checkpoints que la pagina del proyecto, lo que permite replicar las figuras de evaluacion sin reentrenar.
- Comparacion de recompensa densa frente a dispersa: usar los pares `*-dense` y `*-sparse` (AntMaze, AntFourRooms, AntPush, AntFall) para aislar el efecto del diseno del reward en el aprendizaje jerarquico.
- Estudio de planificacion con distintos horizontes: los modelos `antmaze-large-h5`, `-h15`, `-h20` y `-h25` permiten analizar el compromiso entre horizonte de planificacion, coste computacional y exito en AntMaze Large.
- Analisis de la dimension del subobjetivo: los modelos `antmaze-large-dg10`, `-dg20`, `-dg40` y `-dg50` sirven para estudiar como varia el rendimiento con d_g respecto al valor por defecto d_g = 30.
- Evaluacion de transferencia de representacion: los checkpoints `transfer-antmaze` y `transfer-antfourrooms` (posicion de reset desplazada) permiten medir la reutilizacion de la representacion de objetivo y del modelo del mundo congelados.
- Benchmark de aprendizaje por refuerzo desde imagenes: los modelos `*-image` y `pusht-image`/`pusht-image-wm` permiten comparar politicas con observaciones visuales frente a las de estado en las mismas tareas.
- Validacion de modelos del mundo preentrenados: las variantes `pusht-state-wm` y `pusht-image-wm`, junto con `pretrained_world_models/`, permiten estudiar la planificacion sobre dinamicas congeladas en lugar de aprendidas en linea.
- Uso como linea base para nuevas investigaciones en RL jerarquico: los checkpoints a pasos intermedios (1M-5M, 200k-1M) permiten analizar curvas de aprendizaje, no solo el rendimiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 5,0 GB en disco, repartidos entre 31 configuraciones de modelo, sus checkpoints y los modelos del mundo congelados.
- GPU recomendadas: no disponible en la informacion suministrada; el codigo esta implementado en JAX/Flax, framework habitualmente desplegado sobre aceleradores NVIDIA (A100, H100) y TPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no hay servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI aplicables; la carga se realiza con los helpers de `load_valp.py` (`download`, `load_config`, `load_weights`, `merge_into`) y el codigo del repositorio GitHub en la rama que indica cada `info.json`. Los modelos del mundo congelados se cargan como directorios orbax.
- Latencia y throughput estimados: no disponible.
- Nota: el autor advierte que los checkpoints no incluyen el estado del optimizador y estan destinados a evaluacion y renderizado, no a reanudar el entrenamiento.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (mismo tamano o misma tarea) para construir una comparativa con cifras. No disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingues; cualquier uso fuera de aprendizaje por refuerzo y control en MuJoCo seria inapropiado.
- Licencia no especificada en el repositorio: no puede asumirse uso comercial sin consultar al autor.
- Los checkpoints no incluyen estado del optimizador, por lo que no permiten reanudar el entrenamiento.
- Cada modelo depende de la rama de codigo indicada en su `info.json` y de construir el algoritmo como lo hace `scripts/train.py`, incluida la configuracion de cotas de accion en la rama de Car Parking (`algo._configure_action_bounds_from_env(env)`).
- Las variantes `transfer-*` requieren que `load_config` desactive `algo.transfer`, ya que los checkpoints contienen ya las redes transferidas.
- El repositorio se publico recientemente (creado en 2026-12-04, actualizado en 2026-12-22) con 0 descargas y 0 likes: no hay evidencia publica de validacion independiente.
- No se han publicado en la informacion disponible sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma (no aplican a este tipo de modelo).

## Enlaces

- Hugging Face: https://huggingface.co/okanaraz/VALP
- Paper (arXiv): https://arxiv.org/abs/2612.31641
- Codigo (GitHub): https://github.com/okanaraz/VALP
- Pagina del proyecto: https://okanaraz.github.io/VALP/
