# YuYangSheng/Look-Ahead-Together-Act-Locally

## Resumen

Look-Ahead-Together-Act-Locally es un conjunto de checkpoints de robótica para manipulación multi-robot, publicado por el usuario YuYangSheng y asociado al artículo "Look Ahead Together, Act Locally: Learning a Shared Predictive Brain for Multi-Robot Manipulation" (OpenReview, código en GitHub). El sistema propone un "cerebro predictivo compartido" que coordina varios brazos robóticos en tareas de manipulación colaborativa, combinado con 16 "Action Experts" por brazo entrenados como políticas de difusión.

La arquitectura se apoya en un modelo de visión-lenguaje Prismatic basado en Qwen2.5-0.5B (con torres de visión DINOv2 y SigLIP 2 congeladas) que actúa como Brain, más expertos de acción por brazo con adaptadores de guía. El repositorio ocupa 12,4 GB y contiene pesos en formato `.pt` (PyTorch), no safetensors ni GGUF.

Es relevante porque aborda la coordinación multi-robot en manipulación con un enfoque de predicción compartida y evaluación en el benchmark RoboFactory, con una tasa de éxito media reportada de 86,8 ± 3,0 % en seis tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Brain: modelo visión-lenguaje Prismatic (Qwen2.5-0.5B como LM + torres DINOv2 y SigLIP 2 congeladas); Expertos: políticas de difusión (diffusion policy) por brazo con adaptadores de guía |
| Parametros totales | No disponible (el Brain se basa en Qwen2.5-0.5B; el resto de componentes no detalla conteo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta ("mixed-see-card"): Action Experts, adaptadores y experto Stage-A bajo MIT; Brain derivado de Prismatic (MIT) y entrenado para predecir características de VGGT-1B (CC-BY-NC-4.0) |
| Formato de pesos | `.pt` (PyTorch): `brain/brain.pt`, `experts/dp_<Task>_arm<i>.pt`, `stage_a/ae_shared.pt`, `lang_cache/<fingerprint>.pt` |

## Arquitectura y entrenamiento

El sistema se organiza en tres bloques. El Brain es un checkpoint Prismatic Qwen2.5-0.5B con el LM y el proyector entrenados, más un decodificador de alineación usado solo durante el entrenamiento; las torres de visión DINOv2 y SigLIP 2 permanecen congeladas y se descargan desde `timm` al construir el modelo. Los Action Experts son 16 políticas de difusión por brazo (`dp_<Task>_arm<i>.pt`) con adaptadores de guía. El experto compartido `stage_a/ae_shared.pt` corresponde a un preentrenamiento de robot único (Stage A) sin Brain. Además, se incluyen cachés de embeddings de instrucciones congelados de SigLIP 2 (`lang_cache/<fingerprint>.pt`) usados en el entrenamiento de los expertos.

El entrenamiento se realizó sobre datos del dataset RoboFactory (`FACEONG/RoboFactory_Dataset`) y el dataset propio del proyecto (`YuYangSheng/Look-Ahead-Together-Act-Locally`). La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El Brain se entrenó para predecir características de VGGT-1B, lo que introduce la dependencia de licencia CC-BY-NC-4.0 mencionada en la sección de licencia.

## Capacidades

- Control de manipulación robótica multi-brazo en tareas colaborativas (apilar cubos, colocar comida, levantar barreras, alineación de cámara, tomar fotos).
- Coordinación entre varios robots mediante un Brain predictivo compartido que guía a los expertos por brazo.
- Políticas de acción basadas en difusión (diffusion policy) para generación de trayectorias.
- Condicionamiento por instrucciones en lenguaje natural mediante embeddings de SigLIP 2.
- Percepción visual con DINOv2 y SigLIP 2.
- Ejecución de tareas específicas del benchmark RoboFactory (seis tareas evaluadas).
- No se documentan capacidades de tool calling, agentes conversacionales, razonamiento multi-paso en texto ni capacidades multilingües.

## Casos de uso

- Manipulación colaborativa en línea de montaje: el Brain compartido coordina los brazos expertos para tareas como apilar cubos (`TwoRobotsStackCube`, `ThreeRobotsStackCube`), donde la predicción compartida reduce conflictos entre brazos.
- Automatización de tareas de pick-and-place en almacén: los expertos por brazo ejecutan trayectorias de difusión condicionadas por instrucciones de lenguaje, adecuado para tareas repetitivas con objetos variados.
- Investigación en aprendizaje multi-robot: el checkpoint permite reproducir los experimentos del artículo y comparar variantes de coordinación con el código y los scripts de evaluación publicados.
- Evaluación de políticas de difusión en robótica: los checkpoints sirven como línea base para medir tasas de éxito en RoboFactory con `run/06_eval.sh`.
- Preentrenamiento de expertos compartidos: `stage_a/ae_shared.pt` puede usarse como inicialización para entrenar nuevos expertos por brazo en tareas adicionales.
- Prototipado de sistemas de percepción-lenguaje-acción: el Brain Prismatic con Qwen2.5-0.5B permite experimentar con condicionamiento por lenguaje en entornos simulados antes de escalar a hardware real.

## Benchmarks y rendimiento

Resultados del artículo (Tabla 1: media de tres ejecuciones de entrenamiento, 300 episodios por tarea). Los checkpoints publicados corresponden a una sola ejecución, por lo que se espera una dispersión de algunos puntos por tarea.

| Tarea | Tasa de éxito (%) |
|---|---|
| LiftBarrier | 97,0 |
| PlaceFood | 81,3 |
| TwoRobotsStackCube | 80,8 |
| CameraAlignment | 97,4 |
| ThreeRobotsStackCube | 85,4 |
| TakePhoto | 78,6 |
| Media | 86,8 ± 3,0 |

No se han publicado en la información disponible resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) ni comparativas numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 12,4 GB en disco, lo que da una cota inferior del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible. El Brain se basa en Qwen2.5-0.5B con torres de visión DINOv2 y SigLIP 2, lo que sugiere que la inferencia del Brain es ligera, pero los expertos de difusión y el resto del pipeline no detallan requisitos.
- Cabida en GPU de consumo: no disponible de forma explícita.
- Opciones de despliegue: el proyecto proporciona scripts propios (`run/00_setup.sh`, `run/download_pretrained.sh`, `run/06_eval.sh`) y código en GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con modelos alternativos de la misma categoría (políticas de manipulación multi-robot o sistemas visión-lenguaje-acción). Los modelos comparables más cercanos por componente serían Prismatic Qwen2.5-0.5B (base del Brain) y VGGT-1B (fuente de las características objetivo), pero no hay datos de rendimiento comparativo en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Look-Ahead-Together-Act-Locally | No disponible (Brain basado en Qwen2.5-0.5B) | No disponible | 86,8 ± 3,0 % medio en RoboFactory | Mixta (MIT + CC-BY-NC-4.0 en Brain) | Hugging Face |
| Prismatic Qwen2.5-0.5B | 0,5B (LM) | No disponible | No disponible | MIT | Hugging Face |
| VGGT-1B | 1B | No disponible | No disponible | CC-BY-NC-4.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia mixta: aunque los Action Experts, adaptadores y Stage-A son MIT, el Brain se entrenó para predecir características de VGGT-1B (CC-BY-NC-4.0), por lo que su uso comercial requiere revisar esos términos.
- Los resultados publicados son la media de tres ejecuciones; los checkpoints liberados son una sola ejecución, con dispersión esperada de algunos puntos por tarea.
- El sistema está especializado en las seis tareas de RoboFactory; no se documenta generalización fuera de ese conjunto.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución en entornos reales.
- No se documentan idiomas soportados ni capacidades de texto generales; el uso está orientado a robótica.
- La evaluación se realiza en simulación (RoboFactory); no se aportan datos de despliegue en hardware físico.
- La cita BibTeX está marcada como "TODO" en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/YuYangSheng/Look-Ahead-Together-Act-Locally
- Artículo (OpenReview): https://openreview.net/forum?id=zt2ptiGCWN
- Código (GitHub): https://github.com/y-y-sheng/Look-Ahead-Together-Act-Locally
- Dataset del proyecto: https://huggingface.co/datasets/YuYangSheng/Look-Ahead-Together-Act-Locally
- Dataset RoboFactory: https://huggingface.co/datasets/FACEONG/RoboFactory_Dataset
- Checkpoint Prismatic base: https://huggingface.co/Stanford-ILIAD/prism-qwen25-extra-dinosiglip-224px-0_5b
- VGGT-1B: https://huggingface.co/facebook/VGGT-1B
