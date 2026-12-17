# simxrtech/flux-3-action-droid-molmospaces-pick-place-200

## Resumen

`simxrtech/flux-3-action-droid-molmospaces-pick-place-200` es un checkpoint de política robótica (visión-lenguaje-acción) publicado por Sim XR, obtenido al afinar durante 20.000 pasos de entrenamiento la política DROID de Black Forest Labs (`black-forest-labs/flux-3-action-droid`) sobre 200 demostraciones exitosas generadas por un planificador en el simulador MolmoSpaces (142 recogidas y 58 secuencias de recoger y colocar). El modelo consume una instrucción en lenguaje natural, vistas de cámara de muñeca y dos cámaras externas, y el estado del robot, y produce objetivos de acción de 8 dimensiones a 15 Hz.

Es relevante porque forma parte de la entrada de Sim XR en la competición Physical AI 2026 (tablero `competition.sim_stage_2_v5`) y porque demuestra un flujo completo de ajuste fino de una política de acción basada en un modelo generativo de vídeo (FLUX 3 Action) en un simulador, con exportación cuantizada en FP8R y un único paso de denoising. El repositorio ocupa 7,1 GB y se distribuye en formato safetensors bajo la licencia comunitaria de FLUX (FLUX Kommunity License v1.0), no bajo una licencia permisiva de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de acción derivada de FLUX 3 Action (modelo generativo de vídeo/acción); detalles internos de bloques no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica en el sentido de ventana de texto; la política recibe instrucción, vistas de cámara y estado del robot) |
| Tipos de cuantización | FP8R (cuantización usada en la configuración exportada) |
| Idiomas soportados | No disponible (la instrucción es en lenguaje natural, pero no se declaran idiomas soportados) |
| Licencia | FLUX Kommunity License v1.0 (`license: other`, `license_name: flux-kommunity-license`) |
| Formato de pesos | safetensors (repo de 7,1 GB) |
| Pasos de denoising | 1 |
| Objetivos de acción | 32 objetivos de 8 dimensiones a 15 Hz |
| Modelo base | `black-forest-labs/flux-3-action-droid` |
| Pipeline | `robotics` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de la política DROID de Black Forest Labs, que a su vez se apoya en la familia FLUX 3 Action. La política toma como entrada una instrucción en lenguaje, tres vistas de cámara (muñeca y dos externas) y el estado del robot, y genera una secuencia de 32 objetivos de acción de 8 dimensiones a 15 Hz mediante un único paso de denoising, lo que reduce el coste de inferencia frente a políticas de difusión con múltiples pasos. La configuración exportada aplica cuantización FP8R y el controlador puede ejecutar solo un prefijo más corto de la secuencia antes de volver a observar la escena.

El entrenamiento consistió en 20.000 pasos sobre 200 demostraciones exitosas de un planificador en MolmoSpaces: 142 recogidas y 58 secuencias de recoger y colocar. No se detalla el número de tokens, la composición completa del dataset ni si hubo RLHF o DPO. El autor indica explícitamente que no se validó el checkpoint en hardware real y que el experimento separado de ajuste fino con una taza roja usó demostraciones adicionales cuyos pesos no forman parte de esta exportación. El repositorio contiene únicamente pesos y configuración; el estado del optimizador, las demostraciones y la capa de enrutado en Python se distribuyen por separado.

## Capacidades

- Generación de secuencias de acción robótica a partir de instrucciones en lenguaje natural, vistas de cámara y estado del robot.
- Control de manipulación del tipo recoger y colocar en el simulador MolmoSpaces.
- Ejecución de prefijos de acción más cortos que la secuencia completa, con reobservación de la escena entre ejecuciones.
- Inferencia en un solo paso de denoising con cuantización FP8R.
- Integración con el código de FLUX Action y sus dependencias de encoder (VAE de vídeo y encoder de texto de FLUX 3 Action Base).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni multilingüismo más allá del uso de instrucciones en lenguaje natural.

## Casos de uso

- Investigación en aprendizaje robótico en simulación: usar el checkpoint como política base para reproducir el flujo de ajuste fino sobre demostraciones de un planificador en MolmoSpaces y comparar variantes de cuantización o pasos de denoising.
- Evaluación en tableros de competición: desplegar la política en el entorno `competition.sim_stage_2_v5` para medir su puntuación en tareas de recogida y colocación con crédito parcial.
- Generación de datos sintéticos de manipulación: ejecutar la política en el simulador para producir trayectorias etiquetadas que alimenten otros entrenamientos o validaciones.
- Prototipado de controladores híbridos: combinar esta política con controladores en Python basados en cámara para tareas concretas, como hizo el sistema híbrido completo que alcanzó el 86,79 % en el tablero público.
- Estudio de cuantización FP8R en políticas de acción: comparar la degradación de rendimiento frente a pesos en mayor precisión en un caso de manipulación concreto.
- Benchmarking de políticas visión-lenguaje-acción: emplear el checkpoint como referencia de un ajuste fino con 200 demostraciones y 20.000 pasos para comparar con otras políticas DROID ajustadas.

## Benchmarks y rendimiento

| Sistema | Puntuación en el tablero público de simulación | Notas |
|---|---|---|
| Mejor ejecución autónoma de FLUX | 58,27 % | Política FLUX ejecutada de forma independiente |
| Sistema híbrido completo | 86,79 % | Enruta algunas tareas a controladores en Python basados en cámara; no es solo este checkpoint |
| Validación en hardware | No realizada | El autor indica que no se validó el checkpoint en hardware |

Las puntuaciones incluyen crédito parcial. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de robótica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 7,1 GB en safetensors con cuantización FP8R, por lo que el peso de los parámetros ronda esa cifra y la VRAM total dependerá además del VAE de vídeo y del encoder de texto de FLUX 3 Action Base, que se adquieren por separado.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio y la necesidad de cargar VAE de vídeo y encoder de texto sugieren que no cabe en GPU de gama baja, pero no hay datos oficiales.
- Opciones de despliegue: código de FLUX Action (`github.com/black-forest-labs/flux-action`, commit `aea7863fbbbda1e282fa7bde2054e290bf09b3f8`) con sus dependencias de encoder; inferencia offline tras descargar localmente el repositorio y los componentes de FLUX 3 Action Base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuración usa un único paso de denoising y objetivos a 15 Hz, lo que fija la frecuencia de control nominal, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `simxrtech/flux-3-action-droid-molmospaces-pick-place-200` | No disponible | No aplica (política de acción) | 58,27 % autónomo; 86,79 % híbrido en el tablero público | FLUX Kommunity License v1.0 | Hugging Face, 26 descargas |
| `black-forest-labs/flux-3-action-droid` (modelo base) | No disponible | No aplica | No disponible | FLUX Kommunity License v1.0 | Hugging Face |
| `black-forest-labs/flux-3-action-base` (componentes VAE y encoder) | No disponible | No aplica | No disponible | FLUX Kommunity License v1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (políticas DROID ajustadas en MolmoSpaces) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no se ha validado en hardware real; su rendimiento solo está medido en simulación.
- La puntuación de 86,79 % corresponde al sistema híbrido completo con controladores en Python basados en cámara, no a esta política por sí sola; la mejor ejecución autónoma de FLUX obtuvo 58,27 %.
- Las puntuaciones del tablero incluyen crédito parcial, por lo que no son directamente comparables con métricas de éxito estricto.
- El entrenamiento se hizo con solo 200 demostraciones de un planificador en MolmoSpaces; el riesgo de sobreajuste al simulador y a las condiciones de esas demostraciones es alto.
- No se declaran idiomas soportados ni sesgos conocidos; al ser una política robótica, el riesgo de alucinación se manifiesta como acciones incorrectas o inseguras más que como texto inventado.
- La licencia FLUX Kommunity License v1.0 no es una licencia de código abierto permisiva; es necesario revisar `LICENSE.md` y `NOTICE` antes de cualquier uso comercial.
- Black Forest Labs no ha respaldado ni validado este ajuste fino; los derechos sobre el modelo se conceden bajo la licencia comunitaria de FLUX.
- El repositorio no incluye el estado del optimizador, las demostraciones ni la capa de enrutado en Python, por lo que no es posible reproducir el sistema híbrido completo solo con este export.
- Es necesario descargar por separado el VAE de vídeo y el encoder de texto de FLUX 3 Action Base para la inferencia offline, y verificar los archivos contra `manifest.json`.
- Los pesos del experimento de ajuste fino con la taza roja no forman parte de esta exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simxrtech/flux-3-action-droid-molmospaces-pick-place-200
- Página interactiva del proyecto: https://simxrtech-physical-ai-competition-2026.static.hf.space/index.html
- Space de la competición: https://huggingface.co/spaces/simxrtech/physical-ai-competition-2026
- Entrada en la competición (replay): https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=676bbeae44b93346
- Mejor ejecución autónoma de FLUX (replay): https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=3678d33678561
- Modelo base DROID: https://huggingface.co/black-forest-labs/flux-3-action-droid
- FLUX 3 Action Base (VAE de vídeo y encoder de texto): https://huggingface.co/black-forest-labs/flux-3-action-base/tree/62878e2925e59b7a89ec14463ce89932624c490d
- Código de FLUX Action: https://github.com/black-forest-labs/flux-action/tree/aea7863fbbbda1e282fa7bde2054e290bf09b3f8
- Código del controlador y memoria del proyecto: https://github.com/filmxr/simxr-physical-ai-competition-2026
- Vídeo del experimento: https://youtu.be/qfldn28fgSk
