# zmdxt0329/BernAct

## Resumen

BernAct es una política de manipulación robótica desarrollada por el usuario zmdxt0329 que aprende un campo de puntuación continuo basado en polinomios de Bernstein sobre la posición del efector final, su orientación y el estado de la pinza. El modelo se presenta como un paquete de inferencia derivado de un entrenamiento mayor, del cual se publican los pesos correspondientes a la época 45. Se distribuye como un conjunto de ficheros `.pt` por componente (rama global, rama local, campo de acción, calibración de orientación, predicción de colisión y memoria espacial), junto con un manifiesto que incluye checksums SHA-256 para verificar la integridad de los pesos.

El modelo parte de RVT-2 (ankgoyal/rvt) como base y se ha afinado para imitación en RLBench. Según la model card, alcanza una tasa de éxito del 88,1 % (1.190 de 1.350 episodios de test) sobre 18 tareas de RLBench, con 25 episodios por tarea y tres repeticiones. Es relevante porque propone una representación alternativa de la política (campo continuo de puntuación con base polinómica de Bernstein) frente a los enfoques de regresión directa de acciones habituales en imitación robótica.

El repositorio ocupa 0,3 GB y no declara licencia, idiomas ni parámetros de forma explícita. La evaluación publicada es exclusivamente en simulación (RLBench); el despliegue en un robot físico requiere integrar cámaras, espacio de acciones y controlador propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de manipulación robótica con campo de puntuación continuo basado en polinomios de Bernstein, construida sobre RVT-2 (base ankgoyal/rvt) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (memoria espacial de observaciones, sin ventana de tokens declarada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin procesamiento de lenguaje natural declarado) |
| Licencia | no disponible |
| Formato de pesos | ficheros PyTorch `.pt` por componente (`global.pt`, `local.pt`, `field.pt`, `axis.pt`, `collision.pt`, `memory.pt`) más `manifest.json` |
| Modelo base | ankgoyal/rvt (RVT-2) |
| Checkpoint publicado | época 45 (`epoch_045/`) |
| Dependencias externas | checkpoint RVT-2 y pesos CLIP RN50 |
| Tamaño del repositorio | 0,3 GB |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

BernAct se organiza en varios módulos especializados que se cargan conjuntamente en inferencia. La rama `global.pt` y la rama `local.pt` gestionan la posición a distintas escalas; `field.pt` implementa el campo continuo de puntuación de acción con base de polinomios de Bernstein sobre posición, orientación y estado de la pinza; `axis.pt` realiza la calibración de orientación y puntos finales de eje; `collision.pt` incorpora una rama de predicción de colisión con sus estadísticas de normalización; y `memory.pt` mantiene un historial espacial de observaciones. El modelo reutiliza el checkpoint RVT-2 y los pesos CLIP RN50 como componentes externos descargables por separado.

El entrenamiento declarado es de imitación (imitation-learning) sobre RLBench, con el modelo afinado a partir de RVT-2 (tag `base_model:finetune`). No se especifican en la información disponible el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; tampoco se detalla la función de pérdida ni el procedimiento de ajuste del campo de Bernstein. La innovación destacable es la representación de la política como campo continuo de puntuación evaluado mediante polinomios de Bernstein, en lugar de una regresión directa de acciones.

## Capacidades

- Manipulación robótica en RLBench: ejecución de 18 tareas de manipulación evaluadas en simulación.
- Predicción de posición del efector final a escala global y local mediante ramas separadas.
- Modelado de orientación y estado de la pinza a través del campo de acción y la rama de calibración de eje.
- Predicción de colisión integrada como rama específica con estadísticas de normalización propias.
- Memoria espacial de observaciones para mantener coherencia temporal durante la ejecución.
- Inferencia verificable: el evaluador comprueba tamaño y SHA-256 de cada fichero contra `manifest.json` antes de cargar los pesos.
- No se declaran capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Investigación en imitación robótica: servir como referencia reproducible para comparar representaciones de política basadas en campos de puntuación frente a regresión directa de acciones, usando el evaluador oficial sobre RLBench.
- Evaluación comparativa en RLBench: ejecutar las 18 tareas con el protocolo declarado (25 episodios por tarea, tres repeticiones) para obtener una línea base del 88,1 % de éxito y contrastarla con otras políticas.
- Estudio de representaciones polinómicas: analizar cómo el campo de Bernstein sobre posición, orientación y pinza influye en la suavidad y estabilidad de las trayectorias generadas.
- Predicción de colisión en planificación: reutilizar la rama `collision.pt` como módulo auxiliar para filtrar acciones candidatas antes de enviarlas a un controlador.
- Integración en pipelines de simulación a física: emplear los pesos como punto de partida para ajuste fino con datos propios antes de transferir a un robot real, dado que el paquete está pensado para inferencia con el evaluador BernAct.
- Reproducción y auditoría de resultados: verificar la integridad de los pesos con los checksums del manifiesto y reproducir la evaluación publicada con el comando de smoke test sobre `close_jar`.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| RLBench TEST (18 tareas, 25 episodios por tarea, 3 repeticiones) | Tasa de éxito | 1.190 / 1.350 episodios (88,1 %) |

No se han publicado en la información disponible resultados desglosados por tarea, ni comparativas con otras políticas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,3 GB, pero el consumo real depende del checkpoint RVT-2 y de los pesos CLIP RN50, que se descargan por separado y no se cuantifican en la información disponible.
- GPU recomendadas: no disponible. El comando de evaluación permite seleccionar dispositivos (`--devices 0`), sin especificar modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: evaluador propio del repositorio de código BernAct (`./evaluation/run`), con modo smoke test (`--smoke`) y evaluación completa. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BernAct (este modelo) | RVT-2 (ankgoyal/rvt) | Manipulación en RLBench | no disponible | 88,1 % de éxito en RLBench TEST | no disponible | Hugging Face (zmdxt0329/BernAct) |
| RVT-2 (ankgoyal/rvt) | — | Manipulación en RLBench | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (ankgoyal/rvt) |
| Otras políticas de imitación en RLBench | — | Manipulación en RLBench | — | no disponible | — | — |

No se dispone de datos de benchmarks de RVT-2 ni de otras alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La evaluación se ha realizado exclusivamente en simulación (RLBench); el despliegue en un robot físico requiere integrar cámara, espacio de acciones y controlador propios, y no hay evidencia publicada de transferencia real.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- El paquete está pensado para inferencia con el evaluador BernAct y depende de componentes externos (RVT-2 y CLIP RN50) que deben descargarse por separado; una versión distinta de esos checkpoints puede invalidar los resultados.
- El evaluador valida tamaño y SHA-256 de cada `.pt` contra `manifest.json`; modificar o recuantizar los pesos romperá esa verificación.
- Solo se publican los pesos de la época 45; no hay información sobre épocas intermedias, curvas de entrenamiento ni variabilidad entre repeticiones.
- No se detallan sesgos, tasas de alucinación (concepto poco aplicable a una política robótica) ni limitaciones de contexto o idioma; al no procesar lenguaje natural, estas categorías no aplican directamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zmdxt0329/BernAct
- Repositorio de código BernAct: https://github.com/zmdxt0329/BernAct
- Checkpoint RVT-2 (base): https://huggingface.co/ankgoyal/rvt/tree/f4c52270ebd3041aba0ebd77f43f4e2c4e660287/rvt2
- Pesos CLIP RN50: https://openaipublic.azureedge.net/clip/models/afeb0e10f9e5a86da6080e35cf09123aca3b358a0c3e3b6c78a7b63bc04b6762/RN50.pt
