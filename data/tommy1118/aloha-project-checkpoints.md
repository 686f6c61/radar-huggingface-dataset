# Tommy1118/aloha-project-checkpoints

## Resumen

`Tommy1118/aloha-project-checkpoints` es un repositorio de checkpoints de políticas de imitación (behaviour cloning) para la tarea de manipulación robótica `gym_aloha/AlohaTransferCube-v0`, entrenadas sobre los datasets `lerobot/aloha_sim_transfer_cube_human` y `lerobot/aloha_sim_transfer_cube_scripted`. No es un modelo de lenguaje ni un modelo fundacional: es una colección de pesos de redes CNN-MLP (backbone ResNet18 con cabeza MLP) que mapean observaciones visuales y proprioceptivas del robot a acciones de control.

El repositorio agrupa 30 ejecuciones de entrenamiento con distintas combinaciones de función de pérdida (MSE, L1 y flow matching con predicción x y EMA 0.999), origen de los datos (demostraciones humanas o scripted), tamaño de capa oculta (H=1 y H=32) y semilla (0, 1, 2), con checkpoints cada 5.000 pasos hasta 50.000 pasos en el caso de flow matching. El código de entrenamiento y evaluación está en el repositorio de GitHub del autor.

Su relevancia es metodológica: permite comparar sistemáticamente funciones de pérdida y configuraciones de arquitectura sobre una misma tarea de imitación robótica, con múltiples semillas para medir varianza. El repositorio ocupa 15,6 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-MLP: backbone ResNet18 con cabeza MLP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints `step_NNNNNN.pt` y `best_val.pt`) |

## Arquitectura y entrenamiento

Cada política combina un extractor visual ResNet18 con una cabeza MLP cuya dimensión oculta es H=1 o H=32 según la ejecución. Se entrenan por behaviour cloning sobre demostraciones de la tarea `AlohaTransferCube-v0` en simulación, con dos fuentes de datos: `lerobot/aloha_sim_transfer_cube_human` (teleoperación humana) y `lerobot/aloha_sim_transfer_cube_scripted` (política scripted). El número de tokens o episodios procesados no está detallado en la model card.

Se exploran tres objetivos de entrenamiento: MSE, L1 y flow matching con predicción x, EMA 0.999 y 50.000 pasos. Las ejecuciones `*_cont` continúan el entrenamiento desde el checkpoint de 10.000 pasos de la ejecución homónima. En las ejecuciones de flow matching, los pesos entrenados se guardan bajo la clave `model` y los pesos EMA (la política que debe usarse en rollout) bajo `ema`; el autor advierte explícitamente que `best_val.pt` no es el checkpoint adecuado en ese caso, porque la pérdida de validación no correlaciona con el éxito del rollout. Cada directorio incluye `config.json` y `metrics.jsonl` con las métricas de entrenamiento.

## Capacidades

- Control robótico por imitación en la tarea de transferencia de cubo de ALOHA en simulación (`AlohaTransferCube-v0`).
- Política visuomotora: consume observaciones de imagen y estado proprioceptivo y produce acciones de control.
- Dos variantes de datos: políticas entrenadas con demostraciones humanas y con demostraciones scripted.
- Tres objetivos de entrenamiento comparables: MSE, L1 y flow matching con EMA.
- Múltiples semillas (0, 1, 2) para evaluar robustez y varianza entre ejecuciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en behaviour cloning: comparar MSE, L1 y flow matching sobre la misma tarea y arquitectura usando las ejecuciones con H=1 y H=32 y las tres semillas disponibles.
- Estudio de varianza entre semillas: entrenar o evaluar las réplicas seed0, seed1 y seed2 para cuantificar la sensibilidad del rendimiento al inicializado.
- Análisis de correlación entre pérdida de validación y éxito de rollout: las ejecuciones de flow matching permiten comprobar empíricamente por qué `best_val.pt` no sirve como criterio de selección en ese objetivo.
- Reproducción de experimentos: el repositorio incluye `config.json` y `metrics.jsonl` por ejecución, lo que permite reproducir curvas de entrenamiento y configuraciones exactas.
- Punto de partida para transferencia a robot real: las políticas entrenadas en simulación pueden usarse como inicialización para fine-tuning con datos reales de ALOHA.
- Docencia y prácticas de imitación robótica: checkpoints intermedios cada 5.000 pasos permiten estudiar la evolución de la política durante el entrenamiento.
- Evaluación de currículos de entrenamiento: las ejecuciones `*_cont` permiten comparar entrenamiento continuo frente a entrenamiento desde cero hasta 25.000-50.000 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito de rollout ni métricas de evaluación finales; solo describe la estructura de checkpoints y las métricas de entrenamiento almacenadas en `metrics.jsonl`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de ResNet18 con cabeza MLP, la inferencia es ligera y cabe holgadamente en GPU consumer.
- GPU recomendadas: no especificadas; cualquier GPU con soporte PyTorch es suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (el tamaño del repo, 15,6 GB, se debe al conjunto de todos los checkpoints, no a un único modelo).
- Opciones de despliegue: carga directa de checkpoints `.pt` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no referencia políticas comparables ni resultados de otras implementaciones sobre `AlohaTransferCube-v0`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, razonamiento ni multilingüismo.
- Entrenado exclusivamente en simulación (`gym_aloha`); el rendimiento en robot real no está documentado.
- En las ejecuciones de flow matching, `best_val.pt` no debe usarse para rollout: la pérdida de validación no correlaciona con el éxito de la tarea; hay que usar los pesos EMA bajo la clave `ema`.
- El repositorio contiene 30 ejecuciones y 15,6 GB de checkpoints; la selección de un checkpoint concreto requiere revisar `config.json` y `metrics.jsonl`.
- Sin métricas de éxito de rollout publicadas, no es posible evaluar el rendimiento final de las políticas a partir de la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan sesgos ni riesgos específicos más allá de los propios de la imitación en simulación.

## Enlaces

- Hugging Face: https://huggingface.co/Tommy1118/aloha-project-checkpoints
- Código: https://github.com/tommyt18/aloha-project
