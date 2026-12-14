# paulpacaud/RoboProgress-Qwen3VL-4B-lerobot

## Resumen

RoboProgress-Qwen3VL-4B-lerobot es un checkpoint en formato LeRobot del modelo de recompensa RoboProgress-Qwen3VL-4B, desarrollado por Paul Pacaud (proyecto WILLOW, ENS/CNRS/Inria) a partir del modelo vision-language Qwen/Qwen3-VL-4B-Instruct. El modelo estima el progreso de una tarea robotica a partir de observaciones visuales, lo que permite puntuar trayectorias y episodios sin necesidad de un clasificador especifico por tarea. Esta version concreta empaqueta los pesos para su uso directo con la libreria `lerobot` y la herramienta `lerobot-score`.

El problema que resuelve es el de la evaluacion y el filtrado automatico de datos en aprendizaje por imitacion: en lugar de definir reward functions a mano para cada entorno, el modelo actua como reward model zero-shot que asigna una puntuacion de progreso a cada frame. Esto es relevante para seleccionar episodios de alta calidad, filtrar demostraciones ruidosas y comparar politicas en benchmarks como LIBERO sin entrenamiento adicional.

Tecnicamente es un transformer denso de aproximadamente 4.450 millones de parametros con capacidades de vision y lenguaje, derivado de Qwen3-VL-4B-Instruct y ajustado para la tarea de estimacion de progreso. El repositorio ocupa 8,9 GB en safetensors y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (derivado de Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.451.454.223 (aprox. 4,45 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no documenta variantes GGUF/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer denso con encoder visual y decoder de lenguaje, y se ha ajustado como reward model para estimar el progreso de tareas roboticas a partir de imagenes de observacion. La salida es una puntuacion de progreso por frame o episodio, consumida por `lerobot-score` para evaluar trayectorias en entornos como LIBERO.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La informacion disponible indica que el modelo esta disenado para funcionar en modo zero-shot sobre tareas no vistas, lo que sugiere un entrenamiento orientado a generalizacion entre entornos y tareas. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Estimacion de progreso de tareas roboticas a partir de imagenes (reward model visual).
- Evaluacion zero-shot de episodios en entornos no vistos durante el entrenamiento.
- Puntuacion por frame para filtrado y ranking de trayectorias.
- Integracion nativa con `lerobot` mediante la clase `RoboProgressRewardModel`.
- Uso con `lerobot-score` para evaluar datasets como `lerobot/libero_10_image`.
- Capacidades vision-language heredadas de Qwen3-VL-4B-Instruct (comprension de imagen y texto), aunque el ajuste esta orientado a la tarea de progreso.
- Soporte de ejecucion en GPU mediante el parametro `--device=cuda`.

## Casos de uso

- Evaluacion de politicas en LIBERO: usar `lerobot-score` con `--reward_model.path=paulpacaud/RoboProgress-Qwen3VL-4B-lerobot` para obtener puntuaciones de progreso sobre el dataset `lerobot/libero_10_image` y comparar politicas sin definir rewards a mano.
- Filtrado de datasets de imitacion: puntuar cada episodio y descartar demostraciones con progreso bajo o erratico antes de entrenar una politica.
- Ranking de rollouts en tiempo de inferencia: puntuar trayectorias generadas por varias politicas y seleccionar la de mayor progreso estimado.
- Aprendizaje por refuerzo con reward model: emplear la puntuacion de progreso como senal de recompensa densa en entornos donde no existe reward function explicita.
- Deteccion de episodios fallidos: identificar automaticamente demostraciones que no completan la tarea para limpiar datasets de teleoperacion.
- Investigacion en generalizacion zero-shot: evaluar hasta que punto un reward model entrenado en unas tareas transfiere a otras dentro de un mismo benchmark.
- Analisis de calidad de datos en pipelines de robotica: integrar el modelo en un paso de validacion por lotes (`--batch_size=8`) antes de publicar un dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 9-10 GB solo para pesos, mas memoria para activaciones y encoder visual; se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: A100, H100, L40S para evaluacion por lotes; RTX 4090 (24 GB) para uso en precision completa con lotes moderados.
- GPU de consumo: cabe en RTX 4090 y en GPUs con 16 GB o mas; en GPUs de 12 GB seria necesario cuantizar, aunque no se documentan variantes cuantizadas.
- Opciones de despliegue: `lerobot` (clase `RoboProgressRewardModel`), `lerobot-score` CLI. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la CLI permite ajustar `--batch_size` (ejemplo con 8) y `--device=cuda`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboProgress-Qwen3VL-4B-lerobot | 4,45 B | no disponible | Reward model de progreso robotico | Apache 2.0 | Hugging Face (formato LeRobot) |
| RoboProgress-Qwen3VL-4B (original) | 4,45 B | no disponible | Reward model de progreso robotico | Apache 2.0 | Hugging Face (checkpoint original) |
| Qwen/Qwen3-VL-4B-Instruct | 4 B aprox. | no disponible | Vision-language general | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en estimacion de progreso: no es un modelo de proposito general y su uso fuera de esa tarea no esta validado.
- Riesgo de alucinacion y de puntuaciones poco fiables en entornos visualmente muy distintos a los del entrenamiento; el rendimiento zero-shot puede degradarse.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta auditar comportamientos indeseados.
- No se especifican los idiomas soportados ni la longitud de contexto; conviene no asumir capacidades multilingues o de contexto largo.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3-VL-4B-Instruct puede tener condiciones adicionales; conviene revisar la licencia del modelo base antes de un uso comercial.
- Version especifica para `lerobot`: requiere la libreria y la API `RoboProgressRewardModel`; no es un checkpoint generico listo para otros frameworks sin conversion.
- Sin variantes cuantizadas documentadas, el despliegue en hardware limitado puede requerir conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulpacaud/RoboProgress-Qwen3VL-4B-lerobot
- Checkpoint original: https://huggingface.co/paulpacaud/RoboProgress-Qwen3VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Pagina del proyecto: https://www.di.ens.fr/willow/research/roboprogress/
- Codigo original: https://github.com/paulpacaud/roboprogress
