# obuntu-os/obuntu-verifier-v2

## Resumen

Obuntu Verifier v2 es un verificador compacto de acciones y objetivos para agentes de escritorio, desarrollado por obuntu-os como componente del sistema Obuntu Pilot. No es un modelo generativo de lenguaje: es un clasificador lineal puro en Python que, tras ejecutar una accion, estima dos probabilidades binarias (`goal_done` y `step_worked`) comparando el diff de pantalla contra el objetivo declarado. El artefacto completo pesa 4,6 KB en JSON y se ejecuta en CPU en menos de 1 milisegundo, sin dependencias de numpy ni ONNX.

Su relevancia radica en el nicho de computer-use agents: la verificacion de pasos suele requerir una segunda llamada a un LLM, con el coste y la latencia asociados. Obuntu Verifier v2 sustituye esa llamada por un head lineal con calibracion Platt, entrenado sobre 209 episodios de Obuntu Gym en 14 familias de tareas, y evaluado en 3 familias no vistas. En ese conjunto reservado alcanza un AUC de 0,9557 para `goal_done` y 0,9387 para `step_worked`, con una precision del 98,0 % en el "no" confiado de `step_worked` (150/153, 3 falsas alarmas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos cabezas lineales L2-regularizadas sobre caracteristicas de diff de pantalla enmascarado (`goal_done`: 28 caracteristicas; `step_worked`: 46 caracteristicas) |
| Parametros totales | No disponible (artefacto JSON de 4,6 KB; el numero de pesos no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador por paso, no secuencial) |
| Tipos de cuantizacion | No aplica (pesos en float64/JSON, sin cuantizacion) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | JSON (`obuntu-verifier-model/1`, `version: "v2"`) |

## Arquitectura y entrenamiento

El modelo se compone de dos cabezas lineales con regularizacion L2 entrenadas sobre caracteristicas de diferencia de pantalla enmascaradas respecto al objetivo: `goal_done` (28 caracteristicas) y `step_worked` (46 caracteristicas). La resolucion es convexa y exacta en float64 mediante L-BFGS, lo que elimina la variabilidad estocastica del entrenamiento. La fuerza de regularizacion (`l2`) y el peso de muestreo por familia se seleccionan por cabeza mediante validacion cruzada Leave-One-Family-Out (LOFO) sobre 14 familias de entrenamiento, con estandarizacion de caracteristicas local a cada pliegue. La calibracion Platt y los umbrales de decision derivan exclusivamente de predicciones out-of-fold de LOFO sobre el conjunto de entrenamiento.

El conjunto de entrenamiento son 209 episodios observables de Obuntu Gym repartidos en 14 familias: 1.093 filas con 209 positivos para `goal_done` y 1.050 filas con 210 positivos para `step_worked`, con licencia MIT. No se emplearon datos de benchmarks externos ni conjuntos reservados durante el entrenamiento o el ajuste. El esquema permite sustituir directamente a `verifier-v1.json` sin cambios de integracion.

## Capacidades

- Clasificacion binaria de finalizacion de objetivo (`goal_done`) a partir de un diff de pantalla y la descripcion del objetivo.
- Clasificacion binaria de exito del paso previo (`step_worked`) con probabilidad calibrada.
- Deteccion de pasos no productivos: el "no" confiado de `step_worked` (p <= 0,17) anade una nota `not_progress` y activa `ask_llm = True`.
- Ejecucion en CPU en menos de 1 ms por inferencia, sin numpy ni ONNX.
- Integracion como señal auxiliar en el bucle de control de Obuntu Pilot, sin capacidad de terminar tareas ni de saltar comprobaciones del LLM.
- Inferencia puramente determinista (solucion convexa, calibracion fija).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni soporte de agentes por si mismo.

## Casos de uso

- Bucle de control de agentes de escritorio: en cada paso, el agente ejecuta una accion y llama a `step_worked`; si la probabilidad de exito baja de 0,17, se marca `not_progress` y se fuerza una revision del LLM, evitando bucles de acciones repetidas sin efecto.
- Verificacion de pasos en entornos con restricciones de presupuesto: sustituye la segunda llamada a un LLM por una inferencia de menos de 1 ms en CPU, lo que reduce latencia y coste por paso en pipelines de automatizacion de escritorio.
- Auditoria offline de trazas de Obuntu Gym: al ser un JSON determinista de 4,6 KB, permite reanotar episodios ya registrados y medir que porcentaje de pasos fueron improductivos sin relanzar el agente.
- Filtrado previo de llamadas al LLM en produccion: el diseño solo enlaza el "no" confiado de `step_worked`, de modo que las alertas tienen una precision medida del 98,0 % y no interrumpen pasos validos.
- Despliegue en entornos sin acelerador: al no requerir numpy ni ONNX y operar en float64 puro, puede embeberse en imagenes de contenedor minimas o en maquinas de escritorio sin GPU.
- Prototipado de nuevos verificadores: el esquema `obuntu-verifier-model/1` y el pipeline LOFO documentado sirven de plantilla para entrenar cabezas equivalentes sobre nuevas familias de tareas de Obuntu Gym.
- Control de regresiones entre versiones: la comparacion v1 frente a v2 con metricas de AUC, accuracy, ECE y falsas alarmas permite decidir si actualizar el verificador en un despliegue existente.

## Benchmarks y rendimiento

Evaluacion reservada en Gym Eval sobre 3 familias no vistas (nunca usadas para entrenamiento ni ajuste), con transiciones negativas sinteticas.

| Metrica | Verifier v1 | Verifier v2 | Delta |
|---|---:|---:|---:|
| Tamano | 5,3 KB | 4,6 KB | -0,7 KB |
| `goal_done` AUC (n=230, 43 pos) | 0,9422 | 0,9557 | +0,0135 |
| `goal_done` accuracy @ 0,5 | 89,1 % | 90,9 % | +1,8 pts |
| `goal_done` ECE | 0,070 | 0,066 | -0,004 |
| `step_worked` AUC (n=235, 47 pos) | 0,9281 | 0,9387 | +0,0106 (IC 95 % [+0,0013, +0,0216]) |
| `step_worked` accuracy @ 0,5 | 89,8 % | 93,2 % | +3,4 pts |
| `step_worked` precision del "no" confiado (cabeza de produccion) | 96,3 % (155/161, 6 falsas alarmas) | 98,0 % (150/153, 3 falsas alarmas) | +1,7 pts |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo es un JSON de 4,6 KB ejecutado en CPU.
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier consumer GPU y, de hecho, en cualquier CPU.
- Opciones de despliegue: integracion nativa en Obuntu Pilot (`obuntu-model-fetch verifier`), ejecucion directa en Python puro sin numpy ni ONNX.
- Latencia: inferior a 1 ms por inferencia en CPU segun la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obuntu Verifier v2 | 4,6 KB (JSON) | No aplica | Clasificador lineal de verificacion de pasos y objetivos | MIT | Hugging Face y release de GitHub |
| Obuntu Verifier v1 | 5,3 KB (JSON) | No aplica | Version anterior, sustitucion directa | MIT | Incluida en el mismo release (`verifier-v1.json`) |
| Verificadores basados en LLM | Parametros del LLM subyacente | Ventana del LLM | Segunda llamada al LLM para juzgar el paso | Depende del LLM | Generica |

No se dispone de datos de otros verificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion reservado cubre solo 3 familias no vistas con 47 pasos positivos y transiciones negativas sinteticas; la tasa real de falsas alarmas en interfaces graficas depende de la riqueza del arbol de accesibilidad de cada aplicacion.
- `goal_done` no esta enlazado en produccion: ningun umbral alcanza el 99 % de precision sobre el conjunto de entrenamiento.
- El unico uso productivo es el "no" confiado de `step_worked` (p <= 0,17), que solo anade `not_progress` y activa `ask_llm = True`; nunca termina una tarea ni omite una comprobacion del LLM.
- Idioma de trabajo limitado al ingles.
- No es un modelo generativo: no puede razonar, planificar ni generar texto o codigo.
- El entrenamiento se limita a 209 episodios de 14 familias de Obuntu Gym; el rendimiento fuera de ese dominio no esta caracterizado.
- Licencia MIT, sin restricciones de uso comercial conocidas; se distribuye con `LICENSE.txt` y `LICENSE-NOTES.txt` en el release.
- La integracion depende de caracteristicas de diff de pantalla y de la tarea declarada; entornos sin observabilidad fiable de la interfaz pueden degradar la precision.

## Enlaces

- [Hugging Face: obuntu-os/obuntu-verifier-v2](https://huggingface.co/obuntu-os/obuntu-verifier-v2)
- [GitHub release model-verifier-v2](https://github.com/obuntu-os/obuntu/releases/tag/model-verifier-v2)
- Archivo `obuntu-model-verifier-v2.tar.gz`, SHA-256: `85f2692a6cd4d593ca72050730140125109bf0fe80cecdf56d4d403b3e3a5cba`
