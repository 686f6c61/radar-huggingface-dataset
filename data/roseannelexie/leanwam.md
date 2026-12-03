# roseannelexie/LeanWAM

## Resumen

LeanWAM (Lean Imagination for Efficient World Action Model Training) es un método de entrenamiento eficiente para modelos de acción-mundo (World Action Models, WAM) en robótica de manipulación, desarrollado por Ruonan Yu, Junyi Hu, Zigeng Chen, Zhenxiong Tan, Heshuai Li, Weihao Yu, Songhua Liu y Xinchao Wang. El repositorio publicado por el usuario roseannelexie en Hugging Face contiene los checkpoints entrenados para los benchmarks LIBERO y RoboTwin 2.0, cubriendo tres paradigmas de WAM: Representation-Only, Joint e IDM (Inverse Dynamics Model).

La contribución principal es el enrutamiento disperso de profundidad (sparse depth routing), una técnica que reduce el coste computacional del entrenamiento hasta 2,04 veces, el tiempo por paso hasta 1,90 veces y el pico de memoria de GPU hasta 1,73 veces, manteniendo el rendimiento en las tareas de manipulación. Es relevante porque aborda uno de los cuellos de botella prácticos del entrenamiento de modelos de mundo aplicados a robótica: el coste de imaginar y predecir dinámicas futuras durante el entrenamiento.

El repositorio ocupa 72,3 GB e incluye seis checkpoints de aproximadamente 12 GB cada uno en bf16, junto con sus ficheros de estadísticas de normalización necesarios para la evaluación. La licencia es Apache 2.0. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World Action Model (WAM) con enrutamiento disperso de profundidad; variantes Representation-Only, Joint e IDM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), ~12 GB por checkpoint en bf16, con `_dataset_stats.json` asociado |

## Arquitectura y entrenamiento

LeanWAM se enmarca en la familia de modelos de acción-mundo para manipulación robótica, que combinan la predicción de dinámicas futuras (modelo de mundo) con la generación de acciones (política). El repositorio cubre tres paradigmas: Representation-Only (el modelo aprende representaciones sin generar acciones explícitas), Joint (predicción conjunta de mundo y acción) e IDM (Inverse Dynamics Model, que infiere acciones a partir de transiciones de estado observadas). La innovación central es el enrutamiento disperso de profundidad, que reduce el cómputo por paso de entrenamiento hasta 2,04 veces, el tiempo hasta 1,90 veces y el pico de memoria de GPU hasta 1,73 veces sin degradar el rendimiento en tarea.

Los checkpoints están entrenados sobre los benchmarks LIBERO (configuración de 2 cámaras a 224 px) y RoboTwin 2.0 (3 cámaras a 384 px). No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en robótica de manipulación). Cada checkpoint se acompaña de un fichero de estadísticas de normalización del dataset necesario para la evaluación.

## Capacidades

- Predicción de acciones de manipulación robótica en entornos simulados (LIBERO, RoboTwin 2.0).
- Modelado de mundo: predicción de dinámicas futuras a partir de observaciones visuales multicámara.
- Tres modos de operación según paradigma: Representation-Only, Joint e IDM.
- Entrada visual multicámara (2 cámaras a 224 px en LIBERO; 3 cámaras a 384 px en RoboTwin 2.0).
- Entrenamiento eficiente en cómputo, tiempo y memoria mediante enrutamiento disperso de profundidad.
- No se documentan capacidades de generación de texto, tool calling, agentes conversacionales ni multilingüismo; el modelo es específico de robótica.

## Casos de uso

- Evaluación de políticas de manipulación en LIBERO: usar los checkpoints `libero_leanwam_*` con la configuración de tarea correspondiente para reproducir resultados del paper en tareas de manipulación simulada.
- Evaluación en RoboTwin 2.0: emplear los checkpoints `robotwin_leanwam_*` con 3 cámaras a 384 px para tareas bimanuales y de manipulación más complejas.
- Investigación en modelos de mundo: comparar los tres paradigmas (Representation-Only, Joint, IDM) sobre el mismo benchmark para estudiar el compromiso entre predicción de dinámicas y generación de acciones.
- Reducción de coste de entrenamiento: aplicar la técnica de enrutamiento disperso de profundidad en pipelines propios de entrenamiento de WAM para disminuir el pico de memoria de GPU (hasta 1,73x) y el tiempo por paso (hasta 1,90x).
- Prototipado de políticas para robótica de manipulación: partir de un checkpoint preentrenado y ajustar con datos propios usando el código del repositorio.
- Reproducibilidad de resultados: ejecutar los scripts `run_libero_manager.py` y `run_robotwin_manager.py` con los ficheros de estadísticas de normalización incluidos para validar las cifras del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta las ganancias de eficiencia del entrenamiento (2,04x menos cómputo, 1,90x menos tiempo, 1,73x menos pico de memoria de GPU por paso), sin cifras de éxito en tarea ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- Cada checkpoint pesa aproximadamente 12 GB en bf16, por lo que la inferencia requiere al menos ~12 GB de VRAM solo para los pesos, más memoria para activaciones y observaciones multicámara.
- GPU recomendadas: no especificadas en la información disponible; por tamaño de pesos, una GPU con 24 GB o más (RTX 3090/4090, A100, H100) es un punto de partida razonable, aunque no está confirmado por el autor.
- No se documenta si cabe en GPUs de consumo con cuantización; solo se publican pesos bf16.
- Opciones de despliegue: el repositorio de código (GitHub) con los scripts `run_libero_manager.py` y `run_robotwin_manager.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de acción-mundo ni con políticas de manipulación alternativas.

## Limitaciones y advertencias

- Modelo específico de robótica de manipulación en simulación (LIBERO, RoboTwin 2.0); no es un modelo de lenguaje ni de propósito general.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma; al no ser un modelo de texto, estas categorías no aplican directamente.
- El rendimiento fuera de los benchmarks de entrenamiento (transferencia a robots reales) no está documentado.
- Los checkpoints dependen de los ficheros `_dataset_stats.json` para la normalización; su omisión puede invalidar la evaluación.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets subyacentes (LIBERO, RoboTwin 2.0), que conviene verificar por separado.
- Repositorio con 0 descargas y 4 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/roseannelexie/LeanWAM
- Paper (arXiv): https://arxiv.org/abs/2612.02077
- Página del proyecto: https://lexie-yu.github.io/LeanWAM_project_page/
- Código (GitHub): https://github.com/Lexie-YU/LeanWAM
