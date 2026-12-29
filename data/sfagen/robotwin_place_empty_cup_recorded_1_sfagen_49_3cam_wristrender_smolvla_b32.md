# SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32

## Resumen

`SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32` es un modelo vision-language-action (VLA) para robotica, obtenido por ajuste fino de `lerobot/smolvla_base` mediante la libreria LeRobot (version 0.6.2) y publicado por el usuario SFAgen. Resuelve una tarea concreta de manipulacion con brazo robotico: "Lift the rounded base blue cup up and drop it on the flat surface gray wooden coaster" ("levantar la taza azul de base redondeada y dejarla sobre el posavasos de madera gris"). Recibe el estado del brazo (vector de 6 componentes) y tres imagenes de 256x256 píxeles (camaras `cam_high`, `cam_left_wrist` y `cam_right_wrist`) y emite una accion de 14 dimensiones.

El modelo se apoya en SmolVLA, una arquitectura VLA compacta de unos 450 millones de parametros de pesos, disenada para tener costes computacionales reducidos y poder desplegarse en hardware de consumo. Es relevante ahora porque ilustra el flujo actual de imitacion robotica en codigo abierto: partir de un modelo base preentrenado, ajustarlo con un dataset pequeno (50 episodios, 11.880 frames a 30 FPS) y ejecutarlo en un robot real con la CLI `lerobot-rollout`.

El repositorio ocupa 0,9 GB, no tiene descargas ni likes en el momento de la consulta, y el autor no proporciona resultados de evaluacion en robot real. No se especifican idiomas ni datos de benchmark adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) SmolVLA, basada en lerobot/smolvla_base; combinacion de codificador visual y modelo linguistico con cabeza de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en la misma forma que en un LLM; se especifican ventanas de observacion por episodio, sin dato publicado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni int8/int4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entrada de observacion | `observation.state` (6,), 3 imagenes `(3, 256, 256)` |
| Salida | `action` (14,) |
| Tipo de robot | `arm` (brazo) |
| Camaras | `cam_high`, `cam_left_wrist`, `cam_right_wrist` |
| Libreria | lerobot 0.6.2 |
| Dataset de entrenamiento | SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristrender (50 episodios, 11.880 frames, 30 FPS) |
| Pasos de entrenamiento | 20.000 |
| Tamano batch | 32 |
| Optimizador | AdamW |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que combina un codificador visual con un modelo de lenguaje y una cabeza que genera acciones continuas de control, siguiendo el articulo arXiv:2506.01844. La ficha del autor no detalla la configuracion interna (capas, dimension oculta, tipo exacto de fusion multimodal), por lo que esa informacion se considera no disponible en la informacion proporcionada.

El ajuste fino se realizo con LeRobot sobre el dataset `SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristrender`, que contiene 50 episodios y 11.880 frames grabados a 30 FPS. El entrenamiento duro 20.000 pasos con batch 32, AdamW, learning rate 1e-4 y semilla 1000, partiendo de `lerobot/smolvla_base`. No se indica si hubo etapas adicionales de RLHF, DPO o refuerzo; en una politica de imitacion supervisada como esta, el dataset de demostraciones es la fuente principal de supervision. El prefijo `b32` y la referencia a `3cam_wristrender` en el nombre del repositorio sugieren una configuracion de tres camaras con renderizado de muñeca, aunque el autor no lo explica explicitamente.

## Capacidades

- Imitacion de una tarea concreta de manipulacion: levantar una taza azul y colocarla sobre un posavasos de madera gris.
- Control continuo de un brazo robotico con 14 dimensiones de accion a partir de un estado de 6 dimensiones y tres vistas de camara.
- Procesamiento multimodal: tres imagenes RGB de 256x256 (camara alta y dos camaras de muñeca) mas la observacion del estado del robot.
- Ejecucion en bucle cerrado sobre robot real mediante `lerobot-rollout`, con `--strategy.type=base`.
- No se documentan tool calling, function calling, razonamiento multi-paso, modo de pensamiento ni capacidades de audio.
- Capacidad multilingue: no disponible (el texto de la tarea se usa como condicion, pero no se especifican idiomas ni su cobertura).

## Casos de uso

- Automatizacion de pick-and-place de almacen: el modelo puede recoger la taza y depositarla en el posavasos, tarea repetitiva donde la politica aprende la trayectoria a partir de 50 demostraciones; es adecuado porque la variabilidad de objetos y posiciones es limitada.
- Prototipado rapido de politicas VLA: sirve como plantilla para ajustar `lerobot/smolvla_base` a una tarea nueva con un dataset de decenas de episodios y 20.000 pasos, lo que reduce el coste frente a entrenar desde cero.
- Investigacion en aprendizaje por imitacion: permite reproducir un experimento completo (grabacion, entrenamiento, rollout) con codigo abierto y un solo modelo de 450 millones de parametros, util para comparar hiperparametros o preprocesado de camaras.
- Integracion en robots de bajo coste: al estar disenado para hardware de consumo y ocupar 0,9 GB en safetensors, puede ejecutarse en estaciones equipadas con GPU de gama media.
- Recogida de datos para mejora iterativa: la politica base puede ejecutar la tarea mientras se registran episodios nuevos que amplien el dataset y se vuelvan a entrenar para mejorar cobertura de posiciones.
- Demostraciones y validacion de laboratorio: util para comprobar que un setup de brazo con tres camaras y calibracion correcta genera acciones validas antes de escalar a tareas mas complejas.
- Fabricacion ligera con alimentacion de piezas: tareas de colocar una pieza sobre una base son un caso comun; el modelo puede servir como punto de partida con reentrenamiento sobre nuevas piezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay resultados de evaluacion en robot real: "No evaluation results have been provided for this policy yet." Tampoco se proporcionan metricas de exito, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,9 GB en safetensors, con 450.046.176 parametros. En precision completa (fp32) el peso seria de aproximadamente 1,8 GB; en fp16/bf16, unos 0,9 GB. No se documenta el uso exacto de memoria en ejecucion con tres imagenes de 256x256.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 4-6 GB de VRAM deberia poder cargar los pesos; el autor afirma que el diseno de SmolVLA permite despliegue en hardware de consumo, pero no enumera modelos concretos.
- Cabe en GPU de consumo: si, segun la afirmacion general de SmolVLA sobre hardware de consumo; el autor no confirma modelos especificos como RTX 4090, RTX 3060 o similares.
- Opciones de despliegue: LeRobot (`lerobot-rollout` y `lerobot-train`), con integracion en entornos locales. No se documenta vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLM y no se mencionan para esta politica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32 | 450.046.176 | 3 imagenes 256x256 + estado (6,) | apache-2.0 | Hugging Face, LeRobot |
| lerobot/smolvla_base | no disponible (mismo backbone, ~450 M) | no disponible | apache-2.0 (base del ajuste) | Hugging Face, LeRobot |
| Pi0 (referencia general VLA) | no disponible | no disponible | no disponible | no disponible |
| Otros VLA compactos comparables | no disponible | no disponible | no disponible | no disponible |

La unica comparativa solida que se puede establecer con los datos proporcionados es frente al modelo base `lerobot/smolvla_base`, del que este repositorio es un ajuste fino: el base es generico y este esta especializado en la tarea "place empty cup" con tres camaras. No se dispone de datos de rendimiento ni de otros modelos VLA concretos en la informacion consultada.

## Limitaciones y advertencias

- Sin evaluacion: no hay tasa de exito publicada en robot real ni en simulacion, por lo que no se puede garantizar el rendimiento desplegado.
- Especializacion estrecha: la politica esta entrenada para un objeto concreto (taza azul de base redondeada) y un destino concreto (posavasos de madera gris); fuera de ese dominio se espera que falle.
- Dependencia del hardware: las acciones estan condicionadas por la morfologia, calibracion y camaras del robot usado para grabar el dataset; cambios de brazo, de posicion de camaras o de iluminacion pueden degradar el comportamiento.
- Tamano de datos limitado: 50 episodios y 11.880 frames son una base pequena, con poca diversidad de posiciones, objetos y distractores.
- Riesgo de alucinacion: en una politica de imitacion no aplica igual que en un LLM, pero existe el riesgo de generalizar mal en posiciones no vistas y de ejecutar movimientos no seguros; conviene limitar el espacio de trabajo y anadir paradas de emergencia.
- Sesgos: no documentados por el autor; al estar entrenado sobre renderizado/simulacion y capturas de laboratorio, puede no transferir bien a escenas reales con cambios de color, textura o iluminacion.
- Licencia: apache-2.0 permite uso comercial y modificacion, con obligaciones de mantener avisos de copyright y licencia; no se indica restriccion adicional.
- Idiomas: no disponible; el texto de la tarea se usa como condicion en ingles.
- Sin cuantizaciones publicadas ni formatos alternativos: solo safetensors.
- Repositorio sin adopcion: 0 descargas y 0 likes en la consulta, lo que implica ausencia de validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristrender
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristrender
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
