# SJTU-DENG-Lab/CoDance-robo

## Resumen

CoDance-robo es un modelo de generación de vídeo condicionado por imagen (image-to-video) especializado en robótica y razonamiento físico, desarrollado por el laboratorio SJTU-DENG-Lab de la Shanghai Jiao Tong University en colaboración con la Huazhong University of Science and Technology, la East China Normal University y la Hong Kong Polytechnic University. Parte del modelo base nvidia/Cosmos3-Nano y se entrena mediante CoDanceRL, un esquema de aprendizaje por refuerzo acoplado que ajusta conjuntamente un razonador visión-lenguaje y un generador de vídeo usando como señal la continuación filmada de una escena real. Dada una imagen inicial y una instrucción textual, el modelo genera un vídeo del robot ejecutando la acción descrita.

El modelo resuelve el problema de la coherencia física y la fidelidad de trayectorias en la generación de vídeo para robótica: en lugar de limitarse a un ajuste supervisado sobre pares imagen-instrucción, emplea recompensas basadas en regiones de movimiento y trayectorias de puntos comparadas con la grabación real. Con 15.750.057.456 parámetros (aproximadamente 15,75 mil millones) y un repositorio de 48,8 GB en formato safetensors, se distribuye a través de la librería diffusers.

Su relevancia actual radica en que mejora de forma medible al modelo base en el benchmark RBench de generación de vídeo encarnado (67,9 frente a 58,7 de Cosmos3-Nano), con un salto especialmente marcado en la categoría de manipulación (de 48,5 a 67,2). Las características congeladas del modelo también pueden guiar un controlador específico de tarea, lo que lo hace útil tanto para síntesis de datos como para planificación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (image-to-video) sobre base Cosmos3-Nano, con razonador visión-lenguaje acoplado |
| Parametros totales | 15.750.057.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (incluye shard indices y base_encoder.safetensors) |

## Arquitectura y entrenamiento

CoDance-robo se construye sobre nvidia/Cosmos3-Nano, un modelo de generación de vídeo, y añade un razonador visión-lenguaje que opera de forma acoplada con el generador. El entrenamiento, denominado CoDanceRL, muestrea varias descripciones de lo que podría ocurrir tras un fotograma dado y genera varios vídeos para cada descripción. Cada vídeo se compara con la continuación grabada real mediante regiones de movimiento y trayectorias de puntos. Las diferencias entre vídeos generados para una misma descripción proporcionan la señal que guía al generador, mientras que la recompensa media por descripción guía al razonador. Se trata, por tanto, de un esquema de aprendizaje por refuerzo que alinea el razonamiento físico con la generación de vídeo, no de un simple ajuste supervisado.

La innovación principal es ese acoplamiento bidireccional entre razonador y generador mediante recompensas derivadas de movimiento real filmado, en lugar de preferencias humanas o métricas puramente perceptuales. El repositorio incluye los índices de fragmentos (shards) y un fichero `base_encoder.safetensors`; para el despliegue es necesario descargar la configuración y el tokenizador de Cosmos3-Nano y colocar los pesos de CoDance-robo en el mismo directorio. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Generación de vídeo a partir de una imagen inicial y una instrucción textual (image-to-video).
- Razonamiento físico: predice y representa la evolución de eventos físicos (caída de dominós, manipulación de objetos, plegado de tela).
- Generación de interacciones robot-objeto en múltiples morfologías (robots manipuladores, cuadrúpedos).
- Razonador visión-lenguaje acoplado que describe lo que puede ocurrir tras un fotograma.
- Extracción de características congeladas para guiar un controlador específico de tarea.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el razonador interno opera en un paso de descripción.
- Capacidades multilingües: no disponible.
- Capacidades especiales: alineación de razonamiento físico y generación de vídeo mediante RL acoplado.

## Casos de uso

- Síntesis de datos de entrenamiento para robótica: generar vídeos realistas de un robot ejecutando tareas a partir de una sola imagen y una instrucción, ampliando datasets de imitación sin necesidad de grabaciones adicionales.
- Planificación de manipulación: usar las características congeladas del modelo para guiar un controlador específico de tarea en entornos donde se requiere anticipar la evolución física de los objetos.
- Evaluación de políticas robóticas: generar rollouts visuales de una política candidata y compararlos con la dinámica esperada para detectar fallos antes del despliegue en hardware.
- Simulación de eventos físicos: producir secuencias de fenómenos como cadenas de dominós o plegado de tela para validar modelos físicos o entrenar perceptores.
- Robótica con cuadrúpedos: generar vídeos de marcha y locomoción para estudiar la coherencia de movimiento en morfologías distintas de los manipuladores.
- Prototipado rápido en investigación: disponer de una línea base de generación de vídeo encarnado con pesos abiertos para comparar métodos de RL acoplado frente a ajuste supervisado.

## Benchmarks y rendimiento

Resultados en RBench (generación de vídeo encarnado; 650 pares imagen-instrucción, 50 por categoría de tarea y 100 por morfología de robot; media de nueve categorías):

| Categoría RBench | Cosmos3-Nano | Cosmos3-Nano + SFT | PF-Cosmos | Seedance 2.0 | CoDance-robo |
|---|---:|---:|---:|---:|---:|
| **Media** | 58,7 | 61,5 | 63,8 | 66,3 | **67,9** |
| Manipulación | 48,5 | 62,7 | 58,9 | 63,4 | **67,2** |
| Espacial | 57,1 | 53,6 | 69,7 | 59,0 | **72,6** |
| Multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo detalla las categorías de manipulación y espacial, además de la media; el resto de categorías no está disponible. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 15,75 mil millones de parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 31-32 GB solo para los pesos, más memoria para activaciones y el codificador de vídeo.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, se necesitan GPU de clase profesional (A100, H100) para inferencia en precisión nativa.
- ¿Cabe en GPU de consumo? No disponible de forma confirmada; en cuantizaciones de 8 bits o 4 bits podría aproximarse a GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: la model card indica el uso de la librería diffusers y la descarga vía huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RBench (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoDance-robo | 15,75 B | no disponible | 67,9 | OpenMDW-1.1 | Hugging Face (SJTU-DENG-Lab) |
| Cosmos3-Nano | no disponible | no disponible | 58,7 | no disponible | Hugging Face (nvidia) |
| PF-Cosmos | no disponible | no disponible | 63,8 | no disponible | no disponible |
| Seedance 2.0 | no disponible | no disponible | 66,3 | no disponible | no disponible |

Los modelos comparables de la misma categoría (generación de vídeo encarnado) son Cosmos3-Nano, PF-Cosmos y Seedance 2.0, según los datos de RBench de la model card. No se dispone de parámetros, contexto ni licencia de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: al ser un generador de vídeo condicionado, puede producir evoluciones físicamente plausibles pero incorrectas; la evaluación RBench mide fidelidad, pero no elimina el riesgo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el uso está orientado a instrucciones y escenas de robótica.
- Restricciones de licencia: los pesos se distribuyen bajo OpenMDW-1.1, etiquetada como "other" en Hugging Face; es necesario revisar el fichero LICENSE del repositorio antes de un uso comercial. El modelo base Cosmos3-Nano puede imponer condiciones adicionales.
- El repositorio GitHub asociado aparece con acceso restringido ("access required"), lo que puede limitar la reproducibilidad del pipeline de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- Para el despliegue es imprescindible combinar los pesos con la configuración y el tokenizador de Cosmos3-Nano; no es un paquete autónomo.
- No hay datos publicados sobre latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DENG-Lab/CoDance-robo
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia de pesos: https://huggingface.co/SJTU-DENG-Lab/CoDance-robo/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2611.36916
- Página del proyecto: https://alexhu-1215.github.io/CoDance-Page/
- Método en la página del proyecto: https://alexhu-1215.github.io/CoDance-Page/#method
- Repositorio GitHub (acceso restringido): https://github.com/AlexHu-1215/CoDance
- Colección CoDance: https://huggingface.co/collections/SJTU-DENG-Lab/codance
- Dataset RBench: https://huggingface.co/datasets/DAGroup-PKU/RBench
