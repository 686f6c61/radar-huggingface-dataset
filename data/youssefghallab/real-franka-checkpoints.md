# YoussefGhallab/real-franka-checkpoints

## Resumen

Real-robot Franka checkpoints es una colección de pesos de un modelo de acción mundial (world-action model) para control robótico, publicada por YoussefGhallab y derivada mediante ajuste fino del modelo base nvidia/Cosmos-Predict2-2B-Video2World. El repositorio contiene checkpoints entrenados sobre tres tareas secuenciales de manipulación con un brazo Franka: apilar cuencos por tamaño, colocar frutas en un plato y colocar un anillo en una varilla. La relevancia reside en que aplica aprendizaje continuo (continual learning) sobre un modelo generativo de vídeo preentrenado, convirtiéndolo en una política de control que predice secuencias de acciones a partir de observaciones visuales y del estado del robot.

El modelo sigue el paradigma REGEN (world-action model), en el que un modelo de difusión de vídeo preentrenado se reutiliza como base para la predicción de acciones. La interfaz de inferencia documentada recibe dos imágenes junto con un vector de estado de 7 dimensiones y produce un chunk de 16x7 acciones, es decir, una secuencia de 16 pasos de control de 7 grados de libertad. El repositorio ocupa 137 GB y está pensado para ejecutarse con Python 3.10, PyTorch 2.7 con CUDA y una GPU con aproximadamente 20 GB libres.

La información publicada es escasa: no se detallan parámetros exactos, contexto, idiomas ni resultados de benchmarks. El repositorio se distribuye bajo licencia "other" derivada de NVIDIA Cosmos-Predict2-2B-Video2World, por lo que su uso y redistribución quedan sujetos a los términos del modelo base. Es un artefacto de investigación orientado a reproducir experimentos de manipulación robótica, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World-action model derivado de un modelo de difusión de vídeo (Cosmos-Predict2-2B-Video2World) |
| Parámetros totales | no disponible (modelo base de 2B según su nombre) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (derivada de NVIDIA Cosmos-Predict2-2B-Video2World) |
| Formato de pesos | no disponible (checkpoints de PyTorch; el repo contiene código `shim/` y wrappers) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Cosmos-Predict2-2B-Video2World, un modelo de difusión para generación de vídeo condicionada por imagen y texto, y se adapta mediante ajuste fino al paradigma REGEN para convertirlo en una política de acción. La interfaz documentada recibe dos imágenes y un estado de 7 dimensiones, y emite un chunk de 16x7 acciones; los wrappers `regen_policy_absolute.py` y `regen_policy_delta.py` implementan las variantes de acción absoluta y delta. Para las etapas de frutas y anillo se pasa un prompt de instrucción en lenguaje natural.

El entrenamiento se realizó de forma secuencial sobre tres conjuntos de datos privados: `stack_bowls_in_size_order_rc`, `place_fruits_on_plate_rc` y `place_ring_on_rod_rc`, lo que configura un escenario de aprendizaje continuo en el que el modelo se adapta a nuevas tareas sin olvidar por completo las anteriores. No se especifican en la información disponible el número de tokens, la composición exacta de los datasets, ni si se aplicaron técnicas de RLHF o DPO. La inferencia requiere sustituir `flash_attn` y `transformer_engine` por los shims incluidos en el repositorio, lo que sugiere dependencias específicas de bajo nivel para el entrenamiento y la ejecución.

## Capacidades

- Predicción de acciones robóticas: genera chunks de 16x7 acciones a partir de dos imágenes y un estado de 7 dimensiones.
- Control de un brazo Franka en tareas de manipulación: apilado de cuencos por tamaño, colocación de frutas en un plato y colocación de un anillo en una varilla.
- Condicionamiento por instrucción en lenguaje natural para las etapas de frutas y anillo (prompt pasado como `instruction`).
- Variantes de acción absoluta y delta mediante wrappers específicos.
- Aprendizaje continuo: checkpoints entrenados secuencialmente sobre tres tareas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni visión general más allá del uso como entrada de política.

## Casos de uso

- Reproducción de experimentos de manipulación robótica: el checkpoint permite replicar las tareas de apilado de cuencos y colocación de objetos con un Franka real, usando los wrappers y las guías de despliegue incluidas.
- Investigación en world-action models: sirve como referencia para estudiar cómo un modelo de difusión de vídeo preentrenado se adapta a políticas de control con ajuste fino.
- Estudio de aprendizaje continuo: los tres checkpoints secuenciales permiten analizar la retención y el olvido catastrófico entre tareas.
- Evaluación de estrategias de acción absoluta frente a delta: los dos wrappers permiten comparar ambos enfoques sobre el mismo modelo base.
- Desarrollo de pipelines de control con instrucciones en lenguaje natural: las etapas de frutas y anillo aceptan prompts, lo que facilita integrar el modelo en flujos donde la tarea se especifica textualmente.
- Base para ajuste fino en nuevas tareas de manipulación: al derivar de Cosmos-Predict2-2B-Video2World, puede servir como punto de partida para otros conjuntos de datos robóticos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB libres en GPU para la inferencia, según la model card.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU con al menos 20 GB libres (por ejemplo, A100, H100 o RTX 4090 en función de la memoria disponible).
- Cabe en GPU de consumo: sí, siempre que dispongan de unos 20 GB libres; no se detalla compatibilidad con GPUs de menor memoria.
- Opciones de despliegue: código REGEN (repositorio GitHub con commit `ccee162`), PyTorch 2.7 con CUDA, Python 3.10, y los shims incluidos en `shim/` para sustituir `flash_attn` y `transformer_engine`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-robot Franka checkpoints | no disponible (base 2B) | no disponible | no disponible | other | Hugging Face |
| nvidia/Cosmos-Predict2-2B-Video2World | 2B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| REGEN (código de referencia) | no disponible | no disponible | no disponible | no disponible | GitHub |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La información publicada es muy limitada: no se detallan parámetros, contexto, idiomas ni resultados de evaluación.
- El modelo está entrenado para tres tareas concretas de manipulación con un Franka; su generalización a otras tareas u otros robots no está documentada.
- Los conjuntos de datos de entrenamiento son privados, lo que dificulta la reproducibilidad completa.
- La licencia "other" derivada de NVIDIA Cosmos-Predict2-2B-Video2World impone condiciones adicionales; es necesario revisar los términos del modelo base antes de cualquier uso comercial o redistribución.
- Requiere dependencias específicas (shims para `flash_attn` y `transformer_engine`) y una GPU con unos 20 GB libres, lo que limita su despliegue en entornos con menos recursos.
- No se documentan sesgos, riesgos de alucinación ni comportamientos fuera de distribución; al tratarse de un modelo de control robótico, los fallos pueden traducirse en acciones físicas incorrectas.
- No hay evidencia publicada de robustez ante cambios de iluminación, posiciones de objetos o variaciones del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoussefGhallab/real-franka-checkpoints
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2-2B-Video2World
- Código REGEN: https://github.com/ManishGovind/REGEN
- Dataset de apilado de cuencos: https://huggingface.co/datasets/YoussefGhallab/stack_bowls_in_size_order_rc
- Dataset de frutas en plato: https://huggingface.co/datasets/YoussefGhallab/place_fruits_on_plate_rc
- Dataset de anillo en varilla: https://huggingface.co/datasets/YoussefGhallab/place_ring_on_rod_rc
