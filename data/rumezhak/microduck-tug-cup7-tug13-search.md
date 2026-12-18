# rumezhak/microduck-tug-cup7-tug13-search

## Resumen

`rumezhak/microduck-tug-cup7-tug13-search` es un modelo de la familia MicroDuck, un conjunto de políticas para robótica publicadas en Hugging Face con el pipeline `robotics`. Lo desarrolla el usuario `rumezhak` y se distribuye en formato ONNX, lo que indica que está pensado para inferencia ligera y despliegue en entornos de control robótico más que para generación de texto. El identificador sugiere una variante de búsqueda ("search") derivada del modelo base `DenRakEiw/microduck-songkran-duck-tug13`, con ajuste fino sobre esa base.

La relevancia de este tipo de modelos radica en que empaquetan políticas de control entrenadas para tareas concretas (en este caso, aparentemente tareas de "tug" o arrastre/empuje sobre un objeto denominado "cup") en un formato portable y ejecutable, lo que facilita integrarlas en simuladores o en cadenas de evaluación como "microduck-arena". No obstante, la información pública disponible es mínima: no se declaran parámetros, arquitectura interna, contexto, idiomas ni licencia, por lo que cualquier evaluación rigurosa requiere inspeccionar los archivos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Modelo base | DenRakEiw/microduck-songkran-duck-tug13 (finetune) |
| Biblioteca | microduck |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en los metadatos disponibles. El tag `onnx` indica que los pesos se exportan a formato ONNX para inferencia portable, y el tag `microduck` junto con la librería del mismo nombre sugiere que se ejecuta mediante un runtime específico de la familia MicroDuck. El campo `base_model` identifica `DenRakEiw/microduck-songkran-duck-tug13` como modelo de partida sobre el que se ha realizado un ajuste fino (`finetune`), pero no se detallan el número de tokens, la composición del dataset, ni si se emplearon técnicas de refuerzo o preferencias.

El sufijo `search` en el nombre del repositorio apunta a una variante orientada a búsqueda o exploración dentro de la tarea "tug" sobre el objeto "cup7", probablemente entrenada con datos de rollouts o trayectorias de búsqueda. Sin documentación adicional, estos detalles deben considerarse inferencias a partir del nombre y no hechos verificados.

## Capacidades

- Control robótico para tareas de arrastre/empuje ("tug") sobre objetos tipo "cup", según se desprende del identificador del modelo.
- Ejecución en formato ONNX, apta para inferencia en entornos con runtime ONNX o el runtime propio de MicroDuck.
- Integración con el ecosistema "microduck-arena", orientado a evaluación de políticas robóticas.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como visión o audio.

## Casos de uso

- Evaluación de políticas en simulación: el modelo puede cargarse en el entorno `microduck-arena` para medir su tasa de éxito en la tarea "tug" sobre el objeto "cup7", comparándolo con el modelo base `DenRakEiw/microduck-songkran-duck-tug13`.
- Investigación en ajuste fino de políticas robóticas: al estar etiquetado como `finetune` de un modelo base identificado, sirve como punto de partida o referencia para estudiar cómo el ajuste con búsqueda ("search") afecta al rendimiento.
- Despliegue en entornos embebidos: al estar en ONNX, puede ejecutarse en dispositivos con recursos limitados mediante ONNX Runtime, sin necesidad de GPUs de gran tamaño.
- Benchmarking reproducible: el repositorio permite fijar una versión concreta de la política para reproducir experimentos de control en tareas de manipulación.
- Integración en pipelines de robótica simulada: puede conectarse a un simulador que exponga observaciones y acciones compatibles con el formato esperado por el runtime MicroDuck.
- Comparación de variantes de la familia MicroDuck: útil para analizar el efecto de distintas estrategias de entrenamiento (por ejemplo, variantes "search" frente a otras) sobre la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo en ONNX de la familia MicroDuck, es probable que sea ligero, pero no se confirma el tamaño.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX permite ejecución en CPU y en GPUs modestas, pero no hay datos verificados.
- Opciones de despliegue: ONNX Runtime y el runtime de la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rumezhak/microduck-tug-cup7-tug13-search | Política robótica (ONNX) | no disponible | no disponible | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug13 | Política robótica (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes MicroDuck | Políticas robóticas | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede asumir uso comercial permitido; es necesario contactar con el autor o revisar el repositorio.
- No hay información sobre sesgos, aunque en políticas robóticas el riesgo principal es el sobreajuste al entorno de entrenamiento y la falta de generalización a condiciones no vistas.
- El riesgo de fallo en tareas fuera de distribución es alto en modelos de control entrenados para una tarea específica ("tug" sobre "cup7").
- No se especifican los idiomas ni si el modelo procesa lenguaje natural; probablemente no lo hace.
- Al ser un modelo con 0 descargas y 0 likes, no existe validación comunitaria ni evidencia pública de su rendimiento real.
- La fecha de creación indicada (2026-12-18) es posterior a la fecha actual en muchos contextos; conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.
- No se detallan los requisitos de observación/acción del entorno, lo que puede dificultar su integración sin documentación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-tug-cup7-tug13-search
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
