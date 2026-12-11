# OPTML-Group/ResWAM-RoboDojo

## Resumen

ResWAM-RoboDojo es un checkpoint oficial del modelo ResWAM (Residual World-Action Model), una política vision-language-action (VLA) bimanual multi-tarea desarrollada por OPTML-Group en colaboración con Michigan State University, Cisco, University of Michigan e IBM Research. El modelo resuelve el problema del control robótico de manipulación bimanual prediciendo no la observación futura completa, sino únicamente el residuo visual del cambio entre el fotograma actual y el futuro en un espacio DINOv3 congelado, lo que concentra el aprendizaje en el movimiento del brazo y los objetos manipulados en lugar del fondo estático.

La arquitectura combina un backbone de texto de 16 capas (RynnBrain-1.1-2B), un DiT de doble rama de 0.5B que entrena conjuntamente una rama de acción y una rama de residuo mediante flow matching condicional, y un codificador visual DINOv3-B/16 congelado, sumando 2.3B parámetros totales. El checkpoint está entrenado sobre el conjunto de simulación oficial de 35 tareas de RoboDojo y se evalúa sobre 42 tareas (54 configuraciones, 2.100 episodios), sin preentrenamiento en trayectorias robóticas externas.

Su relevancia actual radica en que demuestra que un world-action model ligero puede alcanzar resultados competitivos con un coste computacional muy reducido (2,7-4,0 TFLOPs en entrenamiento y 1,0-1,4 TFLOPs en inferencia), lo que facilita el despliegue en bucle cerrado sobre hardware asequible como una RTX A6000 con una latencia de 99,7 ms por chunk de acción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con world-action model: backbone de texto RynnBrain-1.1-2B (16 capas) + DiT de doble rama (acción y residuo) de 0.5B con flow matching condicional + DINOv3-B/16 congelado |
| Parametros totales | 2,3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`), más `codec_statistics.json` y `resolved_config.json` |

## Arquitectura y entrenamiento

ResWAM se construye sobre una política VLA que incorpora predicción de futuro mediante *visual residual learning*: en lugar de supervisar la observación futura completa, se supervisa solo el cambio de características entre el fotograma actual y el futuro en un espacio DINOv3 congelado. Según el paper, este objetivo de residuo produce un rango de características mayor y representaciones más diversas de los cambios de escena, y se concentra espacialmente en el brazo robótico y los objetos manipulados. La componente generativa es un DiT de doble rama de 0,5B que entrena conjuntamente una rama de acción y una rama de residuo mediante flow matching condicional, con decodificación de 10 pasos Euler.

El checkpoint se entrena sobre el conjunto de entrenamiento oficial de 35 tareas de RoboDojo sin preentrenamiento en trayectorias robóticas externas al benchmark. La acción se representa como un horizonte de 32 pasos en 14 dimensiones (posiciones articulares bimanuales del ARX X5 más pinzas), ejecutando 10 pasos antes de replanificar. El entrenamiento consume 3,9 TFLOPs y la inferencia 1,4 TFLOPs. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación bimanual multi-tarea sobre el simulador RoboDojo (42 tareas, 54 configuraciones).
- Predicción de acciones en bucle cerrado con horizonte de 32 pasos y replanificación cada 10 pasos.
- World-action modeling: anticipa el efecto de sus acciones sobre el mundo mediante predicción del residuo visual futuro.
- Manejo de tareas de generalización, precisión, horizonte largo y memoria, con mejor rendimiento en precisión y horizonte largo según los resultados reportados.
- Evaluación en tareas reales de robot Open, Put y Stack (80,0 % de media, +10,0 % sobre π0.5) con latencia de 92,7 ms.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Manipulación bimanual en simulación: el modelo se usa como política de control en RoboDojo para tareas de precisión y horizonte largo, aprovechando su horizonte de 32 pasos y su capacidad de anticipar el movimiento de objetos.
- Investigación en world-action models: sirve como referencia reproducible para estudiar el aprendizaje de residuos visuales frente a la supervisión de observaciones completas, con pesos, estadísticas de normalización y configuración resuelta incluidas.
- Evaluación comparativa de VLAs: al estar entrenado sin preentrenamiento robótico externo, permite comparar de forma controlada el efecto de la arquitectura frente a otros checkpoints con pretraining.
- Despliegue en bucle cerrado sobre hardware de gama media: con 1,4 TFLOPs de inferencia y 99,7 ms por chunk en una RTX A6000, es adecuado para prototipos de laboratorio con requisitos de latencia moderados.
- Tareas reales de pick-and-place, apertura y apilamiento: los resultados en robot real (Open, Put, Stack) indican viabilidad para manipulación bimanual básica en entornos controlados.
- Base para fine-tuning en nuevos dominios: la licencia MIT y la estructura modular (backbone de texto, DiT y DINOv3 congelado) facilitan adaptar el checkpoint a otros robots o conjuntos de tareas.
- Reproducción de experimentos académicos: los scripts de evaluación (`scripts/eval/eval_robodojo.py`) y la configuración resuelta permiten replicar los resultados del paper en múltiples GPUs.

## Benchmarks y rendimiento

Resultados reportados en la model card para RoboDojo (42 tareas, 54 configuraciones, 2.100 episodios), expresados como tasa de éxito (SR) y puntuación de progreso por etapa (Score):

| Categoría | SR | Score |
|---|---|---|
| Generalization | 6,50 % | 9,12 |
| Precision | 14,75 % | 21,31 |
| Long-Horizon | 15,75 % | 25,52 |
| Memory | 9,00 % | 9,97 |
| Open | 1,00 % | 1,14 |
| **Media** | **9,40 %** | **13,41** |

Resultados adicionales citados en el abstract del paper:

| Benchmark | Resultado |
|---|---|
| LIBERO-Plus | 81,1 % de éxito medio |
| RoboTwin 2.0 | 93,8 % de éxito medio |
| Robot real Open, Put, Stack | 80,0 % de media (+10,0 % sobre π0.5) |
| Latencia en robot real | 92,7 ms |

No se han publicado en la información disponible resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,3B parámetros en precisión completa (FP32) el peso ronda los 9,3 GB, lo que coincide con el tamaño del repositorio. En FP16/BF16 se situaría en torno a 4,6 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: RTX A6000 es la GPU usada en las mediciones oficiales (99,7 ms por chunk de acción con 10 pasos Euler). No se especifican otras GPU validadas.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 16-24 GB de VRAM en FP16, aunque no está confirmado en la documentación.
- Opciones de despliegue: PyTorch con los scripts oficiales del repositorio (`scripts/eval/eval_robodojo.py`) y el simulador RoboDojo como dependencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 99,7 ms por chunk de acción en RTX A6000 (10 pasos Euler); 92,7 ms en robot real según el abstract. Coste de inferencia de 1,4 TFLOPs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResWAM-RoboDojo | 2,3B | no disponible | VLA con world-action model y residuo visual | MIT | Hugging Face (OPTML-Group) |
| π0.5 | no disponible en la información | no disponible | VLA de propósito general | no disponible | no disponible |
| VLAs sobre RoboDojo (otros checkpoints) | no disponible | no disponible | Políticas VLA multi-tarea | no disponible | no disponible |

La información proporcionada solo permite comparar con π0.5 en la tarea real Open, Put y Stack, donde ResWAM supera en 10,0 puntos porcentuales (80,0 % frente a la referencia). No se dispone de datos suficientes para una comparativa detallada de parámetros, contexto o licencia frente a otras alternativas.

## Limitaciones y advertencias

- Tasa de éxito media baja en RoboDojo (9,40 %), especialmente en la categoría Open (1,00 %), lo que limita su uso en producción sin fine-tuning o mejora adicional.
- Entrenado sin preentrenamiento robótico externo, lo que puede reducir su generalización frente a políticas con pretraining a gran escala.
- Resultados dependientes del simulador RoboDojo y del robot ARX X5; la transferencia a otros robots o morfologías no está documentada.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe, al no ser un modelo de lenguaje de propósito general.
- La licencia MIT permite uso comercial, pero el modelo incorpora componentes de terceros (RynnBrain-1.1-2B y DINOv3-B/16) cuyas licencias deben verificarse por separado antes de un despliegue comercial.
- No se especifican cuantizaciones oficiales ni soporte para frameworks de inferencia de alto rendimiento, lo que puede complicar el despliegue fuera del stack PyTorch oficial.
- El periodo de evaluación (2.100 episodios) y la variabilidad entre configuraciones aconsejan tratar los resultados como indicativos y no como garantía de rendimiento en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OPTML-Group/ResWAM-RoboDojo
- Paper (arXiv): https://arxiv.org/abs/2611.19559
- Página del proyecto: https://chongyu-fan.netlify.app/posts/reswam/
- Código: https://github.com/OPTML-Group/ResWAM
- Colección en Hugging Face: https://huggingface.co/collections/OPTML-Group/reswam-6af8906dc9b6f21539b30934
