# Yihan1117/PriorPose

## Resumen

PriorPose es un modelo de visión por computador para la estimación de pose y tamaño 6D de objetos a nivel de categoría (category-level 6D pose estimation) a partir de observaciones RGB-D y una forma media de la categoría como prior. Lo desarrolla el autor identificado como Yihan1117, con implementación oficial en el repositorio de GitHub Cyhhzo02/PriorPose, y se presenta en el artículo "PriorPose: Reference-Guided Joint Deformation and Alignment for Category-Level Object Pose Estimation" (ECCV 2026, arXiv:2609.16727).

El modelo aborda el problema de estimar la orientación, traslación y dimensiones de objetos de una categoría conocida cuando no se dispone de un modelo CAD específico de la instancia. Para ello combina una guía por referencia (reference-guided) con un proceso conjunto de deformación y alineamiento de la forma, apoyándose en un backbone DINOv2-S/14 congelado y en formas medias por categoría (por ejemplo, `nocs_512.npy` y `housecat6d_512.npy`).

El repositorio de Hugging Face aloja únicamente los checkpoints preentrenados y las formas medias de categoría, no el código de inferencia. Es relevante para investigadores y desarrolladores que trabajan en robótica de manipulación, realidad aumentada o percepción 3D y necesitan estimar poses de objetos con datos RGB-D. El tamaño del repo es de 0,3 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con backbone DINOv2-S/14 congelado más módulo de deformación y alineamiento guiado por referencia; detalles completos no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no procesa lenguaje) |
| Licencia | MIT (los checkpoints incluyen parámetros de DINOv2-S/14 bajo Apache-2.0) |
| Formato de pesos | `.pth` (PyTorch); formas medias en `.npy` |

## Arquitectura y entrenamiento

La información disponible indica que PriorPose emplea un backbone DINOv2-S/14 congelado (cuyos parámetros se distribuyen bajo Apache-2.0) y un mecanismo de deformación y alineamiento conjunto guiado por una referencia de forma de la categoría. El modelo toma como entrada observaciones RGB-D junto con una forma media de categoría y produce la pose 6D y el tamaño del objeto. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a este tipo de modelo).

Se publican dos checkpoints: `priorpose_nocs_epoch30.pth`, entrenado sobre el benchmark NOCS REAL275 (época 30), y `priorpose_housecat6d_epoch150.pth`, entrenado sobre HouseCat6D (época 150). Las formas medias asociadas son `nocs_512.npy` y `housecat6d_512.npy`. No se dispone de más detalles sobre la innovación técnica concreta del módulo de deformación en la información proporcionada.

## Capacidades

- Estimación de pose 6D (rotación y traslación) de objetos a nivel de categoría a partir de entradas RGB-D.
- Estimación del tamaño del objeto (dimensiones) junto con la pose.
- Uso de una forma media de categoría como prior geométrico para guiar la deformación y el alineamiento.
- Procesamiento de nubes de puntos o mapas de profundidad combinados con imágenes RGB (entrada multimodal RGB-D).
- Soporte para los benchmarks NOCS REAL275 y HouseCat6D mediante checkpoints específicos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No se documentan en la información proporcionada capacidades de visión general (VQA, captioning) ni modos de pensamiento.

## Casos de uso

- Robótica de manipulación: el modelo estima la pose 6D y el tamaño de objetos de una categoría conocida a partir de la cámara RGB-D del robot, lo que permite planificar agarres sin disponer de un modelo CAD de cada instancia.
- Realidad aumentada: superponer información virtual sobre objetos físicos requiere conocer su orientación y posición; PriorPose proporciona esa pose a nivel de categoría con una forma media como referencia.
- Logística y bin picking: localizar y orientar piezas de una misma categoría en un contenedor para que un brazo robótico las recoja, usando el prior de forma de la categoría para inferir la geometría.
- Control de calidad en fabricación: verificar la orientación y dimensiones de componentes en una línea de montaje comparando la pose estimada con la esperada.
- Navegación asistida y percepción de escenas: estimar la pose de objetos domésticos (categorías tipo HouseCat6D) para tareas de interacción en entornos interiores.
- Investigación en percepción 3D: servir como baseline reproducible sobre NOCS REAL275 y HouseCat6D para comparar métodos de estimación de pose a nivel de categoría.
- Digitalización e inventario 3D: reconstruir la disposición espacial de objetos de una categoría en una escena capturada con RGB-D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente referencia los benchmarks NOCS REAL275 y HouseCat6D y los checkpoints asociados, sin incluir métricas numéricas (por ejemplo, precisión de pose o error de rotación/traslación).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 0,3 GB, lo que sugiere un modelo relativamente ligero, pero no se especifica el consumo de memoria.
- GPU recomendadas: no disponible. El backbone DINOv2-S/14 es un modelo pequeño, por lo que es plausible su ejecución en GPU de consumo, aunque no se confirma en la información.
- ¿Cabe en GPU de consumo? No confirmado; no disponible.
- Opciones de despliegue: la evaluación se realiza mediante el script `test.py` del repositorio oficial con PyTorch y un fichero de configuración YAML (`config/nocs.yaml` o `config/housecat6d.yaml`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros métodos de estimación de pose 6D a nivel de categoría, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- El repositorio de Hugging Face solo contiene checkpoints y formas medias; el código de inferencia y entrenamiento reside en el repositorio de GitHub oficial, por lo que es necesario clonarlo para su uso.
- El modelo está especializado en estimación de pose 6D a nivel de categoría con entrada RGB-D; no es un modelo de lenguaje ni de propósito general.
- Depende de una forma media de categoría como prior, por lo que su rendimiento puede degradarse en categorías o instancias muy alejadas de esa forma media.
- No se documentan sesgos conocidos, riesgos de alucinación (no aplicable en el sentido lingüístico) ni limitaciones idiomáticas en la información disponible.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero los checkpoints incluyen parámetros de DINOv2-S/14 bajo Apache-2.0; debe consultarse el aviso de terceros (NOTICE) del repositorio para cumplir ambas licencias en uso comercial.
- No se han publicado métricas de rendimiento en la información disponible, lo que dificulta evaluar su idoneidad para producción sin ejecutar la evaluación por cuenta propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Yihan1117/PriorPose
- Repositorio oficial en GitHub: https://github.com/Cyhhzo02/PriorPose
- Artículo (arXiv): https://arxiv.org/abs/2609.16727
- Checkpoint NOCS REAL275: https://huggingface.co/Yihan1117/PriorPose/resolve/main/checkpoints/priorpose_nocs_epoch30.pth
- Checkpoint HouseCat6D: https://huggingface.co/Yihan1117/PriorPose/resolve/main/checkpoints/priorpose_housecat6d_epoch150.pth
- Configuración NOCS: https://github.com/Cyhhzo02/PriorPose/blob/main/config/nocs.yaml
- Configuración HouseCat6D: https://github.com/Cyhhzo02/PriorPose/blob/main/config/housecat6d.yaml
- Aviso de terceros (NOTICE): https://github.com/Cyhhzo02/PriorPose/blob/main/NOTICE
- Instrucciones de instalación y datos: https://github.com/Cyhhzo02/PriorPose#environment
