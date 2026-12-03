# pinklab-art/pl2m-moving-groot-demos-only

## Resumen

pl2m-moving-groot-demos-only es una política visión-lenguaje-acción (VLA) para el robot bimanual móvil PL-2 M de PinkLab, equipado con dos brazos OpenArm v2 de 7 grados de libertad. El modelo resuelve una tarea concreta de manipulación: retirar cajas de medicamentos de una cesta, pasarlas por un escáner de códigos de barras y depositarlas en otra cesta, guiándose por una señal visual dibujada sobre la imagen de la cámara superior que indica las ranuras de recogida y de depósito.

Se trata de un ajuste fino del modelo base nvidia/GR00T-N1.7-3B (3.144 millones de parámetros), cuyo backbone es nvidia/Cosmos-Reason2-2B. La arquitectura combina una torre de visión-lenguaje congelada con una cabeza de acción de tipo diffusion, entrenada exclusivamente con 1.000 episodios de demostraciones teleoperadas (943.947 fotogramas a 30 fps). Es la variante base de la familia: no incorpora correcciones procedentes de rollouts posteriores.

El modelo es relevante porque documenta un flujo completo de ajuste de un VLA de referencia (GR00T) sobre un robot bimanual real, con datos, código de entrenamiento y utilidades de preprocesado publicados. Su licencia deriva de la NVIDIA Open Model License y el despliegue se realiza a través de la librería lerobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): backbone vision-lenguaje Cosmos-Reason2-2B congelado + projector + cabeza de acción diffusion |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ejecución medida en bf16) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (modelo); predict.py Apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/GR00T-N1.7-3B entrenado desde la base, no reanudado. GR00T combina un backbone de visión-lenguaje (Cosmos-Reason2-2B) que interpreta las imágenes de cámara y la instrucción de tarea, un projector que adapta las representaciones y una cabeza de acción de tipo diffusion que genera los comandos motores. En este ajuste se entrenaron únicamente el projector, la cabeza de acción diffusion y las capas de normalización del bloque visión-lenguaje; la torre de visión y el LLM permanecieron congelados.

El entrenamiento usó 1.000 episodios (943.947 fotogramas a 30 fps) de demostraciones teleoperadas, sin rollouts de la política. Se ejecutaron 120.000 pasos con batch global de 96, learning rate de 1e-4 con 5 % de warmup y weight decay de 1e-5, en una NVIDIA H200 durante aproximadamente 21 horas (23-24 de octubre de 2026). La generación de acciones es estocástica (muestreo desde ruido), por lo que la salida varía ligeramente entre ejecuciones. Un requisito técnico destacable es que las imágenes de entrada deben pasar por el enmascarador de observaciones y el módulo de señalización de ranuras; los fotogramas en bruto producen comportamientos erróneos sin emitir ningún error.

## Capacidades

- Generación de trayectorias de acción para control bimanual: produce fragmentos (chunks) de 40 × 16 objetivos articulares absolutos a 30 Hz (16 posiciones articulares, brazo derecho primero).
- Percepción multi-cámara: consume tres flujos de imagen (top, right_gripper, left_gripper).
- Interpretación de instrucciones de tarea en formato corto (la tarea usada es "v1").
- Seguimiento de señales visuales superpuestas: la imagen superior lleva una marca dibujada que indica la ranura de recogida y la de depósito.
- Manipulación bimanual coordinada: dos brazos de 7 grados de libertad más pinzas.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso genérico o modo thinking: no disponible como capacidad expuesta; el backbone Cosmos-Reason2 no se usa aquí para diálogo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación y manipulación de cajas en almacén farmacéutico: el modelo recoge cajas de medicamentos de una cesta, las pasa por un escáner y las deposita en otra, una a una, usando la señal visual de ranuras para decidir origen y destino.
- Automatización de líneas de verificación con escáner: integrado en una celda con lector de códigos de barras, el VLA coloca cada caja frente al escáner antes de depositarla, lo que permite registrar lecturas sin intervención humana.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible (demostraciones únicamente) para comparar contra variantes con correcciones de rollouts, como pl2m-moving-groot.
- Desarrollo de políticas bimanuales sobre GR00T: el repositorio de entrenamiento (pl2m-training) y la configuración de experimento permiten reutilizar el pipeline para otras tareas del mismo robot.
- Validación de despliegue en hardware embebido: el modelo se ha medido en una Jetson AGX Thor en bf16, lo que lo hace adecuado para probar inferencia en plataformas de borde con robot real.
- Benchmark interno de precisión de seguimiento: con el script predict.py se puede comparar la predicción contra la trayectoria grabada (error medio de 0,0202 rad en brazos y 0,0015 en pinzas sobre 40 pasos en el episodio 0, fotograma 300).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento publicado es una medición de error de seguimiento sobre una trayectoria grabada:

| Metrica | Valor | Condiciones |
|---|---|---|
| Error medio brazos | 0,0202 rad | Jetson AGX Thor, bf16, episodio 0, fotograma 300, 40 pasos |
| Error medio pinzas | 0,0015 | mismas condiciones |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3.144 millones de parámetros en bf16 el peso ronda los 6,3 GB, más el estado de inferencia y los tres flujos de cámara.
- GPU recomendadas: NVIDIA H200 para entrenamiento (1 unidad, ~21 h); Jetson AGX Thor validada para inferencia en borde.
- GPU de consumo: no se ha documentado su ejecución en GPU consumer; no disponible.
- Opciones de despliegue: librería lerobot 0.6.0 con extras groot (transformers 5.5.x) y script predict.py; requiere autenticación en Hugging Face porque el backbone nvidia/Cosmos-Reason2-2B está restringido (gated).
- Latencia y throughput: no disponibles; la salida es un chunk de 40 × 16 a 30 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| pl2m-moving-groot-demos-only | 3.144 M | no disponible | 1.000 episodios teleoperados | NVIDIA Open Model License | Línea base sin correcciones de rollouts |
| pinklab-art/pl2m-moving-groot | mismo backbone | no disponible | demostraciones + correcciones de rollouts | NVIDIA Open Model License | Variante mejorada de la misma familia |
| nvidia/GR00T-N1.7-3B | 3.144 M | no disponible | preentrenamiento general de robótica | NVIDIA Open Model License | Modelo base sin ajuste a la tarea PL-2 M |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con fotogramas preprocesados: es obligatorio aplicar el enmascarador de observaciones (best.pt, masker.json) y la señalización de ranuras (cue.json); con imágenes en bruto el modelo actúa mal sin lanzar ningún error.
- Está especializado en una única tarea ("v1") y un único robot (PL-2 M); no es un modelo generalista.
- Entrenado solo con demostraciones teleoperadas, sin correcciones de rollouts, por lo que es previsible un peor comportamiento ante estados fuera de distribución que la variante pl2m-moving-groot.
- La generación de acciones es estocástica: los resultados varían entre ejecuciones.
- El backbone Cosmos-Reason2-2B está restringido en Hugging Face y requiere inicio de sesión para descargarse.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos antes de un uso comercial; predict.py se distribuye aparte bajo Apache-2.0.
- Idiomas soportados y sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación en el sentido de acciones no válidas fuera del dominio de entrenamiento: no cuantificado en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinklab-art/pl2m-moving-groot-demos-only
- Variante con correcciones de rollouts: https://huggingface.co/pinklab-art/pl2m-moving-groot
- Dataset de entrenamiento: https://huggingface.co/datasets/pinklab-art/pl2m-moving-masked
- Código de entrenamiento: https://huggingface.co/pinklab-art/pl2m-training
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone vision-lenguaje: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
