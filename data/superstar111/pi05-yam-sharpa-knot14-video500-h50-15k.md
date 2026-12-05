# Superstar111/pi05-yam-sharpa-knot14-video500-h50-15k

## Resumen

π0.5 two-arm knot student es una política vision-language-action (VLA) derivada de π0.5 y ajustada con la librería openpi de Physical Intelligence. El autor del repositorio es Superstar111 y el modelo está diseñado para una tarea única y muy concreta: atar un nudo de as de guía (overhand knot) con una cuerda que parte en forma de arco sobre la mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total). La tarea se ejecuta bajo una sola instrucción para todo el episodio: "tie an overhand knot in the rope".

El modelo parte de `pi05_base` y se ha entrenado durante 15.000 pasos con 500 trayectorias simuladas, un horizonte de acción de 50 pasos a 10 Hz y un ancho de acción de 56 (las proyecciones de acción del modelo base se ensancharon de 32 a 56 manteniendo los valores). El checkpoint publicado corresponde al paso 14.999 de 15.000, con la tasa de aprendizaje ya decaída.

Es relevante como ejemplo de ajuste fino de un VLA de propósito general a una tarea de manipulación diestra de alta precisión (nudos con cuerdas) en simulación. No obstante, su alcance es muy limitado: solo se ha evaluado en simulación MuJoCo-Warp, nunca en un robot real, y su tasa de éxito publicada es baja (4 nudos reales de 34 inicios evaluados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, transformer con entrada de estado discreta (máx. 512 tokens) y horizonte de acción 50 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreta limitada a 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos openpi en precisión de entrenamiento) |
| Idiomas soportados | no disponible (las instrucciones de la tarea están en inglés) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (directorio `checkpoint/params/`), con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π0.5, un VLA que combina un codificador visual, un modelo de lenguaje y una cabeza de acciones que predice chunks de 50 filas de objetivos articulares a 10 Hz. La configuración usada es `pi05_knot_h50`: entrada de estado discreta con un máximo de 512 tokens, horizonte de acción 50, ancho de acción 56 (las proyecciones de acción del modelo base se ensancharon de 32 a 56 conservando sus valores) y tres vistas de cámara: cámara de cabeza y una cámara por muñeca, con imágenes de 284 x 160 almacenadas en JPEG de calidad 95.

El entrenamiento usó 500 trayectorias simuladas exitosas de la tarea. 300 fueron generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de una frase; para los datos "video" el agente trabajó con vídeos humanos de atado de nudos. Las otras 200 se recogieron después con el controlador final del agente desde nuevos inicios de cuerda y se aceptaron con la misma comprobación de nudo. Cada trayectoria se re-renderizó desde las articulaciones y la cuerda registradas, con ambos robots y la cuerda trazados por path tracing y superpuestos sobre fotografías de la mesa del laboratorio. En total, 439.708 filas de entrenamiento, cada una con un chunk de 50 filas de objetivos articulares. Se usó AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi, batch 64, una única programación de 15.000 pasos con tasa de aprendizaje de 5e-5 a 5e-6 (coseno) y 500 pasos de calentamiento, sobre 4 GPU H200.

## Capacidades

- Generación de acciones motoras para dos brazos YAM con manos Sharpa Wave (56 articulaciones) a partir de observaciones visuales y de estado.
- Ejecución de una tarea de manipulación diestra muy específica: atar un nudo de as de guía en una cuerda que parte en arco sobre la mesa.
- Seguimiento de una instrucción de lenguaje fija para todo el episodio ("tie an overhand knot in the rope").
- Control en bucle cerrado con consultas cada 50 pasos y ejecución de las 50 filas predichas sin recorte, durante un máximo de 2.000 pasos (200 s).
- Procesamiento de tres vistas de cámara simultáneas (cabeza y dos muñecas).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, código, matemáticas, visión general ni audio.

## Casos de uso

- Investigación en manipulación diestra: servir como punto de partida para estudiar el ajuste fino de VLAs en tareas de deformación de cuerdas, comparando el efecto del conjunto de datos ("video" frente a "clean") y del horizonte de acción.
- Reproducción de experimentos en simulación: el checkpoint, junto con `norm_stats.json` y `SHA256SUMS`, permite reproducir la evaluación en MuJoCo-Warp descrita en la model card sobre el mismo conjunto de 50 inicios de cuerda.
- Generación de datos sintéticos: las trayectorias re-renderizadas con path tracing sobre fotografías reales de la mesa pueden usarse para aumentar datasets de entrenamiento de otros VLAs.
- Estudio de controladores autónomos: el pipeline en el que un agente de código construye y ajusta un controlador a partir de una descripción de una frase es un caso de estudio para la generación automática de datos de robótica.
- Evaluación de robustez ante variaciones de inicio: el protocolo con 50 inicios fijos y distintos del entrenamiento permite medir la generalización a configuraciones de cuerda no vistas.
- Docencia y divulgación: ejemplo didáctico de cómo se ajusta un VLA de propósito general a una tarea concreta con openpi y de cómo se define una métrica de éxito objetiva (nudo real, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Nudos reales en simulación (4 dic 2026) | 4 de 34 (los otros 16 de sus 50 inicios estaban en evaluación) |
| Protocolo | Bucle cerrado en MuJoCo-Warp, 50 inicios fijos distintos del entrenamiento, consulta cada 50 pasos, máximo 2.000 pasos (200 s) |
| Criterio de éxito | Nudo de as de guía mantenido en cada uno de los últimos 10 pasos, al menos 3 cruces vistos desde arriba al final, ninguna mano sujetando la cuerda al final y que el inicio no fuera ya un nudo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio necesario para cargar los pesos.
- GPU recomendadas: el entrenamiento se hizo con 4 GPU H200; para inferencia no se especifica hardware.
- ¿Cabe en GPU de consumo? No disponible; no se documenta.
- Opciones de despliegue: openpi (librería de Physical Intelligence) para cargar el checkpoint y ejecutar el bucle cerrado; la evaluación descrita usa MuJoCo-Warp como simulador.
- Latencia y throughput: no disponibles; la política se consulta cada 50 pasos y ejecuta las 50 filas predichas a 10 Hz, lo que implica una consulta cada 5 s de tiempo simulado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | no disponible (estado máx. 512 tokens) | Atar nudo de as de guía con dos brazos YAM y manos Sharpa Wave | no disponible | Hugging Face, 0 descargas |
| π0.5 base (`pi05_base`) | no disponible | no disponible | VLA de propósito general | no disponible | openpi |
| Modelos "clean" del mismo autor | no disponible | no disponible | Misma tarea, entrenados con las trayectorias del otro run del agente | no disponible | no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado en simulación (MuJoCo-Warp); no se ha ejecutado en un robot real.
- Tasa de éxito baja: 4 nudos reales de 34 inicios evaluados en la fecha indicada.
- Alcance muy restringido: una única tarea (nudo de as de guía) bajo una única instrucción de lenguaje; no es un modelo de propósito general.
- La cámara de muñeca izquierda se sitúa en la imagen especular del asiento de la derecha y no se ha medido en un robot real, lo que introduce incertidumbre en la transferencia.
- Los datos de entrenamiento son trayectorias generadas por un controlador autónomo, no demostraciones humanas directas; para los datos "video" el agente trabajó con vídeos humanos, pero la calidad y cobertura de esos vídeos no se detalla.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de acciones, el riesgo principal es la ejecución de movimientos incorrectos.
- El checkpoint corresponde al paso 14.999 de 15.000, con la tasa de aprendizaje decaída; no se publican checkpoints intermedios.
- `RUN_INFO.txt` contiene rutas del clúster de entrenamiento, lo que puede filtrar información de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video500-h50-15k
- openpi (GitHub): https://github.com/Physical-Intelligence/openpi
