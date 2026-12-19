# therarelab/diffusion_policy_medication_kitting_602

## Resumen

`therarelab/diffusion_policy_medication_kitting_602` es un checkpoint de Diffusion Policy entrenado con LeRobot para un brazo robotico SO-101 que realiza una tarea de kitting de medicamentos: mover dos botellas (una roja a la izquierda y una verde a la derecha) desde unas estanterias hasta una caja de paciente. Lo desarrolla TheRARELab y se publica bajo licencia Apache 2.0 con 266,6 millones de parametros.

El modelo se uso en la condicion "Human-Diffusion" de un estudio de usuario con 32 participantes que realizaron la tarea de kitting junto al robot, documentado en el articulo *Human-Robot Collaboration Performance and Failure Taxonomy in Generative Visuomotor Models* (HRI 2027). No es un modelo de lenguaje: es una politica visuomotora de imitacion que mapea observaciones (estado articular y dos camaras RGB de 480x640) a objetivos de posicion articular.

Su relevancia radica en que sirve como referencia reproducible para estudiar fallos en colaboracion humano-robot y como ejemplo de pipeline completo LeRobot (dataset, entrenamiento, evaluacion) en robotica de bajo coste con brazos SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy: backbone de vision ResNet-18 (entrenado desde cero) compartido por dos camaras + U-Net 512 -> 1024 -> 2048 |
| Parametros totales | 266.622.824 (aproximadamente 266,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; 2 pasos de observacion, horizonte de prediccion 16, 8 acciones ejecutadas por inferencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

La politica sigue el esquema Diffusion Policy: un codificador visual ResNet-18 entrenado desde cero y compartido entre las camaras `overhead` y `wrist` (480x640 RGB) extrae caracteristicas de la escena; esas caracteristicas se concatenan con el estado articular (`observation.state`, 6 posiciones) y alimentan una U-Net con canales 512, 1024 y 2048 que denoisa una trayectoria de acciones. La salida es `action`, un vector de 6 objetivos de posicion articular. Se usan 2 pasos de observacion, un horizonte de 16 pasos y se ejecutan 8 acciones por inferencia.

El entrenamiento se realizo con LeRobot 0.3.4 durante 100.000 pasos, con tamano de lote 8 y semilla 1000, sobre el dataset `therarelab/bottles_red_green`, compuesto por 50 episodios teleoperados en SO-101 con la instruccion "Grab the left red bottle and the right green bottle". No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias; se trata de aprendizaje por imitacion puro a partir de demostraciones teleoperadas.

## Capacidades

- Generacion de trayectorias de accion para un brazo SO-101 a partir de observaciones visuales y propioceptivas.
- Percepcion visual con dos camaras simultaneas (`overhead` y `wrist`) mediante un backbone ResNet-18 compartido.
- Ejecucion de tareas de manipulacion pick-and-place en un entorno estructurado (estanterias y caja de paciente).
- Control de posicion articular en 6 grados de libertad como salida de la politica.
- Aprendizaje por imitacion a partir de 50 episodios teleoperados.
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico, capacidades multilingues, modo de pensamiento, vision generativa ni audio.

## Casos de uso

- Estudio de interaccion humano-robot: el checkpoint permite reproducir la condicion "Human-Diffusion" del estudio HRI 2027 con 32 participantes, de modo que otros grupos pueden comparar tasas de fallo y taxonomias en tareas de kitting colaborativo.
- Kitting de medicamentos en laboratorio: el modelo ejecuta la tarea de mover una botella roja y una verde a la caja del paciente, util como banco de pruebas para automatizacion farmaceutica de bajo coste con brazos SO-101.
- Analisis de fallos en politicas visuomotoras: al estar vinculado a un codebook de fallos publicado en Hugging Face Spaces, sirve para etiquetar y clasificar errores (agarre fallido, colision, desviacion de trayectoria) en pipelines de evaluacion.
- Evaluacion reproducible con LeRobot: el comando `lerobot-record` documentado permite grabar 10 episodios de evaluacion sobre el robot real y comparar metricas entre versiones del modelo o del entorno.
- Docencia e investigacion en robotica: es un ejemplo completo y ligero (1,1 GB de repo) de Diffusion Policy con dos camaras, util para ensenar el flujo dataset -> entrenamiento -> despliegue en SO-101.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0 y en formato LeRobot, se puede reentrenar con nuevos datasets de kitting o de manipulacion de botellas para adaptar la politica a otras configuraciones de estanterias.
- Validacion de infraestructura de robot learning: sirve para verificar que la cadena de camaras (`overhead` y `wrist`), el follower SO-101 y la version de LeRobot 0.3.4 estan correctamente configurados antes de entrenar politicas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas de exito, tasas de fallo ni comparaciones cuantitativas con otras politicas; solo referencia el estudio HRI 2027 donde se uso el checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 266,6 M de parametros en precision completa (aproximadamente 1,1 GB de pesos) se estima un consumo de alrededor de 2-4 GB de VRAM incluyendo activaciones de la U-Net y del ResNet-18, aunque la cifra no esta confirmada por el autor.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en GPUs consumer con 4 GB o mas de VRAM, aunque no hay datos oficiales de latencia ni de consumo real.
- Opciones de despliegue: LeRobot 0.3.4 (libreria nativa del checkpoint); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles. La model card solo indica que se ejecutan 8 acciones por inferencia con horizonte 16 y 2 pasos de observacion, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| therarelab/diffusion_policy_medication_kitting_602 | 266,6 M | 2 pasos de observacion, horizonte 16, 8 acciones por inferencia | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy original (Chi et al., 2023) | no disponible | no disponible | no disponible | no disponible | Paper arXiv:2303.04137 |
| Otras politicas LeRobot para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos de modelos comparables en la informacion proporcionada; la unica referencia directa es el articulo original de Diffusion Policy citado por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse con 50 episodios teleoperados de un unico operador y un unico entorno, la politica puede sobreajustarse a la posicion exacta de las botellas, la iluminacion y la configuracion de camaras del dataset.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de generar trayectorias erroneas o inseguras fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; la instruccion "Grab the left red bottle and the right green bottle" es una etiqueta de tarea, no una entrada textual. No hay soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el checkpoint se guardo con LeRobot 0.3.4 y versiones mas recientes pueden requerir migrar la configuracion; las camaras deben llamarse exactamente `overhead` y `wrist`; el modelo esta disenado para un SO-101 con 6 articulaciones y no se garantiza su transferencia a otros brazos o tareas sin reentrenamiento. El repo ocupa 1,1 GB y tiene 56 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/therarelab/diffusion_policy_medication_kitting_602
- Pagina del proyecto: https://robot-learning-failure-analysis.therarelab.com/
- Paper (arXiv): https://arxiv.org/abs/2612.19197
- Codigo: https://github.com/TheRARELab/robot-learning-failure-analysis
- Failure codebook: https://huggingface.co/spaces/therarelab/hrc-failures
- Coleccion: https://huggingface.co/collections/therarelab/collaboration-failures-hri-2027-6b171997607c3c0b24aa9fb2
- Dataset de entrenamiento: https://huggingface.co/datasets/therarelab/bottles_red_green
- Dataset completo de demostraciones: https://huggingface.co/datasets/therarelab/medication_kitting_so100_so101_602
- Paper original de Diffusion Policy: https://huggingface.co/papers/2303.04137
- LeRobot: https://github.com/huggingface/lerobot
