# sungguk/TickCUA-0.2M

## Resumen
TickCUA-0.2M es un modelo de computer use en tiempo real desarrollado por sungguk (sunggukcha), con aproximadamente 0,2 millones de parametros, disenado para resolver tareas de razonamiento temporal y localizacion visual (visual grounding) sobre secuencias de capturas de pantalla RGB. El problema que aborda es concreto: determinar que trabajo fallo primero, ultimo, paso primero o paso ultimo en listas de entre cuatro y siete trabajos cuyos estados cambian en el tiempo; el orden inverso de las alertas produce el mismo pixel final pero exige un clic distinto.

El modelo procesa un frame RGB cada vez (forma 352x576x3, uint8) y mantiene una clave visual en memoria para el trabajo solicitado, emitiendo un punto (x, y) o `None` mientras espera. Su relevancia radica en que demuestra que tareas de interfaz con dependencia temporal pueden resolverse con una huella de parametros minima, entrenable localmente en CPU, y con un conjunto de datos sintetico auditado de 1.188 listas y 8.316 pantallas RGB etiquetadas.

La release incluye implementacion del modelo, generador de pantallas, recetas de entrenamiento, evaluacion y tests; las etiquetas think no se mencionan en la model card. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual seguido de un lector de cuatro bits (segun la model card; no se detalla el tipo exacto de capa) |
| Parametros totales | ~0,2M (0.2M, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en texto; memoria visual por `reset(command)` sobre un flujo de frames RGB de 352x576 |
| Tipos de cuantizacion | no disponible (el lector opera en cuatro bits segun la model card) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` y `config.json` tras el entrenamiento local); los pesos preentrenados, adaptadores y logs no forman parte de esta release |

## Arquitectura y entrenamiento
La arquitectura consta de dos etapas: un encoder visual y un lector cuantizado a cuatro bits. El entrenamiento sigue un procedimiento de dos fases documentado en las recetas: el encoder visual se entrena durante 40 epocas y despues el lector de cuatro bits se ajusta durante 650 actualizaciones sobre las salidas congeladas del encoder. El lector puede entrenarse en CPU y el encoder en GPU con `--device cuda`.

Los datos provienen del dataset sintetico TickCUA Boards, con 1.188 listas y 8.316 pantallas RGB etiquetadas mas una particion adicional "Fresh" de 512 listas y 3.584 pantallas para comparacion pareada. Las particiones descritas son: Train (256 listas, 1.792 pantallas), Validation (36 listas, 252), Test (384 listas, 2.688) y Fresh (512 listas, 3.584). El renderizado se valida con un digests unico sobre las 4.732 pantallas de las tres primeras particiones, y el modelo se evalua por parejas de orden (ambos ordenes de cada comando). No se reporta uso de RLHF ni DPO.

## Capacidades
- Computer use en tiempo real: procesa frames RGB de forma incremental y propone un unico punto de clic o espera (`None`).
- Razonamiento temporal: distingue el orden de eventos en listas de 4 a 7 trabajos, respondiendo a comandos `first failed`, `last failed`, `first passed` y `last passed`.
- Visual grounding: localiza el boton objetivo en una columna fija de la pantalla.
- Memoria visual dirigida por tarea: mantiene una clave visual entre frames para el trabajo solicitado y la reinicia con `reset(command)`.
- Streaming: la interfaz `step(rgb)` devuelve un punto por frame o `None` si aun no procede clicar.
- Evaluacion con plazos: las recetas de evaluacion contabilizan retardos de procesamiento y de cola.
- Recuperacion de comparaciones interrumpidas (segun los tests incluidos).
- No dispone de capacidades de generacion de texto libre, tool calling, vision generativa, audio ni agentes multi-paso fuera del bucle propuesto/espera.

## Casos de uso
- Monitorizacion de paneles de operaciones: el modelo observa capturas periodicas de una tabla de trabajos y, ante el comando `first failed`, devuelve las coordenadas del boton del trabajo que fallo primero, util cuando la columna de estado se actualiza de forma asincrona.
- Automatizacion de pruebas de interfaz: integrado en un pipeline que reproduce secuencias de estado (alertas, desbloqueos) y comprueba que el agente clica el boton correcto en ambos ordenes de la misma secuencia final.
- Seleccion de tareas en colas de trabajo: con listas de 4 a 7 elementos y una columna de nombres fija, sirve para elegir la ultima tarea aprobada antes de lanzar un reintento.
- Agentes locales en CPU: al entrenarse en CPU y ocupar aproximadamente 0,2M parametros, es viable en entornos sin GPU para prototipos de automatizacion de escritorio.
- Investigacion en razonamiento temporal: el conjunto TickCUA Boards y el codigo de evaluacion por parejas permiten estudiar el efecto del orden de eventos con entrenamiento reproducible desde cero.
- Validacion de renderizadores de interfaz: las recetas reconstruyen y verifican 4.732 pantallas contra un digest, por lo que el flujo sirve para comprobar la determinismo de un renderer propio con `--allow-renderer-drift` para variantes locales.
- Filtro preliminar de clics sobre cuadriculas de estado: combinado con una capa posterior que valide la accion, propone candidatos de clic sobre botones habilitados de la cuenta de origen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que la evaluacion reporta aciertos por pareja de orden, listas resueltas en ambos ordenes y listas resueltas bajo las ocho historias, pero no incluye cifras en la informacion proporcionada.

| Modelo | Metrica | Resultado |
|---|---|---|
| TickCUA-0.2M | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada: no disponible numericamente; con ~0,2M parametros el modelo cabe en una GPU de consumo muy modesta y puede ejecutarse solo en CPU.
- GPU recomendadas: no se requiere GPU para inferencia; la model card recomienda `--device cuda` solo para entrenar el encoder visual. No hay recomendaciones concretas de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, y ademas en CPU; los ejemplos usan `device="cpu"`.
- Opciones de despliegue: inferencia nativa PyTorch con `TickCUA.from_pretrained(...)`; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion cuantifica retardos de procesamiento y cola en los experimentos con plazos, pero no se publican cifras en la informacion proporcionada.
- Almacenamiento: el modelo entrenado se guarda en `runs/reproduction/model/`; los datos completos de pantallas se distribuyen en un archivo NumPy comprimido.

## Comparativa con modelos similares
No disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TickCUA-0.2M | ~0,2M | no disponible | MIT | codigo y dataset; pesos preentrenados fuera de la release |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No hay pesos preentrenados, adaptadores ni logs en esta release: para obtener predicciones hay que entrenar localmente (`runs/reproduction/model`).
- El agente esta especializado en listas de columnas fijas con 4 a 7 trabajos; mover la columna de nombres o eliminar el objetivo puede provocar clics erroneos.
- La interfaz solo propone un punto; no ejecuta acciones ni valida el estado posterior.
- Solo soporta ingles (`en`) y comandos cerrados (`first failed`, `last failed`, `first passed`, `last passed`).
- Riesgo de alucinacion visual: no se reportan tasas de falsos positivos ni de clics fuera objetivo; la metrica de acierto se limita a que el primer punto caiga dentro del boton correcto de una cuenta de origen habilitada.
- El renderizado exacto depende de fuentes DejaVu y Liberation, Pillow y FreeType (referencia Pillow 13.0.0 en Linux); diferencias de pixel obligan a regenerar los datos.
- La variacion del entrenamiento puede alterar los resultados de la evaluacion, segun la propia model card.
- Sesgos conocidos: no disponibles; el modelo se entrena con datos sinteticos y no hay análisis de sesgo publicado.
- Licencia MIT: permite uso comercial, pero el uso en produccion recomendaria validacion adicional por las limitaciones anteriores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sungguk/TickCUA-0.2M
- Dataset TickCUA Boards: https://huggingface.co/datasets/sungguk/TickCUA-Boards
- Archivo de pantallas (NumPy): https://huggingface.co/datasets/sungguk/TickCUA-Boards/resolve/main/tickcua-npz-v1.zip
- Guia de campo y ejemplo de replay del dataset: https://huggingface.co/datasets/sungguk/TickCUA-Boards
- Guia de experimentos: https://huggingface.co/sungguk/TickCUA-0.2M/blob/main/EXPERIMENTS.md
- Articulo en arXiv: https://arxiv.org/abs/2612.44286
- PDF del articulo: https://arxiv.org/pdf/2612.44286
- Demo en navegador: https://sunggukcha.github.io/tickcua/#try
- Recorrido de la figura 2: https://sunggukcha.github.io/tickcua/#paperPair
