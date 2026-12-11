# WhitemainJoey/GoWAM

## Resumen

GoWAM (World Action Models with Subgoal Imagination) es un modelo de política robótica orientado a manipulación de horizonte largo, desarrollado por el autor WhitemainJoey y publicado en Hugging Face. Se construye como un ajuste fino del modelo generativo de vídeo Wan-AI/Wan2.2-TI2V-5B, del que hereda el VAE, el codificador de texto y el tokenizador, y se especializa en la predicción de chunks de acción a partir de la observación actual, el estado del robot y una instrucción de tarea.

La propuesta técnica central es la combinación de supervisión visual guiada por subobjetivos (imaginación de fotogramas futuros y de estados de finalización de subtareas), una memoria histórica estructurada por subtareas y una autodestilación conjunta vídeo-acción. En inferencia, el estudiante comparte pesos y predice acciones sin necesidad de memoria histórica ni de desplegar un roll-out de vídeo, lo que reduce el coste computacional frente a un world model completo.

El repositorio aloja dos checkpoints independientes, uno para el benchmark LIBERO-Plus y otro para RoboDojo, junto con sus estadísticas de normalización y metadatos de evaluación. El tamaño total del repositorio es de 27,1 GB y cada checkpoint pesa 13,55 GB en formato PyTorch (`model.pt`). Es relevante para investigadores en aprendizaje por imitación y políticas visuomotoras que necesiten una línea base reproducible en benchmarks de manipulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo world-action derivado de Wan2.2-TI2V-5B (transformer de difusión vídeo-acción con destilación de pesos compartidos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints distribuidos en `model.pt` de precisión nativa) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), 13,55 GB por checkpoint |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B |
| Checkpoints incluidos | LIBERO-Plus (step 21.350) y RoboDojo (step 145.010) |
| Tamaño del repositorio | 27,1 GB |
| Framework | PyTorch |
| Entornos de ejecución | Python 3.11 (LIBERO-Plus) y Python 3.10 (RoboDojo) |

## Arquitectura y entrenamiento

GoWAM es un modelo de política visuomotora construido sobre el backbone generativo de vídeo Wan2.2-TI2V-5B, que aporta el VAE, el codificador de texto y el tokenizador utilizados en inferencia. La arquitectura combina tres componentes descritos en la model card: imaginación de subobjetivos (predicción conjunta de fotogramas futuros y de estados de finalización de subtarea como supervisión visual), memoria estructurada por subtareas (contexto visual de subtareas completadas que informa una vía condicionada por memoria) y autodestilación conjunta vídeo-acción (las predicciones condicionadas por memoria guían a un estudiante de pesos compartidos que en inferencia predice acciones sin memoria histórica ni roll-out de vídeo).

El entrenamiento sigue un esquema de aprendizaje por imitación sobre los benchmarks LIBERO-Plus y RoboDojo, con checkpoints separados por benchmark. El checkpoint de LIBERO-Plus corresponde al step 21.350 y el de RoboDojo al step 145.010. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. El modelo se apoya en el proyecto FastWAM como base metodológica, según los agradecimientos de la model card.

## Capacidades

- Predicción de chunks de acción para manipulación robótica a partir de observación visual, estado del robot e instrucción de tarea en lenguaje natural.
- Razonamiento guiado por subobjetivos mediante imaginación de fotogramas futuros y estados de finalización de subtareas.
- Memoria estructurada por subtareas para tareas de horizonte largo, con información de progreso de la tarea.
- Inferencia sin memoria histórica ni roll-out de vídeo gracias a la autodestilación de pesos compartidos.
- Soporte de instrucciones en inglés (`language: en`).
- Integración con los entornos de simulación LIBERO-Plus y RoboDojo mediante scripts de descarga y evaluación del repositorio de código.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación en aprendizaje por imitación: el checkpoint de LIBERO-Plus permite reproducir la evaluación sobre 10.030 tareas con una sola prueba por tarea, sirviendo como línea base para comparar nuevas políticas visuomotoras.
- Manipulación de horizonte largo en simulación: la memoria estructurada por subtareas y la imaginación de subobjetivos están diseñadas para tareas con múltiples etapas, donde el modelo mantiene información de progreso entre subtareas completadas.
- Evaluación comparativa en RoboDojo: el checkpoint de RoboDojo cubre 42 tareas, 54 configuraciones y 2.100 episodios con semilla 0, útil para medir generalización, precisión, horizonte largo, memoria y tareas abiertas.
- Despliegue en pipelines de investigación con simulación: los scripts `download_models.py` y las guías de evaluación permiten integrar el modelo en flujos reproducibles con verificación de tamaños y checksums SHA256.
- Estudio de destilación vídeo-acción: la arquitectura de pesos compartidos con estudiante sin memoria permite analizar el compromiso entre coste de inferencia y calidad de política en entornos controlados.
- Transferencia a nuevos benchmarks de robótica: al estar construido sobre Wan2.2-TI2V-5B y FastWAM, el modelo puede servir como punto de partida para ajustes finos en otros conjuntos de manipulación, siempre que se respeten las licencias del código y dependencias.
- Análisis de fallos en tareas abiertas: los resultados de RoboDojo en la categoría Open (0,60 de score y 0,50 % de éxito) permiten estudiar los límites del modelo en escenarios no vistos.

## Benchmarks y rendimiento

Resultados de éxito (%) en LIBERO-Plus, con Total ponderado por el número de tareas de cada suite:

| Método | Spatial | Object | Goal | Long | Total |
|---|---:|---:|---:|---:|---:|
| GoWAM | 87,18 | 85,70 | 72,83 | 69,75 | 78,72 |

La ejecución completó las 10.030 tareas con 7.896 éxitos.

Resultados en RoboDojo (Score / Success Rate en %), media por capacidad y media igual sobre las cinco capacidades, semilla 0:

| Método | Generalization | Precision | Long-Horizon | Memory | Open | Average |
|---|---:|---:|---:|---:|---:|---:|
| GoWAM | 9,43 / 6,00 | 15,46 / 11,00 | 22,36 / 13,75 | 5,37 / 5,00 | 0,60 / 0,50 | 10,64 / 7,25 |

No se han publicado en la información disponible resultados comparativos frente a otros métodos en estas tablas, ni métricas de MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint pesa 13,55 GB en `model.pt`, por lo que se requiere al menos esa cantidad de memoria más el overhead del VAE, codificador de texto, tokenizador y el simulador correspondiente.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del checkpoint y la carga del backbone Wan2.2-TI2V-5B, se recomienda una GPU de datacenter con memoria amplia (A100 o H100), aunque el autor no lo especifica.
- Compatibilidad con GPU de consumo: no confirmada. Un checkpoint de 13,55 GB en precisión nativa no cabe en GPUs de consumo de 8-12 GB sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: el repositorio de código Go-WAM/GoWAM proporciona scripts de descarga y evaluación; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuadas para un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoWAM | Wan2.2-TI2V-5B | Política world-action para manipulación | no disponible | no disponible | Hugging Face (WhitemainJoey/GoWAM) |
| FastWAM | no disponible | World-action model (referencia metodológica) | no disponible | no disponible | GitHub (yuantianyuan01/FastWAM) |
| Wan2.2-TI2V-5B | — | Generación de vídeo texto-imagen-vídeo | no disponible | no disponible | Hugging Face (Wan-AI/Wan2.2-TI2V-5B) |

La información disponible no incluye una comparativa cuantitativa de GoWAM frente a otras políticas robóticas en los mismos benchmarks, por lo que no es posible establecer diferencias de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; antes de cualquier uso comercial es imprescindible consultar la licencia del repositorio de código y los avisos de terceros (Wan, FastWAM, LIBERO-Plus, RoboDojo, XPolicyLab).
- El modelo solo declara soporte de inglés, lo que limita el uso de instrucciones en otros idiomas.
- Los resultados en RoboDojo son bajos en términos absolutos (10,64 de score medio y 7,25 % de éxito medio), especialmente en las categorías Memory (5,37 / 5,00) y Open (0,60 / 0,50), lo que indica poca generalización a escenarios no vistos.
- La evaluación se realizó con una sola prueba por tarea en LIBERO-Plus y con semilla 0 en RoboDojo, sin intervalos de confianza ni múltiples semillas publicadas.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera de distribución más allá de los resultados de benchmarks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- Requiere los assets de Wan (VAE, codificador de texto, tokenizador) descargados aparte y entornos Python distintos para cada benchmark (3.11 para LIBERO-Plus, 3.10 para RoboDojo), lo que complica el despliegue unificado.
- No se especifican requisitos de hardware ni latencias, por lo que el dimensionamiento en producción debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhitemainJoey/GoWAM
- Checkpoint LIBERO-Plus: https://huggingface.co/WhitemainJoey/GoWAM/blob/main/libero_plus/model.pt
- Checkpoint RoboDojo: https://huggingface.co/WhitemainJoey/GoWAM/blob/main/robodojo/model.pt
- Guía del checkpoint LIBERO-Plus: https://huggingface.co/WhitemainJoey/GoWAM/blob/main/libero_plus/README.md
- Guía del checkpoint RoboDojo: https://huggingface.co/WhitemainJoey/GoWAM/blob/main/robodojo/README.md
- Repositorio de código: https://github.com/Go-WAM/GoWAM
- Guía de assets del modelo: https://github.com/Go-WAM/GoWAM/blob/main/docs/MODELS.md
- Resultados de referencia LIBERO-Plus: https://github.com/Go-WAM/GoWAM/tree/main/reference_results/libero_plus_best
- Resultados de referencia RoboDojo: https://github.com/Go-WAM/GoWAM/tree/main/reference_results/robodojo
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio Wan: https://github.com/Wan-Video/Wan2.2
- FastWAM: https://github.com/yuantianyuan01/FastWAM
- LIBERO-Plus: https://github.com/sylvestf/LIBERO-plus
- RoboDojo: https://github.com/RoboDojo-Benchmark/RoboDojo
- XPolicyLab: https://github.com/XPolicyLab/XPolicyLab
- Licencia del código: https://github.com/Go-WAM/GoWAM/blob/main/LICENSE
- Avisos de terceros: https://github.com/Go-WAM/GoWAM/blob/main/THIRD_PARTY_NOTICES.md
