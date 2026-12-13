# RoboWonsuhk/JM2D

## Resumen

JM2D (Joint Model-based Model-free Diffusion) es un método de planificación con restricciones para robótica presentado en CoRL 2025 por investigadores del Georgia Institute of Technology (Wonsuhk Jung, Utkarsh A. Mishra, Nadun Ranawaka Arachchige, Yongxin Chen, Danfei Xu y Shreyas Kousik). No se trata de un modelo de lenguaje, sino de un conjunto de checkpoints de políticas de difusión y planificadores basados en difusión para tareas de control robótico con restricciones de seguridad.

El repositorio de Hugging Face distribuye los pesos preentrenados que acompañan al artículo: cinco políticas de difusión entrenadas con robomimic sobre el entorno D4RL `maze2d-large-dense-v1` (PointMaze), cinco planificadores de estilo Diffuser entrenados sobre el dominio D3IL-Avoiding, el dataset convertido de D4RL en formato HDF5 y las demostraciones originales de D3IL Avoiding. El objetivo es permitir la reproducción de los experimentos del paper y servir de punto de partida para desplegar el método en robots propios.

La relevancia actual reside en su enfoque híbrido: combina un modelo dinámico aprendido (model-based) con una política libre de modelo (model-free) dentro de un mismo proceso de difusión, lo que permite generar trayectorias que respetan restricciones de seguridad sin renunciar a la calidad de las políticas puramente reactivas. El repositorio tiene 4,1 GB y licencia MIT, aunque las descargas y los likes registrados son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de difusión (diffusion policies) y planificadores de estilo Diffuser sobre procesos de decisión; método híbrido model-based / model-free |
| Parametros totales | No disponible (los checkpoints se distribuyen como ficheros `.pth` / `.pt`; no se declara el recuento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el horizonte de planificación se define por configuración, p. ej. H8/K20 en los experimentos D3IL) |
| Tipos de cuantizacion | No disponible (pesos en precisión completa de PyTorch; no se documentan variantes GGUF, AWQ ni similares) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`.pth` para PointMaze, `.pt` para D3IL); dataset en HDF5 y demostraciones en `.pkl` |

## Arquitectura y entrenamiento

JM2D plantea un proceso de difusión conjunto que integra un componente basado en modelo (una dinámica aprendida que predice la evolución del entorno) y un componente libre de modelo (una política que propone acciones directamente a partir de observaciones). La difusión se emplea como generador de trayectorias y el componente model-based actúa como regularizador que impone el cumplimiento de restricciones, de modo que las muestras finales respetan los límites de seguridad definidos por la tarea. Los checkpoints publicados incluyen políticas de difusión entrenadas con robomimic sobre `maze2d-large-dense-v1` y planificadores de estilo Diffuser sobre D3IL-Avoiding con configuración H8_K20_Dmodels.GaussianDiffusion y cinco semillas (0–4).

El entrenamiento se realizó sobre datos de demostración: el dataset D4RL `maze2d-large-dense-v1` (convertido a formato robomimic, 303 MB) para PointMaze y las 96 demostraciones `.pkl` del entorno D3IL Avoiding (2,6 MB) para la tarea de evitación de obstáculos. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO, algo esperable al no tratarse de un modelo generativo de lenguaje. La innovación técnica destacable es precisamente la formulación conjunta model-based / model-free dentro del mismo sampler de difusión, que permite imponer restricciones duras durante la generación en lugar de como post-procesado.

## Capacidades

- Generación de trayectorias de control robótico mediante difusión, condicionadas a observaciones del entorno.
- Planificación con restricciones de seguridad (evitación de obstáculos en D3IL-Avoiding, navegación en laberintos en PointMaze).
- Políticas de difusión entrenadas con robomimic para entornos tipo maze2d.
- Planificadores de estilo Diffuser para problemas de horizonte fijo (H8) con K=20 pasos de difusión.
- Integración de dinámica aprendida (model-based) con política reactiva (model-free) en un único proceso de muestreo.
- Reproducibilidad de los experimentos del paper mediante semillas publicadas (0–4) y sumas md5 verificables.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, multilingüismo ni visión: es un modelo específico de robótica.

## Casos de uso

- Reproducción de experimentos académicos: cargar los checkpoints de `pointmaze/` y `d3il/` con el código de la rama correspondiente (`public_robomimic`, `public_d3il`) para replicar las figuras y tablas del paper con las semillas publicadas.
- Navegación en laberintos 2D: usar las políticas de difusión de PointMaze para generar trayectorias en `maze2d-large-dense-v1`, útil como banco de pruebas de planificación antes de trasladar el método a un robot real.
- Evitación de obstáculos en manipulación: emplear los planificadores D3IL-Avoiding para generar trayectorias seguras en tareas de brazo robótico donde el espacio de estados incluye obstáculos que deben respetarse.
- Punto de partida para fine-tuning en robot propio: la rama `public_hardware` sirve de guía para adaptar JM2D a un hardware concreto, reutilizando la formulación de difusión conjunta y sustituyendo los datos de entrenamiento por demostraciones propias.
- Investigación en planificación con restricciones: comparar la formulación híbrida model-based / model-free frente a políticas puramente reactivas o planificadores puramente basados en modelo en entornos controlados.
- Docencia y divulgación: los checkpoints de dominio toy (incluidos en la rama `public_toy`) permiten demostrar el funcionamiento de la difusión aplicada a control sin necesidad de hardware robótico.
- Validación de pipelines de seguridad: usar el componente model-based como regularizador para verificar que las trayectorias generadas respetan límites de seguridad antes de ejecutarlas en un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 2 y 3 del paper (planificadores D3IL-Avoiding) y a la figura 4 (políticas PointMaze), pero no incluye los valores numéricos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints PointMaze pesan 524 MB cada uno y los D3IL 32 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo; el requisito real depende del tamaño del entorno y del horizonte de planificación, no del checkpoint.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB de VRAM es suficiente para ejecutar los checkpoints publicados; para entrenamiento desde cero se recomienda A100 o H100 por el coste de muestreo de difusión.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores para inferencia; el entrenamiento completo requiere más memoria y tiempo.
- Opciones de despliegue: el repositorio está pensado para ejecutarse con el código de la rama correspondiente de GitHub (`public_robomimic`, `public_d3il`, `public_toy`, `public_hardware`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de pasos de difusión (K=20 en los experimentos D3IL) y del coste del modelo dinámico.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JM2D | Difusión híbrida model-based / model-free para control | No disponible | No aplica | MIT | Hugging Face + GitHub |
| Diffuser (Janner et al.) | Planificador por difusión model-based | No disponible | No aplica | MIT (código original) | GitHub |
| Diffusion Policy (Chi et al.) | Política de difusión model-free | No disponible | No aplica | MIT | GitHub |
| D3IL (Jia et al.) | Benchmark de imitación con restricciones | No disponible | No aplica | MIT | GitHub |

La comparación cuantitativa con estas alternativas requeriría los resultados de las tablas del paper, que no se incluyen en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni generación de código; cualquier uso fuera del control robótico requiere adaptación.
- Los checkpoints son pickles de PyTorch y solo deben cargarse con el código de la rama correspondiente; cargarlos con otro código puede fallar o producir resultados incorrectos.
- El repositorio no documenta sesgos, pero al entrenarse con demostraciones humanas (D3IL) y datos D4RL, las políticas heredan las limitaciones de cobertura y las distribuciones de esos datasets.
- Riesgo de alucinación en el sentido de trayectorias no válidas: la difusión puede generar muestras que violen restricciones si el componente model-based no está bien calibrado; la validación en simulación antes de desplegar en hardware es imprescindible.
- La licencia MIT del repositorio no cubre automáticamente los datasets redistribuidos: D4RL se distribuye bajo CC BY 4.0 y D3IL bajo MIT, con obligaciones de atribución que deben respetarse.
- El repositorio tiene cero descargas y cero likes, y fue creado en octubre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan límites de contexto ni de idioma porque no aplican, pero tampoco se especifican los rangos de horizonte de planificación soportados más allá de la configuración H8/K20 de los experimentos.
- La rama `public_hardware` es solo una guía y no incluye checkpoint, por lo que el despliegue en un robot real exige entrenamiento propio.

## Enlaces

- Hugging Face: https://huggingface.co/RoboWonsuhk/JM2D
- Página del proyecto: https://jm2d-corl25.github.io/
- Artículo en arXiv: https://arxiv.org/abs/2509.08775
- Repositorio de código: https://github.com/goldenhazard/JM2D
- OpenReview (CoRL 2025): https://openreview.net/forum?id=E9t1ekt6W9
- D4RL: https://github.com/Farama-Foundation/D4RL
- D3IL: https://github.com/ALRhub/d3il
