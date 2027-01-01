# xli431/CoreSense-UR3Monitor

## Resumen

CoreSense-UR3Monitor es un paquete de clasificadores offline para telemetría de un robot colaborativo Universal Robots UR3, publicado por el usuario xli431 dentro del proyecto CoreSense. Detecta dos eventos concretos en ciclo de operación: paradas de protección (*protective stop*) y pérdida de agarre (*grip loss*). No es una red neuronal ni un modelo de lenguaje: son seis bosques aleatorios de 400 árboles cada uno (tres variantes de características por cada uno de los dos objetivos), implementados en NumPy y empaquetados con sus umbrales calibrados.

El modelo puntúa cada fila de un ciclo registrado en su propia marca temporal y emite una puntuación calibrada y un flag booleano. La variante multimodal (corrientes de los seis ejes, velocidades de los seis ejes y temperaturas de las seis articulaciones, 32 características con diferencias de primer orden) alcanza 0,994 AUROC en paradas de protección y 0,729 en pérdida de agarre sobre 36 ciclos retenidos. La relevancia actual es de tipo metodológico: es un ejemplo de publicación reproducible y auditable de un detector industrial, con verificación numérica incluida y una corrección explícita sobre una discrepancia con el preprint asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bosque aleatorio (400 árboles por estimador, 6 estimadores) |
| Parametros totales | No disponible (no es una red neuronal; el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; trabaja por ciclo de operación, fila a fila |
| Tipos de cuantizacion | No aplica; parámetros de árbol almacenados y ejecutados en NumPy |
| Idiomas soportados | Inglés (etiquetas y documentación); los datos son numéricos |
| Licencia | No disponible en el repositorio; el dataset de origen es CC BY 4.0 |
| Formato de pesos | Parámetros de árbol y medianas almacenados en archivos del repo (JSON/NumPy), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada uno de los seis clasificadores es un bosque aleatorio de 400 árboles con submuestreo balanceado, tamaño mínimo de hoja de 3 y submuestreo de características de raíz cuadrada. Las tres variantes de características son: `tool_current` (solo la corriente de la herramienta, 2 características con diferencias), `all_currents` (corriente de la herramienta y corrientes de J0 a J5, 14 características) y `physical_multimodal` (todas las corrientes, velocidades de J0 a J5 y temperaturas T0 y T1 a T5, 32 características). El pipeline calcula diferencias de primer orden de corrientes y velocidades dentro de cada ciclo, pone a cero la primera diferencia o las ausentes y rellena los huecos con las medianas guardadas del entrenamiento. Las temperaturas y los umbrales se seleccionaron sobre ciclos de calibración independientes de los de entrenamiento y test.

El autor documenta una corrección importante: el preprint de CoreSense describe las tres variantes de telemetría como modelos logísticos, pero el código de entrenamiento archivado y los seis estimadores ajustados son bosques aleatorios. Esta versión conserva esos bosques y sus umbrales originales, y la implementación en NumPy reproduce las métricas publicadas sobre 1.129 filas de parada de protección y 1.137 filas de pérdida de agarre. Los datos proceden del dataset UR3 CobotOps (Tyrovolas, Aliev, Antonelli y Stylios, UCI Machine Learning Repository, 2024, CC BY 4.0); el archivo excluye la telemetría cruda.

## Capacidades

- Clasificación binaria por fila de dos eventos: parada de protección y pérdida de agarre.
- Tres variantes de entrada por objetivo según las señales disponibles (corriente de herramienta, todas las corrientes, multimodal físico).
- Salida con puntuación calibrada y flag booleano por fila, con umbral archivado.
- Ingeniería de características integrada: diferencias de primer orden intra-ciclo e imputación con medianas de entrenamiento.
- Ejecución en CPU con únicamente NumPy como dependencia.
- Reproducibilidad verificada: incluye `verification.json` con los resultados de replicación.
- No soporta tool calling, ni agentes, ni generación de texto, ni visión, ni audio.

## Casos de uso

- Auditoría posterior de ciclos en una célula UR3: volcar los registros de un turno y puntuar cada fila para localizar qué ciclos contuvieron paradas de protección o pérdidas de agarre, usando la variante multimodal por su 0,994 AUROC en paradas.
- Análisis de causa raíz en mantenimiento: comparar la distribución de puntuaciones por ciclo y por articulación (corrientes J0-J5, temperaturas) para priorizar inspecciones de pinza o de ejes con mayor tasa de eventos.
- Control de calidad en laboratorio de robótica: validar que un conjunto de ciclos de referencia no contiene eventos no etiquetados antes de usarlo como baseline en experimentos.
- Detección de anomalías en telemetría ya almacenada: si el robot solo expone la corriente de la herramienta, la variante `tool_current` sirve para descartar lecturas anómalas, aunque su umbral marca todas las filas y no discrimina.
- Enseñanza y experimentación reproducible: el notebook de CPU permite recorrer el pipeline completo de características, calibración y evaluación en un portátil sin GPU.
- Base para investigar transferencia entre robots: el paquete expone variantes y umbrales que pueden reentrenarse o recalibrarse sobre datos propios, ya que el autor no ha validado transferencia entre robots.
- Referencia metodológica en publicación científica: ilustra cómo documentar discrepancias entre preprint e implementación sin ocultar los cambios.

## Benchmarks y rendimiento

Resultados sobre 36 ciclos retenidos (la cobertura es la fracción de filas en o por debajo del umbral; los fallos cuentan filas positivas en o por debajo del umbral):

| Objetivo | Características | AUROC | AUPRC | Cobertura | Fallos |
|---|---|---:|---:|---:|---:|
| Parada de protección | Corriente de herramienta | 0,691 | 0,061 | 0 % | 0 / 35 |
| Parada de protección | Todas las corrientes | 0,989 | 0,693 | 47,1 % | 0 / 35 |
| Parada de protección | Multimodal | 0,994 | 0,805 | 61,9 % | 0 / 35 |
| Pérdida de agarre | Corriente de herramienta | 0,530 | 0,055 | 0 % | 0 / 54 |
| Pérdida de agarre | Todas las corrientes | 0,664 | 0,254 | 24,7 % | 11 / 54 |
| Pérdida de agarre | Multimodal | 0,729 | 0,297 | 29,6 % | 9 / 54 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la ejecución es en CPU con NumPy.
- GPU recomendadas: ninguna; funciona en cualquier CPU x86 o ARM con Python 3 y NumPy >= 1.22.
- Cabe en GPU de consumo: no aplica (no hay inferencia con acelerador).
- Despliegue: script `ur3_monitor.py` del repositorio; el notebook de CPU publicado en el Space Robot-Model-Finder; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el coste es el de evaluar 400 árboles por estimador y fila en NumPy.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | AUROC parada | AUROC agarre | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CoreSense-UR3Monitor (multimodal) | Bosque aleatorio, 400 árboles | 32 características | 0,994 | 0,729 | No disponible | Hugging Face, 0 descargas |
| CoreSense-UR3Monitor (all_currents) | Bosque aleatorio, 400 árboles | 14 características | 0,989 | 0,664 | No disponible | Hugging Face, 0 descargas |
| CoreSense-UR3Monitor (tool_current) | Bosque aleatorio, 400 árboles | 2 características | 0,691 | 0,530 | No disponible | Hugging Face, 0 descargas |

No se han identificado en la información disponible modelos alternativos de detección de fallos en UR3 para comparar.

## Limitaciones y advertencias

- Los tests no establecen aviso anticipado ni seguridad en tiempo real: la puntuación se emite en la propia marca temporal del evento.
- No se ha validado transferencia entre robots, predicción de eventos futuros ni intervención sobre hardware.
- La variante `tool_current` marca todas las filas con su umbral, por lo que es inútil para filtrar; el AUPRC de 0,055 y 0,061 lo confirma.
- En pérdida de agarre, el modelo multimodal falló 9 de 54 positivos (por encima del objetivo de calibración del 5 %); en paradas de protección, los 35 positivos son una muestra pequeña y cero fallos no es una garantía.
- Las filas del mismo ciclo están correlacionadas; agregar métricas por fila puede sobreestimar el rendimiento.
- Hay que respetar el orden de las filas, puntuar ciclo a ciclo y no concatenar ciclos no relacionados ni usar los flags objetivo como predictores.
- La licencia del paquete no está declarada; la licencia CC BY 4.0 corresponde al dataset UR3 CobotOps, no al modelo. Antes de uso comercial hay que aclarar la licencia con el autor.
- Discrepancia documentada entre el preprint (modelos logísticos) y la implementación (bosques aleatorios); cualquier comparación con el artículo debe tenerlo en cuenta.
- El repositorio no incluye telemetría cruda; la reproducibilidad completa depende de obtener el dataset de UCI por separado.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos generativos, pero sí existe el riesgo de generalizar métricas de 36 ciclos de un único UR3 a otros robots o configuraciones de célula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xli431/CoreSense-UR3Monitor
- Notebook de vista previa en CPU: https://huggingface.co/spaces/xli431/Robot-Model-Finder/blob/main/CoreSense-UR3Monitor.ipynb
- Notebook en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/spaces/xli431/Robot-Model-Finder/blob/main/CoreSense-UR3Monitor.ipynb
- Comparador de los seis modelos: https://huggingface.co/spaces/xli431/Robot-Model-Finder
- Modelos relacionados: https://huggingface.co/collections/xli431/robot-failure-detection-and-sensor-fusion
- Paper CoreSense: https://arxiv.org/abs/2609.19512
- Resultados de verificación (referencia en la model card): verification.json
- Configuración, nombres de características y umbrales (referencia en la model card): config.json
- Dataset UR3 CobotOps: https://doi.org/10.24432/C5J891
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
