# pinklab-art/pl2m-sort-v1-groot

## Resumen

pl2m-sort-v1-groot es una política vision-language-action (VLA) obtenida por fine-tuning del modelo base nvidia/GR00T-N1.7-3B, desarrollada por pinklab-art para el robot móvil bimanual PL-2 M de PinkLab (dos brazos OpenArm v2 de 7 grados de libertad sobre una plataforma elevadora). El modelo resuelve una tarea concreta de clasificación de objetos: recibe imágenes de tres cámaras y el estado articular del robot, y emite trayectorias de acción absolutas para ambos brazos, ambas pinzas y el eje de elevación.

Se trata de un modelo de 3.144.016.000 parámetros (aproximadamente 3,1 mil millones) publicado en formato safetensors dentro de la librería lerobot, con un repositorio de 12,6 GB. Su relevancia radica en que demuestra el flujo completo de especialización de un modelo fundacional de robótica de NVIDIA (cuyo backbone lingüístico-visual es nvidia/Cosmos-Reason2-2B) hacia una tarea física concreta mediante entrenamiento supervisado sobre datos de teleoperación.

Es un modelo de nicho, con 35 descargas y sin likes en el momento de la consulta, pensado para reproducir y extender el pipeline de entrenamiento de PinkLab más que para uso general. La licencia es la NVIDIA Open Model License, que se hereda del modelo base y condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7, con backbone Cosmos-Reason2-2B y cabeza de acción por difusión |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la entrada es un conjunto fijo de cámaras, estado y una instrucción de una sola tarea) |
| Tipos de cuantizacion | no disponible (la model card solo reporta ejecución en bf16 sobre Jetson AGX Thor) |
| Idiomas soportados | no disponible (instrucción de tarea única: "v1") |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/GR00T-N1.7-3B, un VLA construido sobre el backbone vision-language nvidia/Cosmos-Reason2-2B al que se añade una cabeza de acción generativa por difusión. La política consume tres flujos de imagen RGB uint8 (cámara superior a 960×540 y dos cámaras de pinza a 960×600), un vector de estado de 17 dimensiones (7 articulaciones del brazo derecho, 1 de su pinza, 7 del brazo izquierdo, 1 de su pinza y 1 del elevador) y una instrucción de lenguaje de tarea única ("v1"). Produce un chunk de 40 pasos de 17 objetivos absolutos en el mismo orden que el estado, a 30 Hz.

El entrenamiento se realizó con el código de pinklab-art/pl2m-training (scripts/train.py --policy groot) sobre un conjunto con señal visual añadida de 400 episodios de clasificación (435.369 fotogramas a 30 fps), de los cuales 380 se usaron para entrenar y 20 para validación. Se ejecutaron 176.000 pasos (167.000 y una reanudación hasta 176.000) con batch global de 96, learning rate de 1e-4 con 5 % de warmup y weight decay de 1e-5, sobre una única NVIDIA H200 entre el 3 y el 6 de octubre de 2026. Solo se entrenaron el proyector, la cabeza de acción por difusión y la normalización de capas del componente vision-language; la torre de visión y el LLM permanecieron congelados. La model card no detalla si hubo RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Generación de acciones robóticas: emite chunks de 40 pasos × 17 dimensiones de objetivos absolutos a 30 Hz para control bimanual y de elevación.
- Percepción visual multi-cámara: integra simultáneamente una vista superior y dos vistas de pinza.
- Fusión de estado propioceptivo y lenguaje: combina el estado articular de 17 dimensiones con una instrucción textual de tarea.
- Control bimanual coordinado: maneja dos brazos de 7 grados de libertad y sus pinzas de forma conjunta.
- Control del eje de elevación: a diferencia de los modelos posteriores de clasificación de cajas del mismo autor, esta versión también acciona el elevador.
- Condicionamiento por señal visual: la política espera una marca dibujada en la imagen superior que indica el objetivo de clasificación.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso genérico, matemáticas ni generación de código; el modelo está especializado en una única tarea física.

## Casos de uso

- Reproducción del pipeline de entrenamiento: sirve como referencia para validar el flujo completo de fine-tuning de GR00T N1.7 con lerobot 0.6.0 sobre un robot bimanual, usando el script predict.py con el episodio y fotograma indicados.
- Clasificación de objetos con robot móvil bimanual: el modelo recoge y separa piezas usando ambos brazos y ajusta la altura del elevador, adecuado porque su espacio de acción incluye explícitamente el eje de elevación.
- Investigación en políticas VLA con backbone congelado: permite estudiar cuánto rendimiento se obtiene entrenando solo proyector, cabeza de difusión y normalización de capas, sin tocar visión ni LLM.
- Punto de partida para fine-tuning en tareas de clasificación propias: al estar publicado con su configuración en experiment_cfg/, se puede reutilizar como inicialización para nuevos conjuntos de datos de manipulación.
- Despliegue en robótica embebida: la model card reporta ejecución en bf16 sobre una Jetson AGX Thor, lo que lo hace candidato para inferencia en plataformas de borde con aceleración NVIDIA.
- Validación de stacks de teleoperación: el error medio reportado frente a las trayectorias grabadas (0,0084 rad en brazos y 0,0004 en pinzas sobre 40 pasos) permite comprobar la integración del hardware OpenArm v2 con el software de control.
- Docencia y demostraciones de VLA en robótica: útil para ilustrar el ciclo datos-teleoperación-entrenamiento-despliegue en un caso acotado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni métricas de manipulación tipo success rate) en la información disponible. La model card solo incluye una comprobación de pipeline medida en Jetson AGX Thor en bf16:

| Metrica | Valor |
|---|---|
| Chunk de salida | (40, 17) |
| Error medio absoluto en brazos (40 pasos) | 0,0084 rad |
| Error medio absoluto en pinzas (40 pasos) | 0,0004 |
| Tarea evaluada | 'v1' |

El propio autor advierte que esta cifra es una comprobación de que el pipeline funciona, no una evaluación: el conjunto de datos publicado contiene fotogramas en bruto, mientras que la política se entrenó con fotogramas que llevan dibujada la señal de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,1 mil millones de parámetros en bf16 el peso ronda los 6,3 GB, a los que hay que sumar activaciones y buffers de las tres cámaras.
- GPU recomendadas: la model card reporta ejecución en NVIDIA Jetson AGX Thor en bf16; el entrenamiento se hizo en una NVIDIA H200.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; dado el tamaño en bf16, cabría en tarjetas con 12 GB o más, pero no hay validación publicada.
- Opciones de despliegue: lerobot 0.6.0 con el extra groot (pip install "lerobot[groot]==0.6.0"), junto con opencv-python-headless y transformers 5.5.x; requiere autenticación en Hugging Face porque el backbone nvidia/Cosmos-Reason2-2B está restringido (gated).
- Latencia y throughput: no disponibles; solo se indica la frecuencia de salida de 30 Hz del chunk de acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl2m-sort-v1-groot | 3.144.016.000 | no disponible | Clasificación bimanual con elevación (PL-2 M) | NVIDIA Open Model License | Hugging Face, 35 descargas |
| nvidia/GR00T-N1.7-3B (base) | ~3 mil millones | no disponible | VLA fundacional generalista | NVIDIA Open Model License | Hugging Face (gated) |
| Modelos posteriores de clasificación de cajas de pinklab-art | no disponible | no disponible | Clasificación de cajas sin control del elevador | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de la señal visual: la política se entrenó con una marca dibujada en la imagen superior que indica el objetivo; los fotogramas con señal no están publicados, por lo que sobre imágenes en bruto no recibe la entrada para la que fue entrenada y su comportamiento se degrada.
- Tarea única: la instrucción de lenguaje es solo "v1"; no es un modelo generalista ni admite nuevas órdenes sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en el robot real ni benchmarks estandarizados; el único dato numérico es un error de reconstrucción sobre el propio conjunto de entrenamiento.
- Riesgo de sobreajuste al hardware: entrenado exclusivamente para el robot PL-2 M con brazos OpenArm v2; no es transferible directamente a otras cinemáticas.
- Idiomas: no se documenta soporte multilingüe; la única entrada textual es una etiqueta de tarea.
- Licencia: la NVIDIA Open Model License se hereda del modelo base y del backbone Cosmos-Reason2-2B; conviene revisar sus términos antes de cualquier uso comercial. El código predict.py es Apache-2.0, pero los pesos no.
- Backbone restringido: requiere iniciar sesión en Hugging Face y aceptar las condiciones de nvidia/Cosmos-Reason2-2B para poder descargar las dependencias.
- Sesgos y alucinación: no hay información sobre sesgos; en el contexto de un VLA, el equivalente al riesgo de alucinación es la generación de trayectorias no válidas o inseguras, sin mecanismos de seguridad documentados.
- Madurez: 35 descargas y ningún like indican un modelo de uso interno o experimental, sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinklab-art/pl2m-sort-v1-groot
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone vision-language: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/pinklab-art/pl2m-sort-v1-raw
- Código de entrenamiento: https://huggingface.co/pinklab-art/pl2m-training
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
