# sahilchat/coffee_d1_hyperparameter_sweep

## Resumen

El repositorio `sahilchat/coffee_d1_hyperparameter_sweep` no contiene un modelo de lenguaje al uso, sino un conjunto de checkpoints, configuraciones, registros de entrenamiento y resultados de evaluación en bucle cerrado de un barrido de hiperparámetros (uno a la vez) sobre un modelo latente de mundo-accion con codificadores congelados (SNAP multi-vista, V-JEPA, DINOv3 y Wan) entrenado en la tarea MimicGen Coffee D1. Lo publica el usuario `sahilchat` en Hugging Face y el repositorio ocupa 15,4 GB.

El barrido explora cuatro ejes: tasa de aprendizaje (1e-4, 2e-4, 3e-4, 6e-4 y 1e-3, con 3e-4 como línea base), tamaño de lote (16, 32, 64, 128 y 256, con 64 como línea base), pasos de entrenamiento (10k, 20k, 30k, 40k y 50k, con 20k como línea base) y número de demostraciones de entrenamiento (250, 500, 1.000, 2.500 y 5.000, con 1.000 como línea base). Cada ejecución se organiza en una carpeta con `final.pt`, checkpoints intermedios `step_<n>.pt`, `config.json`, `log.jsonl` y `eval*/results.json` con la tasa de éxito por episodio.

Su relevancia es de tipo experimental y reproducible: sirve como material de referencia para estudiar la sensibilidad de un modelo de mundo-accion robótico a hiperparámetros de entrenamiento en una tarea concreta de manipulación (Coffee D1 de MimicGen), no como un modelo listo para producción ni para despliegue como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo latente de mundo-accion con codificadores congelados (SNAP multi-vista, V-JEPA, DINOv3, Wan); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final.pt`, `step_<n>.pt`) |

## Arquitectura y entrenamiento

La model card describe un modelo latente de mundo-accion que utiliza codificadores congelados de varias modalidades: SNAP multi-vista, V-JEPA, DINOv3 y Wan. El entrenamiento se realiza sobre la tarea MimicGen Coffee D1, un entorno de manipulación robótica de la suite MimicGen. No se detalla en la información disponible el número total de parámetros, la composición exacta del dataset, la función de pérdida ni si se emplean técnicas de ajuste por preferencias o refuerzo; el material proporcionado se centra en la infraestructura del barrido de hiperparámetros.

El barrido es de tipo uno a la vez: se parte de una línea base (lr 3e-4, batch 64, 20k pasos, 1.000 demostraciones) y se varía un eje cada vez manteniendo el resto fijo. Para cada ejecución se conservan el checkpoint final, checkpoints intermedios seleccionados, la configuración, el registro de entrenamiento en `log.jsonl` y los resultados de evaluación en bucle cerrado con la tasa de éxito por episodio en `eval*/results.json`. Las ejecuciones que sigan en curso se añaden a medida que terminan.

## Capacidades

- Entrenamiento y evaluación de un modelo latente de mundo-accion para manipulación robótica en la tarea MimicGen Coffee D1.
- Evaluación en bucle cerrado con métrica de éxito por episodio (`eval*/results.json`).
- Reproducción de experimentos de sensibilidad a hiperparámetros (learning rate, batch size, pasos y número de demostraciones).
- Reutilización de codificadores congelados multi-vista y de representación visual (SNAP, V-JEPA, DINOv3, Wan).
- No es un modelo de lenguaje: no dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Estudio de sensibilidad de hiperparámetros: analizar cómo varía la tasa de éxito en Coffee D1 al cambiar learning rate, batch size, pasos o número de demostraciones, usando los `results.json` de cada ejecución para construir curvas de rendimiento comparables.
- Reproducción de experimentos: partir de los `config.json` y `log.jsonl` publicados para replicar una configuración concreta (por ejemplo, lr 3e-4, batch 64, 20k pasos, 1.000 demos) y validar la reproducibilidad del pipeline.
- Selección de configuración base para nuevos experimentos: identificar la combinación de hiperparámetros con mejor tasa de éxito en Coffee D1 como punto de partida para entrenar en otras tareas de MimicGen.
- Reanudación de entrenamientos: cargar los checkpoints intermedios `step_<n>.pt` para continuar un entrenamiento desde un punto dado o afinar con menos pasos.
- Comparación de codificadores congelados: si se dispone de ejecuciones con distintas combinaciones de SNAP, V-JEPA, DINOv3 y Wan, comparar su impacto en la tasa de éxito manteniendo el resto de hiperparámetros.
- Docencia y análisis metodológico: usar el repositorio como ejemplo reproducible de un barrido uno a la vez con registro completo de configuración, logs y evaluación en bucle cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye ficheros `eval*/results.json` con la tasa de éxito por episodio de cada ejecución, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- El repositorio ocupa 15,4 GB en disco; se recomienda reservar al menos ese espacio más margen para checkpoints intermedios y resultados.
- VRAM estimada para inferencia: no disponible. Depende del tamaño del modelo latente y de los codificadores congelados (SNAP, V-JEPA, DINOv3, Wan), cuyos parámetros no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los pesos están en formato PyTorch (`.pt`), por lo que se requiere cargarlos con el código de entrenamiento/evaluación del proyecto, que no se incluye en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de la misma categoría (modelos latentes de mundo-accion con codificadores congelados entrenados en MimicGen Coffee D1).

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un asistente conversacional: no debe evaluarse ni desplegarse como tal.
- Licencia no disponible: antes de cualquier uso, comercial o no, es necesario contactar con el autor para conocer los términos.
- El repositorio contiene únicamente checkpoints, configuraciones, logs y resultados de evaluación; no incluye el código de entrenamiento ni de evaluación, lo que limita la reproducibilidad directa.
- El barrido es de tipo uno a la vez, por lo que no captura interacciones entre hiperparámetros.
- Los resultados están acotados a una única tarea (MimicGen Coffee D1) y no garantizan su transferencia a otras tareas de manipulación.
- Algunas ejecuciones pueden estar todavía en curso según la model card, por lo que el contenido del repositorio puede cambiar con el tiempo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas porque el modelo no opera sobre texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sahilchat/coffee_d1_hyperparameter_sweep
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios de código o demos).
