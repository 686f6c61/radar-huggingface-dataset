# shin11120827/my_policy_2

## Resumen

`my_policy_2` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en Hugging Face mediante la librería LeRobot. El autor es el usuario `shin11120827` y el modelo resuelve una tarea concreta de manipulación: empujar un cubo ("push cube") con un robot de tipo `so_follower` (la plataforma SO-100/SO-101 de bajo coste). No es un modelo de lenguaje: es un controlador visomotor que consume el estado articular del robot y dos cámaras (superior y de muñeca) y emite comandos de acción de 6 dimensiones.

ACT es una técnica de aprendizaje por imitación presentada por Zhao et al. (2023) que predice trozos de acción (*action chunks*) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad de las trayectorias. Este checkpoint concreto se ha entrenado sobre un dataset propio de solo 10 episodios y 4.482 fotogramas a 30 FPS, con 50.000 pasos de entrenamiento y batch size 8.

El modelo tiene 51.668.614 parámetros (unos 51,7 M) y un tamaño de repositorio de 0,2 GB, por lo que es muy ligero y puede ejecutarse en tiempo real sobre hardware modesto. Es relevante como ejemplo de extremo a extremo del flujo LeRobot: grabar datos con teleoperación, entrenar una política y desplegarla en un robot real con `lerobot-rollout`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer encoder-decoder con codificador visual y CVAE |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), `observation.images.top` (3, 480, 640), `observation.images.wrist` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tipo de robot | `so_follower` |
| Camaras | `top`, `wrist` |
| Tarea entrenada | "push cube" |
| Frecuencia de datos | 30 FPS |
| Episodios de entrenamiento | 10 |
| Fotogramas de entrenamiento | 4.482 |
| Pasos de entrenamiento | 50.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT combina un codificador visual (típicamente ResNet, aunque la implementación de LeRobot lo parametriza) que procesa las dos cámaras, un codificador del estado articular y un transformer encoder-decoder que genera secuencias de acciones. La variante incluye un componente CVAE (autoencoder variacional condicional) que modela la variabilidad de las demostraciones humanas durante el entrenamiento; en inferencia se usa la media del prior latente, lo que produce trayectorias deterministas y suaves. La predicción por *chunks* (varios pasos de acción a la vez) es la innovación clave: reduce el error de compounding y permite control a 30 FPS con un solo forward pass por chunk.

El entrenamiento es de imitación supervisada pura sobre el dataset `shin11120827/record-test_20261210_162945` (10 episodios, 4.482 fotogramas, tarea "push cube"). No se documenta RLHF, DPO ni ningún ajuste por refuerzo. La configuración es la estándar de LeRobot 0.6.2: AdamW, learning rate 1e-5, batch 8, 50.000 pasos, semilla 1000. No se especifica en la model card el número de tokens vistos ni la composición exacta del dataset más allá de la tarea y el número de episodios.

## Capacidades

- Control visomotor de un robot `so_follower` para la tarea "push cube" a partir de dos cámaras y el estado articular.
- Predicción de *action chunks* de 6 dimensiones (posición/orientación del efector final) con trayectorias suaves.
- Aprendizaje por imitación a partir de datos teleoperados; no requiere modelado del entorno ni recompensas.
- Ejecución en tiempo real mediante `lerobot-rollout` con `--strategy.type=base`.
- Reentrenamiento sencillo con `lerobot-train` sobre nuevos datasets en formato LeRobot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo *thinking*, visión general, audio ni generación de texto.

## Casos de uso

- **Automatización de una tarea de pick-and-place sencilla en laboratorio**: el modelo empuja un cubo sobre una mesa con el robot SO-100; sirve como banco de pruebas para validar el pipeline completo de LeRobot antes de escalar a tareas más complejas.
- **Prototipado rápido de políticas de imitación**: con solo 10 episodios y 50.000 pasos se obtiene un checkpoint funcional; útil para docencia y para comparar hiperparámetros de ACT sin grandes costes de cómputo.
- **Base para *fine-tuning* en tareas relacionadas**: al ser un checkpoint ACT de 51,7 M de parámetros, se puede reentrenar con `lerobot-train` sobre nuevos datasets de manipulación con el mismo robot y cámaras.
- **Evaluación de robustez visomotora**: permite medir cómo afectan cambios de iluminación, posición de objetos o distracciones a una política entrenada con pocos datos, como paso previo a *data augmentation*.
- **Integración en un pipeline de investigación de robótica de bajo coste**: el modelo cabe en una GPU de consumo y se ejecuta a 30 FPS, lo que facilita experimentos repetidos en un SO-100 real.
- **Generación de datos sintéticos de trayectorias**: las predicciones de *action chunks* pueden registrarse y usarse como referencia para comparar con políticas entrenadas con más episodios o con otros métodos (Diffusion Policy, VQ-BeT).
- **Demostración educativa de imitation learning**: ejemplo mínimo y reproducible de todo el ciclo grabar-entrenar-desplegar con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se reportan tasas de éxito en robot real ni comparaciones con otras políticas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: muy baja; con 51,7 M de parámetros en FP32 los pesos ocupan ~0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM (incluida la memoria compartida en CPU).
- **GPU recomendadas**: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4090, A100, H100). Para entrenamiento, una RTX 3060/4060 es suficiente; para inferencia en tiempo real, incluso una GPU integrada puede servir si se reduce la resolución de las cámaras.
- **¿Cabe en GPU de consumo?**: sí, en cualquier GPU de consumo moderna e incluso en CPU para inferencia a baja frecuencia.
- **Opciones de despliegue**: `lerobot-rollout` (CLI oficial), scripts de Python que cargan el checkpoint con `lerobot`, y exportación a TorchScript/ONNX no documentada en la model card.
- **Latencia y throughput**: no disponibles. La model card fija la frecuencia de datos a 30 FPS, pero no reporta latencia medida del *forward pass* ni throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shin11120827/my_policy_2` (ACT) | 51,7 M | 2 imagenes 480x640 + estado (6,) | push cube (SO-100) | apache-2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (Chi et al., 2023) | ~ tens de M (segun config) | imagenes + estado | manipulacion general | MIT (implementacion) | repos publicos, LeRobot |
| VQ-BeT (Lee et al., 2024) | ~ decenas de M | imagenes + estado | manipulacion general | MIT | repos publicos, LeRobot |
| Otros checkpoints ACT en LeRobot Hub | ~ 50 M | 1-2 imagenes + estado | tareas diversas | apache-2.0 (habitual) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parámetros, entradas, licencia y disponibilidad.

## Limitaciones y advertencias

- **Sobreajuste severo**: solo 10 episodios y 4.482 fotogramas para 50.000 pasos de entrenamiento; es muy probable que la política memorice posiciones y no generalice a nuevas configuraciones de la escena.
- **Tarea única**: entrenada exclusivamente para "push cube"; no se espera que funcione en otras tareas sin reentrenamiento.
- **Dependencia del hardware**: asume robot `so_follower` y dos cámaras concretas (`top`, `wrist`) con resolución 480x640; cambios de cámara, montaje o calibración invalidan la política.
- **Sin evaluación publicada**: no hay tasa de éxito medida en robot real, por lo que no se puede afirmar su fiabilidad.
- **Riesgo de alucinación en sentido robótico**: puede generar trayectorias plausibles pero incorrectas cuando el estado observado se sale de la distribución de entrenamiento.
- **Sesgos**: los derivados de los datos de teleoperación del autor (estilo de manipulación, posiciones iniciales, iluminación); no se documentan análisis de sesgo.
- **Licencia**: apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del robot recae en el integrador; conviene validar en entorno controlado antes de producción.
- **Sin soporte multilingüe ni de texto**: no debe usarse como modelo de lenguaje ni en pipelines que esperen entradas textuales.
- **Mantenimiento**: repositorio con 0 descargas y 0 likes, actualizado una sola vez; no hay garantía de soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shin11120827/my_policy_2
- Dataset de entrenamiento: https://huggingface.co/datasets/shin11120827/record-test_20261210_162945
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=shin11120827/record-test_20261210_162945
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
