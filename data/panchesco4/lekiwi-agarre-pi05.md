# Panchesco4/lekiwi-agarre-pi05

## Resumen

`Panchesco4/lekiwi-agarre-pi05` es un modelo de política robótica (vision-language-action) derivado de `lerobot/pi05_base`, afinado por el usuario Panchesco4 para una tarea concreta: que un robot móvil LeKiwi con brazo SO-101 recoja una pieza de LEGO del suelo. El modelo consume dos cámaras (frontal y de muñeca, 640×480) y el estado del robot (9 valores: seis articulaciones del brazo y tres velocidades de la base) y produce acciones de 9 dimensiones.

La relevancia es acotada pero clara: sirve como ejemplo reproducible de fine-tuning de una política VLA con LeRobot 0.7.0 sobre un dataset pequeño (116 demostraciones, 8.000 pasos de entrenamiento), y como referencia para quien quiera adaptar pi0.5 a un robot de bajo coste. No es un modelo de propósito general ni un LLM de texto: es un checkpoint de robótica con 4.143.404.816 parámetros en pesos completos y un repositorio de 9,4 GB.

El autor advierte explícitamente de sus límites: solo ha visto un robot, un suelo y nueve tipos de pieza, requiere una GPU NVIDIA con más de 8 GB de VRAM y mueve hardware real, por lo que debe usarse con parada de emergencia accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica vision-language-action (VLA) derivada de pi0.5 / PaliGemma (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica que los pesos ocupan 9,4 GB) |
| Idiomas soportados | es |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

Otros metadatos del repositorio: librería `lerobot`, pipeline `robotics`, modelo base `lerobot/pi05_base`, dataset de entrenamiento `Panchesco4/lekiwi-agarre-lego`, tamaño del repo 9,4 GB, 2 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` (pi0.5 de LeRobot) y se afina durante 8.000 pasos con 116 demostraciones del dataset `Panchesco4/lekiwi-agarre-lego`, usando LeRobot 0.7.0. La model card no describe la arquitectura interna más allá de indicar que es un derivado de PaliGemma (Google) y que el tokenizer se incluye con el modelo; los detalles de bloques, mecanismo de atención o estrategia de fusión visión-lenguaje-acción no están disponibles en la información proporcionada.

La tarea aprendida está acotada: el episodio empieza con el brazo plegado y la pieza delante, y termina con el brazo plegado y la pieza cogida. La base móvil no la controla el modelo, sino el programa que lo acompaña. No se documentan técnicas de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Control robótico de agarre: genera acciones de 9 dimensiones (seis articulaciones del brazo SO-101 y tres velocidades de la base) a partir de observaciones visuales y de estado.
- Entrada multimodal: dos cámaras (frontal y de muñeca) a 640×480 más el estado del robot.
- Ejecución de una secuencia de agarre de principio a fin: aproximación, cierre del brazo y retorno a posición plegada con la pieza sujeta.
- Integración con el ecosistema LeRobot (librería `lerobot`, pipeline `robotics`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo más allá de la etiqueta de idioma `es`.

## Casos de uso

- Recogida de piezas de LEGO en un LeKiwi: el caso para el que fue entrenado. El modelo controla el brazo SO-101 para coger una pieza del suelo mientras el programa gestiona la base.
- Banco de pruebas para fine-tuning de políticas VLA: sirve como referencia reproducible de un pipeline completo (dataset de 116 demostraciones, 8.000 pasos, LeRobot 0.7.0) para quien quiera adaptar pi0.5 a otro robot o tarea.
- Demostraciones de robótica de bajo coste: útil en entornos educativos o de laboratorio para ilustrar cómo una política aprendida de imitación ejecuta una tarea de manipulación con dos cámaras.
- Punto de partida para ampliar el dataset: al estar afinado sobre un dataset pequeño y público, es una base razonable para añadir demostraciones de más tipos de pieza o de otros suelos y volver a afinar.
- Evaluación de robustez de políticas de imitación: permite medir cuánto degrada el rendimiento al cambiar de robot, de suelo o de pieza, dado que el autor advierte de que solo ha visto un robot, un suelo y nueve tipos de pieza.
- Integración en un pipeline de robótica con LeRobot: el checkpoint se carga con la librería `lerobot` y el pipeline `robotics`, por lo que encaja en flujos de control ya basados en ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de agarre ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM: el autor indica que se necesita una GPU NVIDIA con más de 8 GB de memoria, ya que los pesos ocupan 9,4 GB.
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es NVIDIA con más de 8 GB de VRAM.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el límite de 8 GB deja fuera a muchas tarjetas de gama media y no hay datos sobre cuantización para reducir el uso de memoria.
- Opciones de despliegue: librería `lerobot` (pipeline `robotics`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no son el formato de despliegue habitual para una política robótica de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Panchesco4/lekiwi-agarre-pi05` | 4.143.404.816 | no disponible | sin benchmarks publicados | gemma | Hugging Face, 2 descargas |
| `lerobot/pi05_base` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras políticas VLA de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con su modelo base `lerobot/pi05_base`, del que este checkpoint es un fine-tuning. No hay datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Generalización muy limitada: solo ha visto un robot, un suelo y nueve tipos de pieza; en otro LeKiwi puede agarrar peor.
- Riesgo de fallo en hardware real: mueve un robot físico, por lo que debe usarse con espacio libre y con la parada de emergencia a mano.
- Requisito de memoria: necesita una GPU NVIDIA con más de 8 GB de VRAM (pesos de 9,4 GB); no se documentan opciones de cuantización.
- Licencia Gemma: es un derivado de PaliGemma (Google) y los pesos son una versión modificada de los originales. Quien use o redistribuya el modelo acepta las Gemma Terms of Use, con los límites de uso del apartado 3.2 y la política de usos prohibidos de Google.
- Alcance de la tarea: el modelo no controla la base móvil (lo hace el programa) y el episodio está definido para una secuencia concreta (brazo plegado, pieza delante, agarre y retorno).
- Sin benchmarks ni métricas de éxito publicadas, no es posible estimar su fiabilidad cuantitativa en producción.
- La model card está en español y la etiqueta de idioma es `es`; no hay información sobre soporte multilingüe.
- Repositorio con muy poca tracción (2 descargas, 0 likes), lo que reduce la probabilidad de soporte comunitario o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Panchesco4/lekiwi-agarre-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Panchesco4/lekiwi-agarre-lego
- Repositorio del proyecto: https://github.com/FateEnjoyer/lekiwi-recoge-lego
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Política de usos prohibidos de Gemma: https://gemma.ai/resources/prohibited_use_policy
