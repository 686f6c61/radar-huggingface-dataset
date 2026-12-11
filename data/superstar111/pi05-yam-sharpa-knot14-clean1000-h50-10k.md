# Superstar111/pi05-yam-sharpa-knot14-clean1000-h50-10k

## Resumen

π0.5 two-arm knot student es un checkpoint de política robótica derivado de π0.5, el modelo vision-language-action (VLA) de Physical Intelligence, ajustado mediante el framework openpi. Lo publica el usuario Superstar111 en Hugging Face y está especializado en una única tarea: atar un nudo corredizo (overhand knot) con una cuerda que parte de una posición en arco sobre la mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total).

El modelo parte de `pi05_base` y se ha entrenado en dos tramos hasta sumar 10.000 pasos, con un horizonte de acción de 50 pasos a 10 Hz y un ancho de acción de 56 (las proyecciones de acción del modelo base se ampliaron de 32 a 56). El checkpoint corresponde al final del segundo tramo (paso 3.999 de 4.000) con la tasa de aprendizaje ya decaída.

Es relevante como ejemplo de ajuste fino de un VLA open source sobre una tarea de manipulación diestra de alta complejidad (cuerda deformable, dos brazos, manos de 56 articulaciones), pero conviene subrayar que solo se ha entrenado y evaluado en simulación: no se ha ejecutado en un robot real. El resultado declarado en simulación es de 0 nudos reales de 33 inicios evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, transformer multimodal con entrada de estado discreta y cabeza de acciones por chunks |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreta limitada a 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (comando de tarea en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible (sujeta a los términos de openpi y del modelo base `pi05_base`) |
| Formato de pesos | parámetros openpi (checkpoint JAX/Flax con `norm_stats.json` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π0.5, un VLA que combina un backbone vision-language con una cabeza de predicción de acciones por chunks. En esta configuración (`pi05_knot_h50`) se usa entrada de estado discreta con un máximo de 512 tokens, horizonte de acción de 50 pasos a 10 Hz y ancho de acción de 56 (las proyecciones de acción del modelo base se ensancharon de 32 a 56 conservando sus valores). El entrenamiento emplea AdamW con recorte de gradiente a 1.0, EMA de 0.999, aumento de imagen por defecto de openpi y batch de 64.

Los datos son 1.000 trayectorias simuladas exitosas de la tarea. 300 las generó un agente de codificación autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, sin vídeos humanos; las otras 700 se recogieron después con el controlador final de ese agente sobre nuevos inicios de cuerda y se aceptaron con la misma comprobación de nudo. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas, con ambos robots y la cuerda con path tracing sobre fotografías de la mesa del laboratorio, en tres vistas (cámara de cabeza y una cámara en cada muñeca), a 284 x 160 píxeles en JPEG calidad 95. En total, 959.714 filas de entrenamiento, cada una con un chunk de 50 filas de objetivos articulares.

El entrenamiento se organizó en dos tramos: el primero de 6.000 pasos desde `pi05_base` con tasa de 5e-5 a 5e-6 y 500 pasos de warm-up en 4 H200; el segundo de 4.000 pasos desde el paso 5.999 del primero, con tasa de 3e-5 a 3e-6 y 200 pasos de warm-up, también en 4 H200. No se menciona RLHF ni DPO.

## Capacidades

- Generación de acciones motoras para dos brazos YAM con manos Sharpa Wave (56 articulaciones) a partir de observaciones visuales y de estado.
- Ejecución de una tarea de manipulación de cuerda deformable: atar un nudo corredizo desde una posición en arco.
- Control en bucle cerrado con consulta de la política cada 50 pasos y ejecución de los 50 pasos predichos a 10 Hz.
- Seguimiento de un comando de tarea único para todo el episodio ("tie an overhand knot in the rope").
- Procesamiento de tres vistas de cámara simultáneas (cabeza y dos muñecas).
- Entrada de estado discreta limitada a 512 tokens.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación diestra de cuerda deformable: el checkpoint sirve como punto de partida para estudiar el ajuste fino de VLAs sobre tareas de nudos, comparando configuraciones de datos y horizontes de acción.
- Reproducción de experimentos en simulación: con MuJoCo-Warp y el protocolo descrito se puede replicar la evaluación sobre los 50 inicios fijos y medir la tasa de nudos reales.
- Base para ajuste fino con datos propios: al derivar de `pi05_base` y usar openpi, se puede continuar el entrenamiento con nuevas trayectorias o nuevos inicios de cuerda.
- Estudio de generación automática de datos: el pipeline de 300 trayectorias generadas por un agente de codificación y 700 recogidas con su controlador sirve de referencia para metodologías de recogida de datos sin vídeos humanos.
- Prueba de configuraciones de horizonte de acción: el valor `h50` y el ancho de acción 56 permiten evaluar el efecto del chunking en tareas de contacto prolongado.
- Análisis de robustez a condiciones iniciales: los 50 inicios de evaluación distintos de los de entrenamiento permiten medir la generalización a configuraciones nuevas de la cuerda.
- Docencia y divulgación: ejemplo reproducible de ajuste fino de un VLA open source con resultados cuantificados en simulación.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Nudos reales en simulación | 0 de 33 inicios evaluados (de 50 en cola; 17 no evaluados) |
| Protocolo | Bucle cerrado en MuJoCo-Warp, 50 inicios fijos, consulta cada 50 pasos, máximo 2.000 pasos (200 s) a 10 Hz |
| Criterio de nudo real | Nudo corredizo mantenido en los últimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final y que el inicio no fuera ya un nudo |
| Fecha de los resultados | 10 de diciembre de 2026 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU recomendadas: el entrenamiento se realizó en 4 H200; para inferencia no se especifica.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: openpi (framework oficial del modelo base); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un VLA de este tipo.
- Latencia y throughput: no disponibles; el control opera a 10 Hz con consultas cada 50 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | no disponible | Nudo corredizo con dos brazos y manos de 56 articulaciones, solo simulación | no disponible (sujeta a openpi) | Hugging Face, 0 descargas |
| `pi05_base` (Physical Intelligence) | no disponible | no disponible | VLA generalista base | términos de openpi | openpi |
| Otros checkpoints openpi de la comunidad | no disponible | no disponible | Tareas diversas de manipulación | según autor | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo entrenado y evaluado en simulación: no se ha ejecutado en un robot real, por lo que el comportamiento en hardware físico es desconocido.
- Resultado declarado de 0 nudos reales de 33 inicios evaluados; 17 de los 50 inicios en cola no se evaluaron, lo que limita la fiabilidad de la métrica.
- Tarea única y altamente especializada: no es un modelo generalista; fuera de la tarea de nudos no cabe esperar un comportamiento útil.
- Dependencia de un montaje concreto: dos brazos YAM y manos Sharpa Wave con 56 articulaciones; la cámara de la muñeca izquierda se colocó en la imagen especular de la derecha y no se ha medido en un robot.
- Dependencia del renderizado de entrenamiento: las imágenes se generaron con el mismo código que renderiza las vistas de evaluación, lo que puede inflar el rendimiento aparente respecto a cámaras reales.
- Licencia no disponible explícitamente: el uso comercial queda sujeto a los términos de openpi y del modelo base `pi05_base`, que deben consultarse.
- Riesgo de alucinación y de acciones no seguras: como política de control, puede generar trayectorias inválidas o peligrosas; requiere límites de seguridad externos en cualquier despliegue físico.
- Idiomas: solo se documenta un comando en inglés; no hay soporte multilingüe declarado.
- Sesgos: no documentados; los datos provienen de un único montaje de laboratorio y de un controlador generado automáticamente, lo que puede introducir sesgos hacia esas condiciones.
- Repositorio sin descargas ni likes y con licencia e idiomas sin especificar: madurez y mantenimiento inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean1000-h50-10k
- openpi (framework): https://github.com/Physical-Intelligence/openpi
- Modelo base `pi05_base` (Physical Intelligence): no disponible como enlace directo en la información proporcionada
