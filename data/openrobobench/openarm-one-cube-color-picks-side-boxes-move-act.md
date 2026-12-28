# openrobobench/openarm-one-cube-color-picks-side-boxes-move-act

## Resumen

`openarm-one-cube-color-picks-side-boxes-move-act` es una política robótica de imitación entrenada con el algoritmo ACT (Action Chunking Transformer) de LeRobot sobre el simulador OpenArm v2. La publica `openrobobench` como modelo de referencia (baseline) para la misión pública M06 del benchmark OpenRoboBench, que evalúa la manipulación bimanual en simulación de la tarea `one_cube_color_picks_side_boxes_move`.

El modelo permite ejecutar la misión completa sin disponer de un robot físico, usando el kit de simulación distribuido por OpenRoboBench con Linux o Apple Silicon. Su función principal es servir de comprobación end-to-end de la infraestructura del participante (servidor de políticas LeRobot, conexión y juez de evaluación) antes de sustituirlo por una política propia. La puntuación oficial declarada es del 88 % (177/200 episodios, intervalo del 95 % entre 83 y 92 %).

Tiene 51.689.104 parámetros según los metadatos del Hub, un repositorio de unos 0,2 GB, licencia CC BY 4.0 y no dispone de metadatos de idioma (es un modelo de control continuo, no de generación de texto). Sesenta y cinco parámetros en una arquitectura ACT con backbone ResNet-18 y predicción de chunks de 100 acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone de visión ResNet-18 |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (usa una ventana de observación de historial fija en literatura ACT; no se detalla en la model card) |
| Tipos de cuantizacion | no disponible; pesos en safetensors en precisión de entrenamiento |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~0,2 GB) + safetensors de normalización de pre/postprocesador |
| Librería | LeRobot v0.7.0 (`lerobot`) |
| Pipeline | robotics |
| Entradas | 3 cámaras (`camera_wrist_left`, `camera_wrist_right`, `front`) + 16 posiciones articulares |
| Salidas | 16 objetivos articulares (acciones) |
| Longitud de chunk | 100 acciones por predicción (sin temporal ensembling) |
| Dataset de entrenamiento | `openrobobench/openarm-one-cube-color-picks-side-boxes-move` (100 demos, 25.758 frames a 30 fps) |

## Arquitectura y entrenamiento

El modelo implementa ACT, un transformer de chunking de acciones para imitación. El codificador visual es un ResNet-18 inicializado con pesos ImageNet de torchvision (BSD-3-Clause) y refit durante el entrenamiento; el backbone entrenado está incorporado en `model.safetensors`, por lo que `pretrained_backbone_weights` está vacío y no descarga nada adicional al cargar. La política consume tres vistas de cámara (muñeca izquierda, muñeca derecha y frontal) más un vector de 16 posiciones articulares, y emite 16 objetivos articulares en bloques de 100 acciones. Otras arquitecturas de referencia de ACT usan decodificación de chunk con transformer encoder-decoder y fusión de fusión de tokens visuales; la model card no detalla los hiperparámetros internos del transformer más allá del backbone y el chunk.

El entrenamiento usó 40.000 pasos, batch de 8 y AdamW con lr 1e-5, sobre 100 demostraciones de la misión grabadas en simulación (25.758 frames a 30 fps). No se documenta RLHF/DPO ni ajuste por refuerzo (no aplica a un modelo de imitación de control). La evaluación oficial usa chunks completos de 100 acciones sin temporal ensembling. Como opción de suavizado, la model card indica activar temporal ensembling fijando `temporal_ensemble_coeff` = 0,05 y `n_action_steps` = 1 en `config.json`; en ese modo se predice en cada paso, se recomienda GPU y algunas misiones de precisión pueden perder éxito.

## Capacidades

- Control de manipulación bimanual simulada en OpenArm v2 (16 grados de libertad articulares en entrada y salida).
- Política de imitación de tipo clone-based: reproduce la tarea `one_cube_color_picks_side_boxes_move` (recoger y mover un cubo de color/sidestones de cajas laterales en un escenario M06) sobre un espacio de 16 objetivos articulares.
- Consumo de tres cámaras simultáneas (muñeca izquierda, muñeca derecha y vista frontal) junto a un vector de articulaciones.
- Predicción en chunks de 100 acciones, con opción de temporal ensembling para movimiento más suave.
- Compatible con el servidor de políticas de LeRobot (`lerobot-policy-server --config_path=server.yaml --model.repo_or_path=<carpeta>`).
- Ejecutable en simulación sin robot físico mediante el kit `openarm_v2_sim.one_cube_color_picks_side_boxes_move` en Linux o Mac con Apple Silicon.
- No dispone de generación de texto, razonamiento verbal, tool calling, vision-language, audio ni capacidades multilingües.

## Casos de uso

- Validación de la infraestructura de envío a OpenRoboBench: servir este baseline con `lerobot-policy-server` y `server.yaml` descargado de la página de envío para verificar que el servidor, la conexión y el juez de evaluación oficial responden antes de entrenar y subir una política propia.
- Práctica y benchmarking en simulación sin hardware: ejecutar `run_public_seeds.py --policy openrobobench/openarm-one-cube-color-picks-side-boxes-move-act --episodes 10 --video out/` sobre el kit de simulación en un portátil Linux o Mac para obtener métricas replicables de la misión M06 y grabar vídeo de las ejecuciones.
- Línea base cuantitativa para experimentos de investigación: comparar el éxito del 88 % (177/200) y el rango de confianza 83–92 % frente a nuevas variantes de ACT, redes de difusión o políticas basadas en transformers visuales.
- Ajuste fino sobre el dataset público `openrobobench/openarm-one-cube-color-picks-side-boxes-move`: usar los pesos como inicialización para demos adicionales o de mayor diversidad y medir ganancias incrementales con el mismo protocolo de evaluación de 100 acciones.
- Estudio de temporal ensembling: comparar la ejecución por chunks completos (configuración de la tabla de clasificación) con `temporal_ensemble_coeff` 0,05 y `n_action_steps` 1 para medir el efecto en suavidad, latencia y tasa de éxito en tareas de precisión.
- Docencia y formación en robótica de imitación: emplear configuraciones, safetensors de normalizadores y el script de evaluación como referencia reproducible de cómo se ensambla una política ACT completa para manipulación bimanual.
- Generación de datos y currículos de aprendizaje: usar las trayectorias desplegadas en simulación como fuente de demostraciones etiquetadas para métodos de imitation learning o como detección de casos límite (por ejemplo, episodios fallidos) que informen sobre fallos del escenario M06.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| OpenRoboBench Mission M06 (evaluacion oficial, semillas ocultas) | Tasa de exito | 88 % (177/200 episodios) |
| Intervalo de confianza 95 % | Tasa de exito | 83–92 % |
| Configuracion evaluada | Política | Chunks de 100 acciones, sin temporal ensembling |

No se han publicado resultados de benchmarks adicionales en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes; son métricas no aplicables a una política de control robótico).

## Requisitos de hardware

- Tamaño del repositorio ~0,2 GB; el checkpoint `model.safetensors` ocupa la mayor parte. La carga en memoria es cómoda en cualquier equipo moderno.
- VRAM: no disponible de forma explícita en la model card. Por los 51,7 M de parámetros y la visión ResNet-18 más el transformer ACT, cabría esperar muy pocos GB en inferencia en FP32; debe verificarse en el equipo destino.
- GPU recomendadas: no disponibles. La model card solo indica que la instalación con `UV_TORCH_BACKEND=auto` instala PyTorch con CUDA si detecta driver NVIDIA y la compilación CPU en el resto.
- Si cabe en GPU de consumo: no se indica explícitamente; la opción CPU está soportada para la simulación, y se recomienda GPU únicamente si se activa temporal ensembling (`n_action_steps` = 1), porque entonces se predice en cada paso.
- Despliegue: servidor de políticas de LeRobot v0.7.0 mediante `lerobot-policy-server --config_path=server.yaml --model.repo_or_path=<ruta>`; el flujo de práctica usa un entorno `uv` con Python 3.12 y el script `run_public_seeds.py` del kit.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openarm-one-cube-color-picks-side-boxes-move-act (este) | 51.689.104 | No aplica; chunk de 100 acciones, safetensors | 88 % (177/200) en Misión M06 | CC BY 4.0 | Hugging Face Hub (openrobobench) |
| Baselines OpenArm M06 alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras políticas ACT bimanuales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado alternativas comparables en la información disponible; la búsqueda web devolvió únicamente un hilo de foro sobre iCUE, sin relación con robótica ni con este modelo.

## Limitaciones y advertencias

- Modelo de un único escenario (`openarm_v2_sim.one_cube_color_picks_side_boxes_move`, misión M06): no generaliza a otras tareas ni a robots reales fuera del entorno OpenArm v2 simulado.
- No está ajustado para ganar la tabla de clasificación; es explícitamente un baseline para validar la infraestructura. Sustituirlo por una política propia en experimentos.
- Entrenado con solo 100 demostraciones en simulación (25.758 frames a 30 fps): la cobertura de estados y perturbaciones es reducida; la tasa de éxito del 88 % corresponde a semillas de evaluación oficiales y puede caer fuera de ese rango.
- La licencia CC BY 4.0 exige atribución: "OpenRoboBench baseline (openarm_m06_act)". LeRobot (Apache-2.0) no está incluido; el backbone partió de pesos ResNet-18 de torchvision (BSD-3-Clause).
- Possible pérdida de precisión si se activa temporal ensembling (`n_action_steps` = 1) en misiones de precisión, según la propia model card.
- Sin soporte de lenguaje natural ni de tool calling; no debe usarse como modelo de propósito general.
- No se documentan sesgos, alucinación ni aspectos de seguridad física en robot real; cualquier despliegue en hardware real requerirá evaluación adicional y límites de par/paradas de seguridad.
- La práctica pública requiere `uv` 0.8 o superior, Python 3.12 y, según el modo de instalación, un driver NVIDIA si se quiere compilación CUDA de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrobobench/openarm-one-cube-color-picks-side-boxes-move-act
- Dataset de entrenamiento: https://huggingface.co/datasets/openrobobench/openarm-one-cube-color-picks-side-boxes-move
- Misión M06 en OpenRoboBench: https://openrobobench.org/board/5
- Página de envío (para obtener `server.yaml`): https://openrobobench.org/submit
- Guía paso a paso: https://openrobobench.org/guide
- Kit de simulación (tarea pública): https://openrobobench.org/kits/openarm_v2_sim.one_cube_color_picks_side_boxes_move.tar.gz
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- OpenRoboBench: https://openrobobench.org
