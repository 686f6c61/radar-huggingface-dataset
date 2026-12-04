# Superstar111/pi05-yam-sharpa-knot14-clean-h50-20k

## Resumen

π0.5 two-arm knot student es un modelo de visión-lenguaje-acción (VLA) derivado de π0.5 y ajustado con la librería openpi de Physical Intelligence. Lo publica el usuario Superstar111 en Hugging Face y resuelve una tarea robótica muy concreta: anudar un nudo de rizo (overhand knot) con una cuerda que arranca en forma de arco sobre la mesa, usando dos brazos YAM, cada uno con una mano Sharpa Wave (56 articulaciones en total). Toda la interacción se reduce a una única instrucción de texto fija: "tie an overhand knot in the rope".

El modelo parte del checkpoint base `pi05_base` de openpi y se ha afinado sobre 300 trayectorias simuladas generadas por un agente de código autónomo (datos "clean", sin vídeos humanos). El repositorio contiene el checkpoint tras unos 20.000 pasos de entrenamiento (paso 5.000 de la cuarta etapa de 15.000), con pesos EMA en formato openpi. El tamaño del repo es de 12,4 GB.

Es relevante como ejemplo de ajuste de un VLA de propósito general a una tarea de manipulación diestra de alta dimensionalidad, pero conviene subrayar que solo se ha entrenado y evaluado en simulación (MuJoCo-Warp) y que en la evaluación publicada no logró ningún nudo real en las primeras 16 arranques de cuerda probadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (openpi), config `pi05_knot_h50` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreto con máximo de 512 tokens) |
| Tipos de cuantización | no disponible (pesos en precisión de entrenamiento, formato openpi) |
| Idiomas soportados | no disponible (la única instrucción usada es en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (carpeta `checkpoint/params`), con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un π0.5 de openpi con entrada de estado discreta (máximo 512 tokens), horizonte de acción de 50 pasos a 10 Hz y anchura de acción de 56 (las proyecciones de acción del modelo base se ensancharon de 32 a 56 conservando sus valores). Se entrenó con AdamW, recorte de gradiente a 1,0, EMA 0,999, aumento de imagen por defecto de openpi y batch de 64, en cuatro etapas que reinician el warm-up y aplican decaimiento coseno sobre la longitud de cada etapa, partiendo siempre del checkpoint final de la anterior.

Los datos son 300 trayectorias simuladas exitosas de la tarea, producidas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de una frase. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas, con trazado de caminos sobre fotografías del banco de laboratorio, en tres vistas (cámara de cabeza y una por muñeca), a 284 x 160 píxeles y JPEG de calidad 95. En total, 290.180 filas de entrenamiento, cada una con un bloque de 50 filas de objetivos articulares. La cuarta etapa (la que produce este checkpoint) usó 4 GPU H200, tasa de aprendizaje de 2e-5 a 2e-6 y 200 pasos de warm-up.

## Capacidades

- Generación de acciones de control para dos brazos YAM y dos manos Sharpa Wave: salida de 50x56 objetivos articulares a 10 Hz.
- Condicionamiento por instrucción de texto (una única frase fija para esta tarea).
- Percepción multimodal con tres cámaras: cabeza y ambas muñecas, RGB uint8 de 160x284x3.
- Entrada de estado propioceptivo: 56 ángulos articulares medidos en radianes y los 56 objetivos enviados previamente.
- Política de horizonte largo: predice bloques de 50 acciones que se ejecutan completos entre consultas.
- Manipulación diestra de alta dimensionalidad (56 articulaciones, incluidas manos de 22 articulaciones cada una).
- No se documenta soporte de tool calling, agentes multi-paso, thinking mode, visión general, audio ni capacidades multilingües más allá de la instrucción fija.

## Casos de uso

- Investigación en manipulación diestra simulada: servir de punto de partida para estudiar cómo un VLA de propósito general se adapta a una tarea con 56 articulaciones y manos antropomórficas, usando el protocolo de evaluación cerrado en MuJoCo-Warp.
- Anudado de cuerdas en simulación: reproducir el experimento de nudo de rizo para comparar estrategias de datos (clean frente a video) y horizontes de acción, ya que el autor publica checkpoints paralelos de ambos regímenes.
- Base para ajuste fino con datos propios: el checkpoint y la config `pi05_knot_h50` permiten continuar el entrenamiento con nuevas trayectorias o variaciones de la tarea dentro de openpi.
- Estudio de transferencia sim-a-real: aunque no se ha probado en robot físico, el modelo sirve para analizar qué falla antes de intentar el despliegue en hardware, dado que la evaluación publicada da 0 nudos reales de 16.
- Evaluación de pipelines de datos sintéticos: las 300 trayectorias generadas por un agente autónomo y el re-renderizado con trazado de caminos son un caso práctico para medir la calidad de datos sintéticos en robótica.
- Reproducibilidad de entrenamiento por etapas: el `RUN_INFO.txt` y el esquema de cuatro etapas con decaimiento coseno permiten replicar el proceso y estudiar el efecto del reinicio de la tasa de aprendizaje.

## Benchmarks y rendimiento

| Evaluación | Resultado (4 dic. 2026) |
|---|---|
| Nudos reales en simulación, este checkpoint (20k) | 0 de 16 (sin nudo real); evaluaciones adicionales en curso |
| Video 6k | 0 de 8 |
| Video 10k | 2 de 50 (1 de los primeros 16) |
| Video 15k | 4 de 16 (resto de los 50 en evaluación) |
| Video 20k y 25k | en evaluación |

Protocolo: bucle cerrado en simulación MuJoCo-Warp de los dos robots y la cuerda, desde un conjunto fijo de 50 arranques de cuerda distintos de los de entrenamiento; consulta de la política cada 50 pasos ejecutando las 50 filas predichas sin recorte, hasta 2.000 pasos (200 s). Un arranque cuenta como nudo real si la cuerda mantiene el nudo en los últimos 10 pasos, se ven al menos 3 cruces desde arriba al final, ninguna mano sujeta la cuerda y el arranque no era ya un nudo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 12,4 GB, por lo que la inferencia en precisión de entrenamiento requiere del orden de esa cifra o más, y no cabe en GPU de consumo de gama media.
- GPU recomendadas: el entrenamiento usó 4 GPU H200 por etapa; para inferencia se necesitaría al menos una GPU de datacenter con memoria suficiente (A100 80 GB o H100/H200), aunque no se documenta el mínimo exacto.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) en precisión completa; requeriría cuantización, no documentada para este checkpoint.
- Opciones de despliegue: openpi (commit modificado `cf1fba9`, no incluido en el repo) con la config `pi05_knot_h50` y los transforms de política; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un VLA de robótica.
- Latencia y throughput: no disponibles; la política se consulta a 10 Hz en el protocolo de evaluación, pero no se publican cifras de latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | no disponible | Nudo de rizo con dos brazos y manos Sharpa en simulación | no disponible | Hugging Face, 0 descargas |
| π0.5 base (openpi) | no disponible | no disponible | VLA de propósito general | según openpi | openpi (Physical Intelligence) |
| Checkpoints "video" del mismo autor (6k–25k) | no disponible | no disponible | Misma tarea, datos con vídeos humanos | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otros VLA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo entrenado y evaluado en simulación; no se ha ejecutado en un robot real.
- Resultado publicado: 0 nudos reales de 16 arranques evaluados en este checkpoint; el rendimiento es bajo y las evaluaciones restantes están en curso.
- Tarea extremadamente estrecha: una única instrucción fija y un único tipo de cuerda y configuración de brazos.
- La cámara de muñeca izquierda se sitúa en la imagen especular de la derecha y no se ha medido en un robot, lo que introduce incertidumbre en la transferencia.
- Depende de un openpi modificado (commit `cf1fba9`) que no se incluye en el repositorio, lo que complica la reproducción.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinación y de acciones no válidas fuera de la distribución de entrenamiento; el protocolo ejecuta las acciones sin recorte, lo que puede amplificar errores.
- Sin datos de sesgos, idiomas ni cuantizaciones; no apto para producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-20k
- Checkpoint video 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint video 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint video 15k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint video 20k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint video 25k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
