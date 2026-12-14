# simxrtech/flux-3-action-droid-molmospaces-pick-place-200

## Resumen

Sim XR · FLUX 3 Action DROID para picking y placing simulado es una política de robot aprendida (fine-tune) del modelo base black-forest-labs/flux-3-action-droid, desarrollada por simxrtech como entrada para la competición RC10 de Sim XR. El modelo resuelve el problema de generar acciones de robot a partir de una instrucción en lenguaje natural, dos vistas de cámara externas, una vista de muñeca y el estado del robot, en el entorno simulado MolmoSpaces.

Se entrenó durante 20.000 pasos sobre 200 demostraciones exitosas del planificador, compuestas por 142 picks y 58 secuencias pick-and-place. La exportación utiliza un único paso de denoising, cuantización FP8R y 32 objetivos de acción de 8 dimensiones a 15 Hz, lo que reduce el coste de inferencia y permite ejecutar prefijos más cortos antes de volver a observar la escena.

Su relevancia radica en que es un ejemplo reciente de política robótica basada en un modelo generativo de gran tamaño (repo de 7,1 GB) aplicada a manipulación pick-and-place en simulación, con licencia FLUX Kommunity v1.0 y resultados publicados en un tablero de competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de robot basada en FLUX 3 Action (modelo generativo de difusión/flow con encoder de vídeo y texto); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8R (en la exportación); otros no disponibles |
| Idiomas soportados | no disponible (las instrucciones se aportan en lenguaje natural, pero no se especifican idiomas) |
| Licencia | flux-kommunity-license (FLUX Kommunity License v1.0) |
| Formato de pesos | safetensors (repo de 7,1 GB, con manifest.json y configuración) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del DROID policy de Black Forest Labs (black-forest-labs/flux-3-action-droid), que a su vez se apoya en la familia FLUX 3 Action. La política consume una instrucción en lenguaje natural, dos vistas de cámara externas, una vista de cámara de muñeca y el estado del robot, y produce acciones de robot. La exportación emplea un único paso de denoising y 32 objetivos de acción de 8 dimensiones a 15 Hz, con cuantización FP8R; el controlador puede ejecutar un prefijo más corto de la acción antes de volver a observar la escena.

El entrenamiento consistió en 20.000 pasos sobre 200 demostraciones exitosas del planificador en MolmoSpaces (142 picks y 58 secuencias pick-and-place). No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Existe un experimento separado de fine-tuning con una taza roja que usó demostraciones adicionales, pero esos pesos experimentales no forman parte de esta exportación. El código de carga requiere el código de FLUX Action y las dependencias del encoder, además del VAE de vídeo y el encoder de texto de FLUX 3 Action Base, que deben adquirirse por separado para inferencia offline.

## Capacidades

- Generación de acciones de robot para manipulación pick-and-place a partir de instrucciones en lenguaje natural.
- Condicionamiento multimodal: instrucción textual, dos vistas de cámara externas, vista de cámara de muñeca y estado del robot.
- Ejecución de trayectorias de acción a 15 Hz con 32 objetivos de 8 dimensiones.
- Control con reobservación: el controlador puede ejecutar un prefijo más corto antes de volver a observar la escena.
- Inferencia con un único paso de denoising y cuantización FP8R.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento (thinking).

## Casos de uso

- Manipulación pick-and-place en simulación: el modelo genera acciones de agarre y colocación a partir de instrucciones y observaciones de cámara en MolmoSpaces, adecuado para evaluar políticas antes de transferir a hardware.
- Investigación en robot learning: sirve como punto de partida para fine-tuning con demostraciones propias, dado que el autor documenta el proceso de entrenamiento sobre 200 demostraciones y 20.000 pasos.
- Benchmarking de políticas robóticas: permite reproducir la evaluación en el tablero público de simulación de la competición RC10 de Sim XR y comparar con otras entradas.
- Generación de datos sintéticos de manipulación: al ejecutarse en simulación a 15 Hz con reobservación, puede usarse para rodar episodios y recopilar trayectorias.
- Prototipado de controladores híbridos: el autor combinó esta política con controladores Python basados en cámara en un sistema híbrido, lo que sirve de referencia para diseñar arquitecturas de enrutamiento por tarea.
- Evaluación de cuantización FP8R en políticas generativas: el checkpoint exportado con un paso de denoising y FP8R permite estudiar el impacto de la compresión en el rendimiento de la política.
- Docencia y divulgación en IA física: el repositorio incluye código de controlador y un vídeo del experimento, útil para explicar el flujo completo de entrenamiento y despliegue en simulación.

## Benchmarks y rendimiento

| Modelo / sistema | Puntuación en el tablero público de simulación | Notas |
|---|---|---|
| Mejor ejecución FLUX independiente | 58,27 % | Ejecución standalone de FLUX en competition.sim_stage_2_v5 |
| Sistema híbrido completo | 86,79 % | Incluye enrutamiento de algunas tareas a controladores Python basados en cámara |
| Este checkpoint (fine-tune Sim XR) | no disponible | No se publica puntuación propia en la información disponible |

Las puntuaciones incluyen crédito parcial. El checkpoint no se validó en hardware. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 7,1 GB en safetensors con cuantización FP8R, por lo que el peso de los pesos ronda esa cifra y la VRAM total depende de los encoders de vídeo y texto de FLUX 3 Action Base, que deben cargarse aparte.
- GPU recomendadas: no disponible; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: código de FLUX Action (github.com/black-forest-labs/flux-action) con dependencias de encoder; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se conoce la frecuencia de acción de 15 Hz y el uso de un único paso de denoising, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| simxrtech/flux-3-action-droid-molmospaces-pick-place-200 | Fine-tune de política robótica | no disponible | no disponible | no disponible (sistema híbrido: 86,79 %; FLUX standalone: 58,27 %) | flux-kommunity-license | Hugging Face |
| black-forest-labs/flux-3-action-droid | Política robótica base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| black-forest-labs/flux-3-action-base | Modelo base con VAE de vídeo y encoder de texto | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (por ejemplo, otras políticas robóticas de manipulación); se indica "no disponible".

## Limitaciones y advertencias

- No validado en hardware: el autor indica explícitamente que el checkpoint no se ha probado en robots físicos.
- Entrenado en simulación (MolmoSpaces) con solo 200 demostraciones; la generalización fuera de esa distribución no está demostrada.
- La puntuación de 86,79 % corresponde al sistema híbrido completo con controladores Python basados en cámara, no a esta política por sí sola; la mejor ejecución FLUX independiente obtuvo 58,27 %.
- Las puntuaciones incluyen crédito parcial, lo que dificulta la comparación directa con métricas de éxito binarias.
- Los pesos del experimento de fine-tuning con taza roja no forman parte de esta exportación.
- Requiere descargar por separado el VAE de vídeo y el encoder de texto de FLUX 3 Action Base para inferencia offline.
- Licencia FLUX Kommunity v1.0: es necesario revisar LICENSE.md y NOTICE para conocer las restricciones de uso comercial y las obligaciones de atribución y modificación.
- Black Forest Labs Inc. no ha respaldado ni validado este fine-tune; los derechos del modelo se conceden directamente bajo la licencia FLUX Kommunity.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma o contexto.
- El estado de entrenamiento del optimizador, las demostraciones y la capa de enrutamiento Python no están incluidos en el repositorio; solo se exportan pesos y configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simxrtech/flux-3-action-droid-molmospaces-pick-place-200
- Modelo base DROID: https://huggingface.co/black-forest-labs/flux-3-action-droid
- FLUX 3 Action Base (VAE de vídeo y encoder de texto): https://huggingface.co/black-forest-labs/flux-3-action-base/tree/62878e2925e59b7a89ec14463ce89932624c490d
- Código de FLUX Action: https://github.com/black-forest-labs/flux-action/tree/aea7863fbbbda1e282fa7bde2054e290bf09b3f8
- Código del controlador y write-up: https://github.com/filmxr/simxr-physical-ai-competition-2026
- Vídeo del experimento: https://youtu.be/qfldn28fgSk
- Entrada en la competición RC10: https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=676bbeae44b93346
- Mejor ejecución FLUX independiente: https://competition.phail.ai/replay?board=competition.sim_stage_2_v5&submission=3678d33678561
