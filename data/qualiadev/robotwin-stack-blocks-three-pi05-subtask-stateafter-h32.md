# qualiadev/robotwin-stack-blocks-three-pi05-subtask-stateafter-h32

## Resumen

El modelo `qualiadev/robotwin-stack-blocks-three-pi05-subtask-stateafter-h32` es un fine-tune experimental del modelo base `lerobot/pi05_base`, un vision-language-action (VLA) de la familia pi0.5 desarrollada por Physical Intelligence y publicada a traves de LeRobot. El autor, `qualiadev`, lo ha entrenado sobre 50 demostraciones expertas de la tarea `stack_blocks_three` del simulador RoboTwin 2.0, con el embodiment `aloha_agilex` (dos brazos, camara frontal y dos camaras de muneca). El checkpoint publicado corresponde al paso 9999 y usa acciones delta en espacio de articulaciones (joint-space).

La particularidad de esta variante es su diseno jerarquico: el modelo genera primero un subtask experto a partir de las imagenes y el prompt de tarea, sin recibir el estado del robot, y despues produce las acciones condicionadas por ese subtask y por el estado. El sufijo `h32` y la etiqueta "state after subtask" indican esta separacion entre la fase de planificacion y la de control. El modelo esta pensado exclusivamente para evaluacion en simulacion dentro del benchmark RoboTwin, no para despliegue en hardware real.

Es relevante para investigadores que comparan politicas de investigacion (q-research) en RoboTwin 2.0, porque ofrece un punto de referencia reproducible con prompts fijos y un conjunto de datos limpio de 50 demostraciones. El repositorio ocupa 122,8 GB y se distribuye en formato safetensors bajo licencia "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de pi0.5, con flujo jerarquico subtask-accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar publicados) |
| Idiomas soportados | no disponible (prompts de tarea en ingles) |
| Licencia | other |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base (fine-tune) |
| Libreria | openpi |
| Embodiment | aloha_agilex (dos brazos, tres camaras) |
| Tipo de accion | delta en espacio de articulaciones (joint-space) |
| Checkpoint | paso 9999 |
| Tamano del repositorio | 122,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA de la familia pi0.5 que combina un codificador visual y un modelo de lenguaje para producir acciones motoras. Sobre esa base, `qualiadev` ha implementado una estructura jerarquica de dos etapas: la primera genera un subtask experto a partir de las imagenes de las tres camaras (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) y del prompt de tarea, sin acceso al estado del robot; la segunda produce las acciones delta en espacio de articulaciones condicionadas por ese subtask y por el estado. Esta separacion busca desacoplar la planificacion semantica del control motor de bajo nivel.

El entrenamiento se realizo sobre el dataset `qualiadev/robotwin2-stack-blocks-three-clean50-subtasks`, que contiene 50 demostraciones expertas de la tarea `stack_blocks_three` en escenas limpias (sin aleatorizacion) del simulador RoboTwin 2.0. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset mas alla de las 50 demostraciones, ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de acciones motoras en espacio de articulaciones para un robot bimanual `aloha_agilex` en simulacion.
- Percepcion visual multi-camara: procesa simultaneamente vista frontal y dos vistas de muneca.
- Planificacion jerarquica: genera un subtask experto intermedio antes de producir acciones.
- Condicionamiento por prompt de tarea en lenguaje natural, con un conjunto cerrado de 18 prompts admitidos (el servidor rechaza cualquier otro).
- Ejecucion de la tarea especifica `stack_blocks_three`: apilar bloques rojo, verde y azul en orden vertical.
- No soporta tool calling, function calling, agentes multi-paso genericos ni capacidades multilingues mas alla de los prompts en ingles.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Evaluacion de referencia en RoboTwin 2.0: sirve como politica base contra la que comparar otras q-research policies en la tarea `stack_blocks_three`, gracias a sus prompts fijos y su checkpoint reproducible en el paso 9999.
- Estudio de planificacion jerarquica: permite analizar como afecta la separacion entre subtask y accion al exito de la tarea, comparando con variantes no jerarquicas del mismo modelo base.
- Investigacion en aprendizaje por imitacion con pocos datos: con solo 50 demostraciones limpias, es un caso de estudio de fine-tuning de un VLA grande sobre un dataset reducido.
- Analisis de robustez a prompts: al admitir 18 formulaciones distintas de la misma tarea, permite medir la sensibilidad del modelo a la redaccion del prompt.
- Benchmarking de control bimanual: el embodiment `aloha_agilex` con dos brazos y tres camaras lo hace util para evaluar coordinacion bimanual en simulacion.
- Reproducibilidad de experimentos: el checkpoint fijo y el dataset publico permiten replicar resultados en entornos de investigacion sin acceso a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 122,8 GB sugiere pesos de gran tamano, pero no se documenta la huella en memoria ni el numero de parametros.
- GPU recomendadas: no disponible en la model card; por el tamano del repositorio se anticipa necesidad de GPU de datacenter (A100, H100) o multiples GPU, aunque no esta confirmado.
- Cabe en GPU consumer: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: libreria `openpi`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no son adecuadas para un VLA de robotica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-stack-blocks-three-pi05-subtask-stateafter-h32 | no disponible | no disponible | stack_blocks_three en RoboTwin 2.0 | other | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | VLA general base | no disponible | Hugging Face |
| Otras q-research policies en RoboTwin | no disponible | no disponible | tareas RoboTwin 2.0 | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion: el modelo no ha sido entrenado ni probado en ningun robot real; la model card prohibe explicitamente desplegarlo en hardware.
- Tarea unica: solo ejecuta `stack_blocks_three`; no generaliza a otras tareas.
- Dataset limitado: 50 demostraciones en escenas limpias sin aleatorizacion, lo que reduce la robustez ante variaciones visuales o de iluminacion.
- Prompts cerrados: el servidor rechaza cualquier prompt distinto de los 18 documentados, lo que limita la interaccion en lenguaje natural.
- Riesgo de alucinacion en la fase de subtask: al generar el subtask sin estado del robot, puede producir planes incoherentes con la situacion real.
- Licencia "other": no se especifican los terminos exactos de uso comercial; debe revisarse antes de cualquier aplicacion productiva.
- Idiomas: no se documenta soporte multilingue; los prompts estan en ingles.
- Sin datos de benchmarks ni de sesgos: no hay informacion publicada sobre sesgos conocidos ni metricas de exito.
- Repositorio de gran tamano (122,8 GB): requiere almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robotwin-stack-blocks-three-pi05-subtask-stateafter-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robotwin2-stack-blocks-three-clean50-subtasks
- Libreria openpi: no disponible en la informacion proporcionada
- Simulador RoboTwin 2.0: no disponible en la informacion proporcionada
