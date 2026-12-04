# pinklab-art/pl2m-moving-groot-rollouts1x

## Resumen

pl2m-moving-groot-rollouts1x es una política visión-lenguaje-acción (VLA) desarrollada por pinklab-art para el robot bimanual móvil PL-2 M de PinkLab, equipado con dos brazos OpenArm v2 de 7 grados de libertad. El modelo resuelve una tarea concreta de manipulación: retirar cajas de medicamentos de una cesta, pasarlas por un escáner de códigos de barras y depositarlas en otra cesta, guiándose por una señal visual dibujada sobre la imagen de la cámara superior que indica la ranura de origen y la de destino.

Se trata de un fine-tune de nvidia/GR00T-N1.7-3B, un modelo de 3.144.016.000 parámetros construido sobre el backbone nvidia/Cosmos-Reason2-2B, con una cabeza de acción de tipo difusión que genera chunks de 40 pasos de 16 objetivos articulares absolutos a 30 Hz. El entrenamiento parte del modelo base (no de un checkpoint reanudado) y congela la visión y el LLM, ajustando únicamente el proyector, la cabeza de acción y las capas de normalización del bloque visión-lenguaje.

Su relevancia radica en que es el par A/B de pinklab-art/pl2m-moving-groot: ambos se entrenaron simultáneamente desde la misma base y con las mismas demostraciones, y este incorpora los segmentos de toma de control humana procedentes de rollouts de política una sola vez en lugar de tres. Esto permite aislar el efecto de la proporción de datos de corrección humana en el rendimiento final de la política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en nvidia/GR00T-N1.7-3B, con backbone nvidia/Cosmos-Reason2-2B y cabeza de acción de difusión |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona ejecución en bf16) |
| Idiomas soportados | no disponible (la tarea se define con el identificador `"v1"`) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Dataset de entrenamiento | pinklab-art/pl2m-moving-masked |
| Entradas | 3 cámaras (`top`, `right_gripper`, `left_gripper`) + 16 posiciones articulares |
| Salidas | chunk de 40 × 16 objetivos articulares absolutos a 30 Hz |
| Tamano del repo | 12,6 GB |
| Descargas | 34 |
| Fecha de creacion | 2026-12-01 |

## Arquitectura y entrenamiento

La política sigue la arquitectura GR00T N1.7: un backbone visión-lenguaje Cosmos-Reason2-2B que procesa las imágenes de tres cámaras y la instrucción de tarea, un proyector que conecta esa representación con una cabeza de acción generativa de tipo difusión, y un decodificador que muestrea chunks de 40 pasos con 16 objetivos articulares absolutos a 30 Hz. La generación es estocástica (el chunk se muestrea desde ruido), por lo que las predicciones varían ligeramente entre ejecuciones.

El entrenamiento se realizó con 1.342 episodios y 1.083.260 fotogramas a 30 fps: 1.000 demostraciones teleoperadas más 342 segmentos de toma de control humana extraídos de rollouts de política, sin repetir. Se ejecutaron 130.000 pasos con batch global de 96, learning rate de 1e-4 con 5 % de warmup y weight decay de 1e-5, sobre una única NVIDIA H200 durante aproximadamente 23 horas (2-3 de noviembre de 2026). Solo se ajustaron el proyector, la cabeza de acción de difusión y las capas de normalización del bloque visión-lenguaje; la torre de visión y el LLM permanecieron congelados. El código de entrenamiento está en pinklab-art/pl2m-training (`scripts/train.py --policy groot`) y la configuración exacta en `experiment_cfg/` del repositorio.

Un detalle crítico de diseño es que el modelo opera sobre fotogramas procesados: un enmascarador de observación (`best.pt`, `masker.json`) pinta de negro todo excepto los objetos, cestas, brazos, pinzas y escáner, y la imagen superior lleva resaltadas las ranuras de recogida y depósito (`cue.json`). Los fotogramas del dataset pinklab-art/pl2m-moving-masked ya incluyen ambos procesamientos.

## Capacidades

- Generación de acciones motoras bimanuales: produce chunks de 40 × 16 objetivos articulares absolutos a 30 Hz para dos brazos de 7 grados de libertad más pinzas.
- Manipulación guiada por señal visual: interpreta la marca dibujada sobre la cámara superior que indica la ranura de origen y la de destino.
- Percepción multi-cámara: consume simultáneamente las vistas `top`, `right_gripper` y `left_gripper`.
- Ejecución de una secuencia de tarea compuesta: recogida de caja, paso por escáner de códigos de barras y depósito en cesta.
- Aprendizaje por imitación con corrección humana: incorpora segmentos de toma de control humana de rollouts para corregir modos de fallo.
- Condicionamiento por identificador de tarea (`"v1"`), sin indicación de soporte multilingüe ni de instrucciones en lenguaje natural libre.
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, visión general, audio ni modo de pensamiento.

## Casos de uso

- Clasificación automatizada de medicamentos en almacén: el modelo retira cada caja de una cesta de entrada, la pasa por el escáner y la deposita en la cesta de salida, sustituyendo la manipulación manual repetitiva en una estación de clasificación.
- Verificación de lectura de códigos de barras en línea: al integrar la política en una celda con escáner fijo, cada caja se presenta de forma consistente frente al lector, lo que reduce lecturas fallidas frente a la presentación manual variable.
- Generación de datos de corrección para reentrenamiento: los segmentos de toma de control humana registrados durante los rollouts de esta política alimentan el dataset de la variante hermana, cerrando un ciclo de mejora iterativa.
- Estudio controlado de proporciones de datos de intervención: al ser el par A/B de pl2m-moving-groot (rollouts ×1 frente a ×3), permite medir el impacto de repetir los segmentos de corrección humana en el éxito de la tarea.
- Despliegue en robot móvil con cómputo embebido: la model card reporta inferencia en bf16 sobre Jetson AGX Thor, lo que habilita su uso en la propia plataforma PL-2 M sin servidor externo.
- Validación de pipelines de política VLA en lerobot: sirve como referencia reproducible (versión fijada `lerobot[groot]==0.6.0`, transformers 5.5.x) para probar integraciones de GR00T con el stack de LeRobot.
- Pruebas de robustez de percepción enmascarada: permite evaluar cómo afecta al comportamiento la calidad del enmascarador y de las señales de ranura, útil para equipos que replican el pipeline en otros robots bimanuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta una medición de error de predicción sobre el episodio 0, fotograma 300, del dataset enmascarado, ejecutada en bf16 sobre Jetson AGX Thor:

| Metrica | Valor |
|---|---|
| Chunk generado | (40, 16) |
| Error medio absoluto en brazos (40 pasos) | 0,0169 rad |
| Error medio absoluto en pinzas (40 pasos) | 0,0011 |
| Tarea | `"v1"` |

GR00T muestrea el chunk desde ruido, por lo que esta cifra varía ligeramente entre ejecuciones. No se proporcionan tasas de éxito de la tarea ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible de forma explícita; con 3.144 millones de parámetros, los pesos en bf16 ocupan aproximadamente 6,3 GB, a lo que hay que sumar el estado de inferencia y los búferes de las tres cámaras.
- GPU recomendadas: la model card valida el modelo en NVIDIA Jetson AGX Thor; para entrenamiento se usó una NVIDIA H200 durante unas 23 horas.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos sería plausible en GPUs con 12-16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: pila lerobot con `lerobot[groot]==0.6.0` y transformers 5.5.x; script `predict.py` incluido en el repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Requisito de acceso: el backbone nvidia/Cosmos-Reason2-2B está restringido (gated), por lo que es necesario `huggingface-cli login` con una cuenta autorizada.
- Latencia y throughput: no disponibles; solo se indica la frecuencia de control de 30 Hz del chunk de acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl2m-moving-groot-rollouts1x | 3.144 M | no disponible | VLA bimanual, fine-tune de GR00T N1.7 | NVIDIA Open Model License | Hugging Face, 34 descargas |
| pinklab-art/pl2m-moving-groot | no disponible (mismo base) | no disponible | VLA bimanual, par A/B con rollouts ×3 | NVIDIA Open Model License | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3.000 M (aproximado por nombre) | no disponible | VLA base generalista | NVIDIA Open Model License | Hugging Face (gated) |

La comparación con modelos de otras familias (por ejemplo, políticas VLA de otros fabricantes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del preprocesado: si se alimentan fotogramas en bruto sin el enmascarador ni las señales de ranura, la política actúa de forma incorrecta sin emitir ningún error.
- Especialización extrema: está entrenada para una única tarea (`"v1"`) sobre un robot concreto (PL-2 M con brazos OpenArm v2); no se documenta generalización a otras tareas, objetos o morfologías.
- Estocasticidad inherente: el muestreo del chunk desde ruido produce variación entre ejecuciones, lo que complica la reproducibilidad exacta.
- Riesgo de alucinación motora: no se reportan tasas de éxito ni análisis de modos de fallo; en producción debe preverse supervisión y parada de seguridad.
- Idiomas: no disponible; la interfaz de tarea es un identificador corto, no lenguaje natural libre.
- Licencia: NVIDIA Open Model License, con términos que se aplican en cascada desde GR00T-N1.7-3B y Cosmos-Reason2-2B; debe revisarse antes de uso comercial. `predict.py` es Apache-2.0.
- Acceso restringido al backbone: requiere autenticación y aceptación de condiciones en Hugging Face.
- Sesgos: no se documenta ningún análisis de sesgos; el dataset es una colección propia de 1.342 episodios en un entorno controlado.
- Madurez: 34 descargas y cero likes en el momento de la consulta, con fecha de creación muy reciente; no hay evidencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinklab-art/pl2m-moving-groot-rollouts1x
- Variante hermana (rollouts ×3): https://huggingface.co/pinklab-art/pl2m-moving-groot
- Dataset de entrenamiento: https://huggingface.co/datasets/pinklab-art/pl2m-moving-masked
- Código de entrenamiento: https://huggingface.co/pinklab-art/pl2m-training
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone del modelo base: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
