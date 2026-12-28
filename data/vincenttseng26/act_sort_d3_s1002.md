# vincenttseng26/act_sort_d3_s1002

## Resumen

`act_sort_d3_s1002` es un policy de robotica basado en la arquitectura ACT (Action Chunking with Transformers) entrenado con la libreria LeRobot de Hugging Face para la tarea `HCIS-CubeSorting-SingleArm-v0`: colocar un cubo sobre la plataforma de su mismo color con un brazo robotico. Lo publica el usuario `vincenttseng26` como parte de un proyecto de curso de IA fisica (physical-ai26-course-project) y corresponde al checkpoint final de una ejecucion de 100.000 pasos (batch size 8, semilla 1002) sobre el dataset propio `vincenttseng26/cubesort_d3`.

El modelo pesa 51.673.736 parametros y se distribuye en formato safetensors con licencia MIT, lo que permite reutilizarlo y adaptarlo sin restricciones comerciales. Su relevancia es acotada pero concreta: es un ejemplo reproducible de policy de manipulacion con evaluacion cuantificada (172 de 180 episodios con exito en la evaluacion publicada) y un pipeline completo (dataset, script de evaluacion y repositorio de tareas) que sirve como referencia para quien quiera entrenar o comparar policies ACT en entornos simulados.

No es un modelo de lenguaje ni tiene capacidades de generacion de texto, razonamiento o vision general: su entrada y salida son observaciones y acciones de robot. Por eso varias filas de la tabla tecnica figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), policy de imitacion para robotica |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: policy de horizonte de accion fijo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `lerobot`, pipeline `robotics`) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una policy de aprendizaje por imitacion que predice un chunk de acciones futuras a partir de las observaciones visuales y del estado del robot, en lugar de una unica accion por paso. Segun los metadatos del Hub, el modelo tiene 51.673.736 parametros y se carga mediante la libreria `lerobot`.

El entrenamiento se realizo durante 100.000 pasos con batch size 8 y semilla 1002 sobre el dataset `vincenttseng26/cubesort_d3`, en la tarea `HCIS-CubeSorting-SingleArm-v0` (colocar el cubo sobre la plataforma de su color) con un brazo robotico. El autor indica que el checkpoint publicado es el ultimo de esa ejecucion. No se documentan en la informacion disponible el numero de tokens o episodios de entrenamiento, la composicion detallada del dataset, ni si hubo etapas de RLHF/DPO (en robotica por imitacion no es el esquema habitual, pero no se confirma en la model card).

## Capacidades

- Control de manipulacion con un brazo robotico en simulacion para la tarea de clasificacion de cubos por color sobre plataformas.
- Aprendizaje por imitacion con prediccion de chunks de acciones (ACT), orientado a ejecucion de trayectorias cortas y repetitivas.
- Evaluacion reproducible mediante el script `eval/cube_sorting_eval.py` del repositorio del curso.
- Integracion con el ecosistema LeRobot (`library_name: lerobot`, `pipeline_tag: robotics`).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision generalista, tool calling, agentes, capacidades multilingues ni modos de razonamiento.

## Casos de uso

- **Reproduccion de un pipeline de robotica completo**: sirve como referencia para montar un flujo end-to-end con LeRobot (dataset, entrenamiento, evaluacion) y verificar resultados con el script publicado.
- **Evaluacion comparativa de semillas y checkpoints**: el autor reporta resultados de tres semillas (172, 162 y 159 exitos de 180 episodios), lo que permite comparar `s1002` frente a las otras ejecuciones como linea base de estabilidad del entrenamiento.
- **Banco de pruebas para simulacion de clasificacion con un brazo**: la tarea `HCIS-CubeSorting-SingleArm-v0` con 9 combinaciones de color y ranura es un caso controlado para medir tasa de exito por categoria.
- **Punto de partida para fine-tuning en tareas de pick-and-place**: al tener 51,7 M de parametros y licencia MIT, es viable reentrenarlo con pocos episodios adicionales para variantes de la misma tarea.
- **Docencia y practicas de IA fisica**: el repositorio `physical-ai26-course-project` incluye la documentacion `CUBE_SORTING.md`, lo que facilita su uso en un curso o taller reproducible.
- **Validacion de entornos de evaluacion**: la combinacion de checkpoint y script de evaluacion permite comprobar la integridad de un simulador o de una instalacion de LeRobot antes de escalar experimentos.

## Benchmarks y rendimiento

La model card publica la tasa de exito en la evaluacion, con 180 episodios (20 por cada una de las 9 combinaciones de color y ranura, 20 s por episodio, semilla 42):

| Modelo | Episodios con exito | Tasa de exito |
|---|---|---|
| act_sort_d3_s1002 (esta checkpoint, semilla 1002) | 172 / 180 | 95,6 % |
| Otras dos semillas de entrenamiento (sin identificar) | 162 / 180 | 90,0 % |
| Otras dos semillas de entrenamiento (sin identificar) | 159 / 180 | 88,3 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 M de parametros en safetensors (repo de 0,2 GB) el modelo cabe holgadamente en GPUs consumer, incluida una RTX 4090, y previsiblemente en tarjetas con 4-8 GB de VRAM.
- GPUs recomendadas: no disponible en la documentacion; por tamano, cualquier GPU CUDA consumer reciente es suficiente.
- Cabe en GPU consumer: si, dado el tamano de pesos indicado en el Hub (0,2 GB de repositorio).
- Opciones de despliegue: carga con la libreria `lerobot` (LeRobot de Hugging Face), en el entorno del repositorio del curso `physical-ai26-course-project`; no se documentan soportes vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de policy).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_sort_d3_s1002 | 51.673.736 | no aplica | 172/180 episodios (95,6 %) en la tarea de clasificacion de cubos | MIT | Hugging Face (`vincenttseng26/act_sort_d3_s1002`) |
| Otras dos semillas del mismo proyecto (sin nombre publico) | no disponible | no aplica | 162/180 y 159/180 | MIT (asumido, no confirmado) | no disponible |
| Alternativas ACT genericas de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos comparables fuera del propio proyecto; las filas distintas a `act_sort_d3_s1002` quedan como no disponibles.

## Limitaciones y advertencias

- Es una policy de robotica especializada en una unica tarea y entorno; no generaliza a otras tareas, objetos o morfologias de robot.
- No tiene capacidades linguisticas, de vision generalista ni de razonamiento; no debe emplearse fuera de su proposito.
- La model card condiciona el uso a disponer del repositorio del curso con la tarea implementada (`CUBE_SORTING.md`); sin ese entorno los pesos no son operativos.
- La evaluacion se realizo en simulacion (172/180, semilla 42); no hay datos de transferencia a robot real ni de robustez ante cambios de iluminacion o textura.
- La tasa de exito varia segun la semilla (172 frente a 162 y 159 de 180), lo que indica sensibilidad al entrenamiento; conviene validar la semilla elegida en el entorno objetivo.
- No se documentan sesgos ni riesgos de alucinacion en el sentido habitual de modelos de lenguaje; el riesgo principal es de fallo fisico o de manipulacion incorrecta en el entorno robotico.
- Licencia MIT: permite uso comercial y modificaciones, siempre que se incluya el aviso de copyright y la licencia; no se han detectado restricciones adicionales en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 2026-12-28, por lo que no tiene validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vincenttseng26/act_sort_d3_s1002
- Dataset de entrenamiento: https://huggingface.co/datasets/vincenttseng26/cubesort_d3
- Repositorio del curso y documentacion de la tarea: https://github.com/vincenttseng26/physical-ai26-course-project/blob/cup-stacking/cp_tools/CUBE_SORTING.md
