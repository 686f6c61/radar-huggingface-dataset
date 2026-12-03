# periphanes/cosmos3-edge-robocasa-blockcausal-df-hist-v2-4k

## Resumen

Cosmos3-Edge RoboCasa block-causal diffusion forcing (hist_v2, 4k) es un checkpoint de investigación derivado de NVIDIA Cosmos3-Edge, un modelo omni de 4B parámetros con arquitectura Mixture-of-Transformers (MoT). El autor, periphanes, lo ha post-entrenado sobre cuatro tareas de cocina del benchmark RoboCasa v0.2 para convertirlo en un modelo conjunto de vídeo y acciones con atención causal por bloques y entrenamiento de diffusion forcing. El objetivo es que el modelo aprenda a utilizar un historial limpio de múltiples fotogramas latentes, exactamente el tipo de contexto que una KV cache mantiene durante la generación autorregresiva.

El checkpoint resuelve un problema concreto de checkpoints anteriores de la misma serie: al entrenarse con un único fotograma limpio por ventana, el historial multi-fotograma que proporciona una KV cache perjudicaba en lugar de ayudar. Esta etapa entrena explícitamente ese patrón, con historiales de longitud aleatoria entre 1 y 8 fotogramas latentes (1-29 fotogramas reales) y chunks generados de exactamente 8 fotogramas latentes que producen 32 acciones.

Es relevante porque explora una vía poco habitual en políticas robóticas: modelos de mundo vídeo-acción causales que pueden extender horizontes generando chunk tras chunk y comprometiéndolos a la cache. No obstante, se trata de un checkpoint intermedio (4.000 de 10.000 pasos planificados) y el propio autor advierte que no es un controlador robótico fiable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) omni, atención causal por bloques (block_causal, flex attention sin NATTEN), diffusion forcing |
| Parámetros totales | 3.369.657.024 (~3,37B) |
| Parámetros activos | no disponible |
| Longitud de contexto | Ventana de entrenamiento de 61 fotogramas (16 latentes); en inferencia 4H + 29 fotogramas, con H entre 1 y 8 (H=1: 33 fotogramas) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (export de cosmos_framework con config.json) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Cosmos3-Edge, un modelo omni de 4B parámetros con arquitectura Mixture-of-Transformers. La atención utiliza modo temporal causal por bloques implementado con flex attention sin dependencia de NATTEN, y la estrategia de entrenamiento causal es diffusion forcing: cada fotograma posterior al primero se ruidea de forma independiente durante el entrenamiento. El checkpoint emplea pesos EMA tras un total de 17.000 pasos desde el modelo base.

El linaje de entrenamiento consta de cuatro etapas sobre 4x A100-80GB: 5.000 pasos de dinámica directa (primer fotograma más acciones a vídeo), 3.000 pasos mixtos de dinámica directa, inversa y política, 5.000 pasos de política con token de estado proprioceptivo y chunks de 64 pasos, y esta cuarta etapa de 4.000 pasos (de 10.000 planificados) centrada en política entrenada con historial, vista izquierda y muñeca a resolución completa, chunks de 32 pasos, grad clip 1.0 y learning rate 5e-5 (5x en módulos de acción). Los datos son demos MimicGen de RoboCasa v0.2 en formato GR00T LeRobot del dataset público `nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim` (`single_panda_gripper.*`), restringido a cuatro tareas: PnPCounterToMicrowave, PnPCabToCounter, OpenDoubleDoor y PnPCounterToSink, con 1.000 episodios por tarea y 10 reservados por tarea.

La innovación clave es el patrón de historial: cada muestra de entrenamiento combina un historial limpio de longitud aleatoria (vídeo, acciones ejecutadas y token de estado) seguido de un chunk ruidoso de 8 fotogramas latentes (32 acciones) que entra en la pérdida, más un relleno limpio causalmente invisible. Esto alinea el entrenamiento con lo que una KV cache contiene en generación autorregresiva.

## Capacidades

- Predicción conjunta de vídeo y acciones en modo política: dado un historial limpio y una instrucción de RoboCasa, genera 32 acciones y el vídeo correspondiente.
- Generación autorregresiva por chunks: se genera un chunk, se compromete a la cache y se genera el siguiente, extendiendo el horizonte.
- Uso de historial multi-fotograma limpio (1-8 fotogramas latentes) como contexto, incluyendo acciones ejecutadas y token de estado.
- Entrada de vídeo con vista izquierda y muñeca concatenadas en 256x512 (256x256 cada una).
- Token de estado proprioceptivo de 10 dimensiones (posición del efector final, rot6d, apertura de pinza) en el marco base del robot.
- Condicionamiento por instrucción en lenguaje natural (la instrucción de RoboCasa).
- No entrena dinámica directa (predicción de vídeo a partir de acciones dadas) en esta etapa.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni thinking mode.

## Casos de uso

- Investigación en políticas robóticas con modelos de mundo: usar el checkpoint como base para estudiar cómo el historial limpio y la KV cache afectan al rendimiento en manipulación, comparando H=1 sin cache frente a H>1 con cache.
- Evaluación de diffusion forcing en robótica: reproducir el protocolo de RoboCasa v0.2 con semillas 0-9 por tarea para medir cadenas completas de pick-and-place y sub-objetivos, tal como hizo el autor con el checkpoint de 3k.
- Desarrollo de servidores de política: el `tools/policy_server.py` companion registra longitudes de ventana distintas de 61 fotogramas (por ejemplo 33 para H=1) para evitar que el VAE rellene el clip y rompa el empaquetado de estado y acciones; sirve de referencia para integrar el modelo en un bucle cerrado.
- Estudio de atención causal por bloques: el checkpoint permite analizar el comportamiento de flex attention sin NATTEN en ventanas de 61 fotogramas con chunks de 32 acciones.
- Base para post-entrenamiento en nuevas tareas: al derivar de Cosmos3-Edge y compartir el contrato de entrada/salida (acción 10-D, estado 10-D, vídeo 256x512), puede reutilizarse como punto de partida para otras tareas de manipulación en formato GR00T LeRobot.
- Análisis de la brecha entre entrenamiento e inferencia: dado que el historial entrenado aún no se ha evaluado con una KV cache real, el checkpoint es útil para cuantificar esa discrepancia en experimentos controlados.

## Benchmarks y rendimiento

Evaluación preliminar del autor, medida sobre el checkpoint de 3k de esta misma etapa (no sobre este 4k), en bucle cerrado sobre RoboCasa v0.2, semillas 0-9 por tarea, H=1 sin KV cache, ejecutando 16 de 32 acciones por consulta y 40 episodios en total:

| Tarea | Éxito | Sub-objetivos |
|---|---|---|
| PnPCabToCounter | 1/10 | cadena completa: agarre, elevación de 8 cm, colocado (paso 464 de 750) |
| PnPCounterToSink | 0/10 | 1/10 agarrado, elevado 12,6 cm y colocado en el fregadero; solo falló la condición de "pinza alejada" |
| PnPCounterToMicrowave | 0/10 | alcanzado 2/10, agarrado 1/10 |
| OpenDoubleDoor | 0/10 | una puerta totalmente abierta en 4/10 |
| Total | 1/40 | |

Para comparación, el checkpoint final de la etapa anterior (política + estado, 13k) completó 0/40 en las mismas semillas, sin ninguna cadena completa de agarre-elevación-colocación. El autor advierte que son 10 episodios por tarea y deben leerse como "el pick-and-place completo ya ocurre", no como una tasa de éxito.

## Requisitos de hardware

- El entrenamiento se realizó en 4x A100-80GB; el tamaño del repo es de 6,7 GB en safetensors.
- VRAM estimada para inferencia: no disponible de forma explícita; con ~3,37B parámetros en precisión completa (fp16/bf16) se sitúa en torno a 6,7-7 GB de pesos, más el VAE Wan2.2 y la torre de visión externa.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una A100 o H100 es holgada, y una RTX 4090 (24 GB) debería alojar los pesos en bf16 junto con el VAE.
- Cabe en GPU de consumo: probable por tamaño de pesos, aunque no está confirmado en la información disponible.
- Opciones de despliegue: export de `cosmos_framework` (safetensors + config.json); requiere la torre de visión de `nvidia/Cosmos3-Edge` y el VAE `Wan-AI/Wan2.2-TI2V-5B`. El servidor de política companion (`tools/policy_server.py`) y el arnés de bucle cerrado de RoboCasa están en repositorios privados; hay que solicitar acceso al autor. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (periphanes) | ~3,37B | Ventana 61 fotogramas; 4H+29 en inferencia | Política vídeo+acción RoboCasa, 4 tareas | OpenMDW 1.1 | Público en HF; código companion privado |
| nvidia/Cosmos3-Edge | 4B (según model card) | no disponible | Modelo omni base | OpenMDW 1.1 | Público en HF |
| Checkpoint previo de la serie (política+estado 13k) | no disponible | no disponible | Política RoboCasa | no disponible | No detallado en la información |
| Wan-AI/Wan2.2-TI2V-5B (VAE usado) | 5B | no disponible | Generación de vídeo | no disponible | Público en HF |

No se dispone de datos de benchmarks comparativos con otros modelos de política robótica en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: solo 4.000 de 10.000 pasos planificados de esta etapa; el autor lo declara no fiable como controlador robótico.
- Entrenado únicamente en 4 tareas de RoboCasa y con el split de objetos A.
- El historial multi-fotograma que el modelo aprende a usar no se ha evaluado todavía con una KV cache real; el servidor de política no tiene cache.
- Los tokens de historial siempre fueron fotogramas contiguos completos; las caches con tokens dispersos (comprimidas) no están entrenadas.
- Solo modo política: la dinámica directa (predicción de vídeo a partir de acciones dadas) no se entrena en esta etapa.
- La evaluación publicada corresponde al checkpoint de 3k, no a este 4k, y con solo 10 episodios por tarea.
- Licencia OpenMDW 1.1: revisar los términos en el enlace oficial antes de uso comercial; el campo `license` de HF figura como "other".
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El código necesario para inferencia en bucle cerrado (atención block-causal, adaptador de datos, servidor de política, arnés RoboCasa) es privado y requiere solicitar acceso al autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/periphanes/cosmos3-edge-robocasa-blockcausal-df-hist-v2-4k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim
- VAE Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
