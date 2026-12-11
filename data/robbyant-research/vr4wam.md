# Robbyant-Research/VR4WAM

## Resumen

VR4WAM (Visual Representations for World–Action Models) es un modelo de investigación para robótica desarrollado por Robbyant-Research que estudia qué espacio visual debe predecir un modelo de mundo-acción y cómo combinar dos espacios distintos. El repositorio contiene tres variantes preentrenadas a escala (500.000 pasos sobre datos bimanuales a gran escala) y sus versiones afinadas en cuatro benchmarks de simulación: LIBERO, RoboTwin 2.0, RoboCasa y RoboDojo.

La contribución central es metodológica: una misma arquitectura se entrena desde cero cambiando únicamente el espacio visual objetivo. Las tres variantes predicen sobre el VAE de Wan2.2, sobre V-JEPA 2.1, o sobre una combinación de ambos mediante una técnica denominada Feature Forcing. Los pesos se distribuyen en formato safetensors, con 12 GB por checkpoint y un total de 180,7 GB en el repositorio completo.

Es relevante ahora porque aborda una cuestión abierta en los modelos de mundo para robótica: si conviene predecir píxeles reconstruidos (VAE) o representaciones latentes semánticas (V-JEPA), y demuestra que la combinación supera a cada espacio por separado en la mayoría de los benchmarks evaluados. El modelo está pensado para investigación en manipulación robótica y planificación guiada por mundo-acción, no como modelo de lenguaje general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de mundo-acción (world-action model) con codificadores visuales congelados; arquitectura propia entrenada desde cero, detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en safetensors sin cuantización) |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (12 GB por checkpoint) |

## Arquitectura y entrenamiento

VR4WAM es un modelo de mundo-acción: recibe observaciones visuales y produce acciones motoras, apoyándose en representaciones visuales congeladas. La arquitectura se entrena desde cero manteniendo fija la columna visual, de modo que la única variable del estudio es el espacio visual objetivo. Se exploran tres configuraciones: predicción sobre el VAE de Wan2.2 (`space=wan_vae`), predicción sobre V-JEPA 2.1 (`space=vjepa21`) y una combinación de ambos espacios mediante Feature Forcing (`space=vjepa21 space2=wan_vae coupling=feature_forcing`), que fuerza a la representación a alinearse con las características de V-JEPA 2.1 mientras conserva la decodificación del VAE.

El preentrenamiento se realizó durante 500.000 pasos sobre datos bimanuales a gran escala. Los modelos con V-JEPA 2.1 leen sus características a través de una interfaz PCA de 32 dimensiones (`interfaces/vjepa21/pca/encoder.safetensors`), que se resuelve automáticamente al cargar el modelo. Los codificadores congelados (VAE de Wan2.2 y V-JEPA 2.1) no forman parte del repositorio y deben obtenerse por separado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas a partir de observaciones visuales en entornos simulados de manipulación.
- Modelado de mundo: aprendizaje de la dinámica visual para guiar la planificación de acciones.
- Tres espacios visuales alternativos (VAE de Wan2.2, V-JEPA 2.1 y combinación Feature Forcing), seleccionables por configuración.
- Afinamiento y evaluación en cuatro benchmarks de simulación: LIBERO, RoboTwin 2.0, RoboCasa y RoboDojo.
- Carga directa desde Hugging Face mediante `VR4WAM.from_pretrained` y resolución automática de la interfaz PCA.
- Soporte de evaluación multi-GPU (ejemplo con 8 GPUs en la documentación).
- No se documentan capacidades de generación de texto, tool calling, agentes conversacionales ni multilingüismo; el modelo es específicamente robótico.

## Casos de uso

- Investigación en representaciones visuales para robótica: comparar directamente el rendimiento de espacios VAE frente a latentes semánticos (V-JEPA) en una misma arquitectura, usando los tres checkpoints preentrenados como línea base reproducible.
- Manipulación bimanual en simulación: desplegar los checkpoints afinados en RoboTwin 2.0 para evaluar políticas de manipulación con escenas limpias y aleatorizadas.
- Planificación de acciones en entornos de cocina doméstica: usar el checkpoint afinado en RoboCasa para tareas de manipulación de objetos cotidianos, con estadísticas de normalización de acciones y propriocepción incluidas.
- Evaluación de robustez en tareas largas y composicionales: emplear el checkpoint de LIBERO (LIBERO-Plus y LIBERO-PRO) para medir generalización ante instrucciones corregidas y variaciones de escena.
- Benchmarking de generalización: utilizar RoboDojo para medir el rendimiento en escenarios diversos y comparar las tres variantes de espacio visual.
- Reproducción de experimentos a escala: el repositorio incluye comandos de evaluación y afinamiento con Hydra, lo que permite reproducir los resultados del informe con `hf://` como fuente de pesos.
- Base para afinamiento propio: partir del checkpoint preentrenado de 500.000 pasos y afinar sobre un benchmark o dataset propio con `scripts/train.sh`.

## Benchmarks y rendimiento

Tasas de éxito en porcentaje (RoboDojo: puntuación global), según el informe del autor:

| Benchmark | Evaluado en | wan_vae | vjepa21 | vjepa21_wan_vae_ff |
|---|---|---|---|---|
| LIBERO | LIBERO-Plus | 77,5 | 78,8 | 87,1 |
| LIBERO | LIBERO-PRO | 56,6 | 55,5 | 58,0 |
| RoboTwin 2.0 | Escenas limpias | 85,8 | 89,0 | 89,1 |
| RoboTwin 2.0 | Escenas aleatorizadas | 61,8 | 67,1 | 67,0 |
| RoboCasa | RoboCasa | 64,1 | 62,8 | 70,0 |
| RoboDojo | RoboDojo | 17,8 | 18,8 | 20,8 |

La combinación Feature Forcing (V-JEPA 2.1 + VAE de Wan2.2) obtiene el mejor resultado en cinco de las seis evaluaciones, con la mayor ventaja en LIBERO-Plus (+9,6 puntos sobre wan_vae) y RoboCasa (+5,9 puntos). En escenas aleatorizadas de RoboTwin 2.0, vjepa21 y la combinación empatan prácticamente (67,1 frente a 67,0). No se han publicado en la información disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K), dado que el modelo no es de texto.

## Requisitos de hardware

- Cada checkpoint pesa 12 GB en safetensors; el repositorio completo ocupa 180,7 GB.
- VRAM estimada para inferencia: al menos 12 GB solo para los pesos, más la memoria del codificador visual congelado (VAE de Wan2.2 o V-JEPA 2.1) y de las activaciones; no se especifica una cifra oficial.
- GPU recomendadas: la documentación de evaluación usa 8 GPUs en paralelo (`MULTIRUN.num_gpus=8`), lo que sugiere despliegues multi-GPU tipo A100 o H100 para evaluación a escala.
- En GPU de consumo: un checkpoint de 12 GB puede caber en tarjetas con 16 GB o más (RTX 4090, RTX 4080), pero no se confirma compatibilidad ni rendimiento en estas tarjetas.
- Opciones de despliegue: la librería propia `vr4wam` con Hydra para configuración; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de parámetros, contexto ni licencia de modelos comparables de mundo-acción para robótica. La comparación interna entre las tres variantes del propio VR4WAM se recoge en la tabla de benchmarks. Comparativa con alternativas externas: no disponible.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para despliegue en robots reales; todas las evaluaciones son en simulación.
- Rendimiento bajo en RoboDojo (17,8–20,8 de puntuación global), lo que indica dificultades en escenarios diversos y generalización limitada.
- Caída notable en escenas aleatorizadas de RoboTwin 2.0 (61,8–67,1 frente a 85,8–89,1 en escenas limpias): sensibilidad a la variación visual.
- Los codificadores congelados (VAE de Wan2.2 y V-JEPA 2.1) no se incluyen en el repositorio y mantienen sus propias condiciones de uso, que pueden restringir el uso comercial aunque los pesos del modelo sean MIT.
- Los datasets de entrenamiento y evaluación conservan sus propios términos, no cubiertos por la licencia MIT del modelo.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe, al no ser un modelo de lenguaje.
- No se especifican parámetros totales, longitud de contexto ni cuantizaciones, lo que limita la planificación precisa de recursos.
- El repositorio es muy grande (180,7 GB); conviene descargar solo los checkpoints necesarios con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Robbyant-Research/VR4WAM
- Código: https://github.com/robbyant-research/VR4WAM
- Página del proyecto: https://robbyant-research.github.io/VR4WAM/
- Paper (PDF): https://robbyant-research.github.io/VR4WAM/VR4WAM.pdf
- arXiv: https://arxiv.org/abs/2612.12528
