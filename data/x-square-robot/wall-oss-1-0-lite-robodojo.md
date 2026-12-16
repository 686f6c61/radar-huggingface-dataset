# x-square-robot/wall-oss-1.0-lite-robodojo

## Resumen

WALL-OSS 1.0 Lite — RoboDojo es una política de visión-lenguaje-acción (VLA) de la familia WALL-OSS, desarrollada por X-Square-Robot y publicada en Hugging Face. Se trata de un modelo multimodal construido sobre Qwen3.5 (`Qwen3_5ForConditionalGeneration`) y ajustado con demostraciones del benchmark de simulación RoboDojo, orientado a robótica de manipulación con el robot de doble brazo `arx_x5`.

El modelo predice un chunk de acciones nativo de 32 pasos en el espacio de pose del efector final (poses EE más estados de pinza), refinado mediante un refiner residual de cuatro pasadas encadenadas. Además incorpora una memoria de fotogramas clave que relee una ventana deslizante de imágenes de la cámara de cabeza y decide cuáles retener, lo que habilita tareas de horizonte largo y dependientes de memoria en RoboDojo.

Su relevancia radica en que se publica como referencia reproducible para evaluar en el leaderboard de RoboDojo a través de XPolicyLab, con pesos en safetensors y código de servicio en el repositorio wall-x. El repositorio ocupa 48,9 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con refiner residual de 4 pasadas y memoria de fotogramas clave |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en F32, convertidos a bf16 en carga salvo capas de normalización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `normalizer_action.pth`, `normalizer_propri.pth` y `global_step.pth` |
| Libreria | wall-x |
| Pipeline | robotics |
| Tamano del repositorio | 48,9 GB |
| Embodiment soportado | `arx_x5` (doble brazo), acciones en espacio EE-pose |

## Arquitectura y entrenamiento

El modelo es una política VLA que combina un backbone de lenguaje multimodal Qwen3.5 con una cabeza de acción que emite chunks de 32 pasos de pose del efector final y estado de pinza. La salida se refina con un refiner residual que aplica cuatro pasadas encadenadas, y el sistema mantiene una memoria de fotogramas clave basada en una ventana deslizante de imágenes de la cámara de cabeza, con selección de qué fotogramas conservar. Esta combinación está pensada para tareas de RoboDojo de horizonte largo y dependientes de memoria.

El ajuste se realizó sobre demostraciones del benchmark RoboDojo en simulación. La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Los pesos se distribuyen en F32 y se convierten a bf16 en el momento de la carga, excepto las capas de normalización. El código de servicio reside en el repositorio wall-x, con operadores CUDA fusionados que se compilan en la instalación.

## Capacidades

- Predicción de acciones robóticas: genera chunks de 32 pasos de pose del efector final (EE poses) y estados de pinza para el robot `arx_x5`.
- Refinamiento iterativo de acciones mediante un refiner residual de cuatro pasadas encadenadas.
- Memoria de fotogramas clave: relee una ventana deslizante de imágenes de la cámara de cabeza y selecciona qué fotogramas retener.
- Percepción visual condicionada por lenguaje: al estar basado en Qwen3.5, procesa instrucciones en lenguaje natural junto con observaciones visuales.
- Ejecución en simulación por lotes: soporta peticiones con múltiples entornos (`num_envs`) con consistencia bf16 entre lotes y peticiones individuales.
- Integración con el ecosistema de evaluación XPolicyLab mediante el adaptador `WallX`.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas o generación de texto general; el modelo está especializado en acción robótica.

## Casos de uso

- Evaluación reproducible en RoboDojo: el modelo se publica específicamente para ejecutar el benchmark RoboDojo a través de XPolicyLab y comparar resultados en su leaderboard, con el adaptador `WallX` apuntando al directorio `checkpoint/`.
- Investigación en políticas VLA: sirve como referencia para estudiar el efecto de la memoria de fotogramas clave en tareas de horizonte largo y dependientes de memoria dentro de simulación.
- Manipulación con robot de doble brazo en simulación: genera chunks de 32 pasos de pose EE y pinza para el embodiment `arx_x5`, adecuado para tareas bimanuales en entornos simulados.
- Desarrollo de pipelines de evaluación por lotes: con unos 19 GB de VRAM por proceso de servidor y diez entornos en lote, permite paralelizar rollouts de evaluación en una sola GPU.
- Base para fine-tuning en robótica: al estar bajo Apache 2.0 y sobre Qwen3.5, puede servir como punto de partida para ajustar políticas en otros conjuntos de demostraciones simuladas.
- Integración en flujos de investigación con XPolicyLab: el adaptador `WallX` y el script `eval.sh` permiten lanzar evaluaciones de tareas concretas (por ejemplo `swap_blocks`) con configuración reproducible.
- Estudio de refinamiento residual de acciones: el refiner de cuatro pasadas encadenadas es un componente aislable para analizar su impacto en la precisión de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19 GB de memoria GPU por proceso de servidor con diez entornos en lote, según la model card.
- GPU recomendadas: no disponible de forma explícita; por el consumo de VRAM indicado, encaja en GPUs de 24 GB o superiores (por ejemplo RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) con el consumo indicado de ~19 GB, siempre que se respeten los diez entornos en lote.
- Opciones de despliegue: servidor propio de wall-x con el adaptador `WallX` de XPolicyLab; requiere compilar operadores CUDA fusionados (`MAX_JOBS=8 pip install --no-build-isolation -e wall-x`). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de despliegue: la model card indica instalar desde la rama `starrick/robodojo-serving` del repositorio de StarrickLiu hasta que se fusione la PR X-Square-Robot/wall-x#128, y fijar el commit `2a9f0c5b36cbd5a13924311d9fa282ac690516a2`.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de este modelo ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WALL-OSS 1.0 Lite — RoboDojo | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (x-square-robot) |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta acciones en espacio EE-pose para el embodiment `arx_x5`; las ejecuciones con acciones `joint` se rechazan.
- Entrenado para el benchmark de simulación RoboDojo; no está validado en robots reales.
- Las peticiones por lotes y de entorno único coinciden hasta la precisión de reducción de lote en bf16, de modo que `num_envs` cambia los rollouts individuales, no la política.
- No se documentan sesgos conocidos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está especializado en acción robótica en simulación y no en generación de texto general.
- El despliegue depende de una rama no fusionada del repositorio wall-x y de la compilación de operadores CUDA, lo que añade fricción de instalación y reproducibilidad.
- El repositorio ocupa 48,9 GB y los pesos se publican en F32, con conversión a bf16 en carga, lo que implica requisitos de almacenamiento y memoria superiores a los de un checkpoint ya cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/x-square-robot/wall-oss-1.0-lite-robodojo
- Repositorio wall-x: https://github.com/X-Square-Robot/wall-x
- Rama de servicio usada para los números publicados: https://github.com/StarrickLiu/wall-x (rama `starrick/robodojo-serving`, commit `2a9f0c5b36cbd5a13924311d9fa282ac690516a2`)
- Pull request de servicio: X-Square-Robot/wall-x#128
- Leaderboard de RoboDojo: https://robodojo-benchmark.com/LeaderBoard
- XPolicyLab: https://github.com/XPolicyLab/XPolicyLab
