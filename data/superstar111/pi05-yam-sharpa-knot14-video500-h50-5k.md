# Superstar111/pi05-yam-sharpa-knot14-video500-h50-5k

## Resumen

π0.5-yam-sharpa-knot14-video500-h50-5k es un checkpoint de un policy de visión-lenguaje-acción (VLA) basado en π0.5, ajustado con el framework openpi de Physical Intelligence. Lo desarrolla el usuario Superstar111 y está diseñado para una tarea robótica muy concreta: atar un nudo de as de guía en una cuerda que descansa sobre una mesa, usando dos brazos YAM equipados con manos Sharpa Wave (56 articulaciones en total). El modelo recibe una única instrucción para todo el episodio, "tie an overhand knot in the rope", y genera secuencias de objetivos articulares a 10 Hz.

Este repositorio concreto contiene el checkpoint del paso 5.000 de un programa de entrenamiento de 15.000 pasos, guardado de forma intermedia (la tasa de aprendizaje aún no había decaído a su valor final). El modelo se ha entrenado y evaluado únicamente en simulación (MuJoCo-Warp), nunca en un robot real, y su resultado declarado es de 0 nudos reales sobre 16 intentos evaluados. Se trata, por tanto, de un artefacto de investigación en una fase temprana, no de un modelo listo para producción.

La relevancia es acotada: sirve como ejemplo reproducible de cómo openpi permite ajustar π0.5 a tareas de manipulación diestra con manos multiarticuladas, y documenta de forma transparente un fallo de aprendizaje (0/16) junto con el protocolo de evaluación. El tamaño del repositorio es de 12,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5 sobre openpi; config `pi05_knot_h50` con entrada de estado discreta (máx. 512 tokens) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la entrada de estado se limita a 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instrucción de la tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (checkpoint `params/` con pesos EMA); incluye `norm_stats.json` y `SHA256SUMS` |
| Horizonte de acción | 50 filas a 10 Hz |
| Ancho de acción | 56 articulaciones |
| Entrada visual | 3 vistas (cabeza + dos muñecas), 284 x 160, JPEG calidad 95 |
| Tamaño del repo | 12,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y se ajusta con openpi a una tarea de manipulación bimanual. La arquitectura es un VLA π0.5 con entrada de estado discreta limitada a 512 tokens, horizonte de acción de 50 pasos a 10 Hz y ancho de acción de 56 (las proyecciones de acción del modelo base se ensancharon de 32 a 56 conservando sus valores). El entrenamiento usa AdamW con recorte de gradiente a 1,0, EMA 0,999, aumento de imagen por defecto de openpi y batch de 64. El programa completo es de 15.000 pasos con tasa de aprendizaje de 5e-5 a 5e-6 (coseno), 500 pasos de calentamiento y 4 GPUs H200. Este checkpoint corresponde al paso 5.000.

Los datos de entrenamiento son 500 trayectorias simuladas exitosas de la tarea. 300 las generó un agente de codificación autónomo que construyó y ajustó un controlador a partir de una descripción de una frase; para los datos "video", el agente trabajó con vídeos humanos de atado de nudos. Las otras 200 se recogieron después con el controlador final del agente desde nuevos arranques de cuerda y se aceptaron con la misma comprobación de nudo. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas (ambos robots y la cuerda con path tracing sobre fotografías de la mesa), en tres vistas. En total, 439.708 filas de entrenamiento, cada una con un bloque de 50 filas de objetivos articulares.

## Capacidades

- Generación de acciones motoras para dos brazos YAM con manos Sharpa Wave (56 articulaciones) condicionada a una instrucción en lenguaje natural.
- Ejecución de una tarea de manipulación diestra de largo horizonte: atar un nudo de as de guía en una cuerda.
- Percepción multimodal a partir de tres cámaras (cabeza y dos muñecas) renderizadas en simulación.
- Control en bucle cerrado: consulta cada 50 pasos y ejecución de las 50 filas predichas sin recorte, hasta 2.000 pasos (200 s).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio.
- Capacidades multilingües: no disponibles; la instrucción de la tarea está en inglés.
- No se documenta modo de razonamiento (etiquetas think) ni otras capacidades especiales.

## Casos de uso

- Investigación en aprendizaje por imitación para manipulación diestra: sirve como punto de partida reproducible para estudiar por qué un policy π0.5 ajustado con 500 trayectorias no logra completar la tarea (0/16), y para iterar sobre datos, horizonte de acción o controlador de recogida.
- Reproducción de pipelines openpi: el checkpoint, `norm_stats.json` y `SHA256SUMS` permiten reproducir exactamente el entorno de normalización y verificar la integridad de los pesos en un clúster de evaluación.
- Evaluación en simulación MuJoCo-Warp: útil para comparar protocolos de evaluación de nudos (comprobación en los últimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final).
- Estudio de generación automática de datos: el modelo documenta el uso de un agente de codificación que construye controladores y genera trayectorias, un caso práctico para investigar data generation sintética en robótica.
- Base para ajuste fino posterior: al ser un checkpoint intermedio del paso 5.000, puede usarse como inicialización para continuar el programa hasta 15.000 pasos o para transferir a variantes de la tarea (`knot14`).
- Docencia y divulgación: ejemplo transparente de ficha de evaluación con resultado negativo, útil para enseñar protocolos de evaluación en VLA y la diferencia entre éxito en simulación y despliegue real.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Nudos reales en simulación (paso 5.000) | 0 de 16 |
| Protocolo | Bucle cerrado en MuJoCo-Warp, 50 arranques de cuerda fijos no vistos en entrenamiento; consulta cada 50 pasos, ejecución de 50 filas a 10 Hz, máximo 2.000 pasos (200 s) |
| Criterio de nudo real | Nudo de as de guía en cada uno de los últimos 10 pasos, al menos 3 cruces vistos desde arriba al final, ninguna mano sujetando la cuerda al final, arranque no nudo |
| Fecha de evaluación | 4 de diciembre de 2026 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el único dato de rendimiento es el resultado específico de la tarea anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,4 GB, lo que da una cota inferior del espacio necesario para cargar los pesos en precisión de checkpoint.
- GPU recomendadas: el entrenamiento se realizó en 4 GPUs H200; para inferencia no se especifica.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (12,4 GB) sugiere que podría cargarse en GPUs con 16 GB o más si se aplica cuantización, pero no se documenta ningún formato cuantizado.
- Opciones de despliegue: openpi (framework original); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la política se consulta cada 50 pasos a 10 Hz en la evaluación, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5-yam-sharpa-knot14-video500-h50-5k (este) | no disponible | no disponible | Atar nudo de as de guía bimanual en simulación | no disponible | Hugging Face, repo de 12,4 GB |
| π0.5 base (openpi) | no disponible | no disponible | Política VLA general | no disponible | openpi (GitHub) |
| Otros checkpoints de la misma familia (p. ej. variantes "clean") | no disponible | no disponible | Misma tarea | no disponible | Mencionados en la model card; no se enlazan |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Resultado declarado de 0 nudos reales sobre 16 intentos: el modelo no completa la tarea en la evaluación publicada.
- Solo se ha entrenado y evaluado en simulación (MuJoCo-Warp); no se ha ejecutado en un robot real.
- Checkpoint intermedio del paso 5.000 de 15.000: la tasa de aprendizaje no había decaído a su valor final, por lo que no representa el modelo convergido.
- La cámara de la muñeca izquierda se sitúa en la imagen especular del asiento de la derecha y no se ha medido en un robot real, lo que introduce incertidumbre en la transferencia.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni análisis de alucinación; al ser un policy de acciones, el riesgo principal es la ejecución de acciones incorrectas, no la generación de texto.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no disponibles: la instrucción de la tarea está en inglés y no se documenta soporte multilingüe.
- Restricciones de producción: sin datos de latencia, throughput, cuantización ni despliegue en hardware de consumo; no apto para producción en su estado actual.
- El archivo `RUN_INFO.txt` contiene rutas del clúster de entrenamiento, lo que puede exponer información interna si se publica sin revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video500-h50-5k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- No se han encontrado en la información proporcionada papers, blogs, demos ni otros repositorios adicionales.
