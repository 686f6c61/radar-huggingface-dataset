# Songyao-Jin/less-fusion-pi05-robotwin-dense

## Resumen

Songyao-Jin/less-fusion-pi05-robotwin-dense es un checkpoint de la política robótica π0.5 (variante «Dense», sin poda de conexiones) publicado por Songyao-Jin y colaboradores como parte del trabajo *Less Fusion, Same Action: Revisiting Redundant Connectivity in Mixture-of-Transformer based Robot Policy Models*. Se trata de un modelo visión-lenguaje-acción (VLA) basado en la arquitectura Mixture-of-Transformers de π0.5, afinado sobre el conjunto de entrenamiento de RoboTwin 2.0 (27.500 episodios) con conectividad densa nativa del experto, y sirve además como punto de partida para los brazos Early-layer-fusion y Random del estudio.

Con 3.616.757.520 parámetros en pesos completos y un repositorio de 14,5 GB en bf16, el checkpoint resuelve la tarea de generar acciones robóticas continuas condicionadas por observaciones visuales y lenguaje de instrucción en el benchmark RoboTwin 2.0. Su relevancia es metodológica: permite reproducir la fila «Dense» de la Tabla 2 del artículo y comparar directamente el efecto de eliminar conexiones redundantes frente al modelo completo.

La licencia es Apache 2.0, heredada del código y checkpoints de openpi, y el modelo se distribuye en formato safetensors con estadísticas de normalización en `assets/` y el fichero `train_config.json` de la ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (visión-lenguaje-acción, π0.5), conectividad densa del experto |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, bf16) + `assets/` con estadísticas de normalización + `train_config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de openpi, encuadrada en el artículo como Mixture-of-Transformers para políticas robóticas. En esta variante «Dense» se conserva la conectividad completa del experto, sin aplicar fusiones ni podas de capas; es el checkpoint de referencia desde el cual se afinan los brazos Early-layer-fusion y Random de la Tabla 12 del artículo.

El entrenamiento parte de `pi05_base` (`gs://openpi-assets/checkpoints/pi05_base`) convertido a PyTorch y utiliza el conjunto de entrenamiento de RoboTwin 2.0 correspondiente a la configuración `pi05_robotwin_cotrain`, con 27.500 episodios. Se ejecutaron 200.000 pasos con batch global de 128, pico de learning rate de 5e-5 con warm-up de 2.000 pasos y decaimiento coseno hasta 5e-6, optimizador AdamW (0,9; 0,95), weight decay de 1e-10, clipping de gradiente de 1,0, pesos maestros en fp32 con autocast en bf16 y sin EMA. El script empleado es `scripts/less_fusion/train_robotwin.sh dense` con `DECAY_LR=5e-6`.

## Capacidades

- Generación de acciones robóticas continuas a partir de observaciones visuales e instrucciones en lenguaje natural (pipeline `robotics`).
- Política visión-lenguaje-acción: procesa entrada multimodal (imagen y texto) y emite secuencias de acciones.
- Ejecución en bucle cerrado mediante el adaptador RoboTwin 2.0: se predicen 50 acciones por inferencia y se ejecutan las 10 primeras.
- Evaluación reproducible con `scripts/serve_policy.py` y el adaptador bajo `robotwin/`.
- Capacidad de servir como baseline denso y como inicialización para experimentos de poda/fusión de conectividad en Mixtures-of-Transformers.
- Soporte de tool calling, agentes multi-paso, modo de razonamiento o capacidades de audio: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación reproducible de RoboTwin 2.0: servir el checkpoint con `scripts/serve_policy.py` y ejecutar 100 episodios por tarea y ajuste para reproducir la fila Dense de la Tabla 2 del artículo.
- Baseline para estudios de poda de conectividad: comparar el rendimiento de las variantes Early-layer-fusion y Random contra este modelo denso, ya que el artículo lo emplea como punto de partida de ambos brazos.
- Investigación en Mixture-of-Transformers: analizar el coste real de mantener conexiones redundantes en políticas robóticas VLA frente a versiones podadas.
- Validación de pipelines openpi en PyTorch: comprobar la conversión de `pi05_base` a PyTorch y el flujo de carga de `model.safetensors` con `assets/` de normalización.
- Reproducción de experimentos de entrenamiento: usar `train_config.json` y los hiperparámetros documentados (200k pasos, batch 128, LR 5e-5) para replicar el ajuste sobre RoboTwin 2.0.
- Referencia académica: citar y comparar resultados en publicaciones sobre VLA robóticas mediante el BibTeX proporcionado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados cuantitativos de benchmarks en la información disponible. La model card remite a la Tabla 2 del artículo arXiv:2611.37247 (fila «Dense» de π0.5 en RoboTwin 2.0) y a la Tabla 12 (punto de partida de los brazos Early-layer-fusion y Random), pero no incluye los valores numéricos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la información proporcionada. Con 3.616.757.520 parámetros en bf16, el peso del modelo ocupa aproximadamente 7,2 GB, por lo que se requiere al menos esa cifra más memoria para activaciones y buffers de visión.
- GPU recomendadas: no disponible en la información proporcionada. No se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: servidor de políticas de openpi mediante `python scripts/serve_policy.py --port 8000 policy:checkpoint --policy.config=pi05_robotwin_cotrain --policy.dir=<directorio>` y adaptador RoboTwin 2.0 bajo `robotwin/`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| less-fusion-pi05-robotwin-dense | 3.616.757.520 | no disponible | Apache 2.0 | Hugging Face (Songyao-Jin) | Variante Dense, conectividad completa |
| pi05_base (openpi) | no disponible | no disponible | Apache 2.0 (según upstream) | `gs://openpi-assets/checkpoints/pi05_base` | Checkpoint inicial desde el que se afina este modelo |
| π0.5 RoboTwin 2.0 (config `pi05_robotwin_cotrain`) | no disponible | no disponible | Apache 2.0 (según upstream) | openpi | Conjunto de datos y configuración de referencia: 27.500 episodios |
| Early-layer-fusion / Random (mismo artículo) | no disponible | no disponible | Apache 2.0 (según upstream) | repo `Songyao-Jin/less-fusion-same-action` | Variantes derivadas de este checkpoint Dense |

## Limitaciones y advertencias

- El modelo está especializado en RoboTwin 2.0: no se documenta su comportamiento fuera de ese benchmark ni en robots o tareas distintas.
- No se detallan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma en la información disponible.
- No se especifica la longitud de contexto ni el procedimiento de cuantización; la distribución es en bf16, lo que condiciona el despliegue a GPU con memoria suficiente.
- La evaluación requiere tanto el checkpoint como el código openpi (`scripts/serve_policy.py`) y el adaptador RoboTwin 2.0; no es un modelo que se use de forma aislada con un pipeline genérico de texto.
- Licencia Apache 2.0: permite uso comercial, pero se hereda de openpi y se recomienda verificar los términos del upstream y del conjunto de datos RoboTwin 2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (creado el 2026-12-01).
- El contenido del artículo referencia una fecha futura (arXiv 2611.37247, año 2026); conviene verificar la disponibilidad del paper.

## Enlaces

- Hugging Face: https://huggingface.co/Songyao-Jin/less-fusion-pi05-robotwin-dense
- Paper: https://arxiv.org/abs/2611.37247
- Código: https://github.com/Songyao-Jin/less-fusion-same-action (directorio `models/openpi/`)
- Checkpoint base openpi: `gs://openpi-assets/checkpoints/pi05_base`
- Script de despliegue: `scripts/serve_policy.py` (en el repositorio)
- Script de entrenamiento: `scripts/less_fusion/train_robotwin.sh dense`
