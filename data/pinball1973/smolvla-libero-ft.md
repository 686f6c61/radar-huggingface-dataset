# Pinball1973/smolvla-libero-ft

## Resumen

SmolVLA es un modelo compacto de tipo vision-language-action (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot. Combina un codificador visual, un modelo de lenguaje preentrenado y un cabezal de acciones para traducir observaciones multimodales (imagenes de camaras mas estado del robot) directamente en comandos motores de bajo nivel. Su proposito es ofrecer un rendimiento competitivo en tareas de manipulacion robotica con un coste computacional reducido, de forma que pueda desplegarse en hardware de consumo en lugar de requerir clusters de GPU.

El modelo que nos ocupa, Pinball1973/smolvla-libero-ft, es un ajuste fino (fine-tuning) de SmolVLA sobre el dataset lerobot/libero, un conjunto de 1.693 episodios y 273.465 fotogramas a 10 FPS que cubre 40 tareas de manipulacion con un brazo Franka Panda. El repositorio contiene 450.046.176 parametros en formato safetensors (0,9 GB), lo que lo situa en la franja de los modelos pequenos y facilmente desplegables.

La relevancia actual de este tipo de modelos radica en que permiten a investigadores y desarrolladores experimentar con politicas VLA sin infraestructura dedicada, y en que el ecosistema LeRobot estandariza el entrenamiento, la evaluacion y el despliegue sobre robots reales. No obstante, conviene subrayar que se trata de un ajuste fino con solo 200 pasos de entrenamiento, por lo que debe interpretarse como un artefacto experimental y no como una politica lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); no se detalla la composicion interna en la model card |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | Franka Panda (`panda`) |
| Camaras | 2 (`image`, `image2`), 256x256x3 cada una |
| Entrada de estado | `observation.state`, shape (8,) |
| Salida de accion | `action`, shape (7,) |
| Libreria | lerobot 0.7.0 |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que, segun el paper asociado (arXiv:2506.01844), busca un equilibrio entre capacidad y eficiencia computacional para poder ejecutarse en hardware de consumo. La model card no detalla la composicion exacta de sus submodulos (codificador visual, backbone de lenguaje, cabezal de accion), por lo que no es posible confirmar la arquitectura interna a partir de la informacion proporcionada.

El ajuste fino se realizo sobre el dataset lerobot/libero con la configuracion declarada: 200 pasos de entrenamiento, batch size 4, optimizador AdamW, learning rate 1e-4 y semilla 1000, usando LeRobot 0.7.0. El dataset contiene 1.693 episodios y 273.465 fotogramas a 10 FPS, con 40 tareas de manipulacion (colocar tazas, abrir cajones, apilar objetos, encender la cocina, etc.) sobre un brazo Franka Panda con dos camaras. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de aprendizaje por imitacion supervisado. El numero de pasos (200) es muy bajo, lo que sugiere un ajuste rapido mas que un entrenamiento exhaustivo.

## Capacidades

- Generacion de acciones motoras de 7 dimensiones (posicion y orientacion del efector final mas pinza) a partir de observaciones visuales y de estado.
- Percepcion visual multimodal mediante dos camaras de 256x256.
- Ejecucion de tareas de manipulacion guiadas por instrucciones en lenguaje natural (en ingles).
- Control de un robot Franka Panda en entornos tipo LIBERO (mesa con objetos, cajones, microondas, cocina).
- Integracion con el stack LeRobot para rollout, evaluacion y reentrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en aprendizaje por imitacion: el modelo sirve como punto de partida para experimentar con politicas VLA sobre el benchmark LIBERO, ya que el dataset y la configuracion de entrenamiento estan documentados y son reproducibles con LeRobot.
- Prototipado rapido de tareas de pick-and-place: con 450 M de parametros y 0,9 GB de pesos, se puede cargar en una estacion de trabajo con una sola GPU consumer para probar politicas de agarre y colocacion de objetos.
- Evaluacion comparativa de arquitecturas VLA: al ser un ajuste fino de SmolVLA, permite medir el impacto del fine-tuning sobre un dataset concreto frente al modelo base.
- Docencia y formacion en robotica: el flujo `lerobot-rollout` con un Panda simulado o real facilita demostraciones practicas de politicas vision-language-action sin infraestructura costosa.
- Generacion de datos sinteticos o aumentados: las trayectorias producidas por el modelo pueden usarse como punto de partida para filtrar o augmentar datasets de manipulacion.
- Despliegue en laboratorios con hardware limitado: al caber en GPU de consumo, permite ejecutar experimentos en estaciones locales en lugar de depender de servidores con A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito en LIBERO ni comparaciones cuantitativas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,8 GB solo para pesos (450 M x 4 bytes), mas activaciones y buffers de las dos camaras de 256x256; en la practica, entre 3 y 6 GB segun el backend.
- VRAM estimada en FP16/BF16: alrededor de 0,9 GB para pesos, con un total practico de 2 a 4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; tambien cabe en A100/H100 si se busca maxima velocidad, aunque esta sobredimensionado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es el camino documentado; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de acciones roboticas.
- Latencia y throughput: no disponibles. La frecuencia del dataset es de 10 FPS, lo que sugiere que el bucle de control debe operar en ese orden de magnitud, pero no se aportan mediciones reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinball1973/smolvla-libero-ft | 450 M | no disponible | VLA para Panda en LIBERO | no disponible | Hugging Face |
| SmolVLA (base, Hugging Face) | no disponible en esta ficha | no disponible | VLA general | no disponible | Hugging Face / LeRobot |
| OpenVLA | no disponible en esta ficha | no disponible | VLA para manipulacion | no disponible | Hugging Face |
| pi0 (Physical Intelligence) | no disponible en esta ficha | no disponible | VLA generalista | no disponible | no disponible |

No se dispone de datos verificados de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible. Se recomienda consultar las model cards originales de SmolVLA, OpenVLA y pi0 para una comparacion rigurosa.

## Limitaciones y advertencias

- Entrenamiento muy corto: solo 200 pasos con batch size 4, lo que equivale a 800 muestras procesadas; es probable que el modelo este infraajustado y su rendimiento real sea limitado.
- Licencia no especificada: la model card indica "More Information Needed", por lo que no se puede garantizar el uso comercial.
- Dominio restringido: entrenado exclusivamente sobre lerobot/libero con un Franka Panda y dos camaras; no generaliza a otros robots, sensores o entornos sin reentrenamiento.
- Instrucciones en ingles: las 40 tareas del dataset estan en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion motora: como toda politica de imitacion, puede producir acciones fuera de distribucion ante objetos o configuraciones no vistas, con riesgo de colision o dano al robot.
- Sin datos de seguridad: no se documentan limites de par, paradas de emergencia ni protocolos de seguridad, que deben implementarse a nivel de controlador.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exito en LIBERO ni comparaciones con el modelo base.
- Repositorio con 0 descargas y 0 likes: no hay senales de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-09) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pinball1973/smolvla-libero-ft
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset lerobot/libero: https://huggingface.co/datasets/lerobot/libero
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/libero
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
