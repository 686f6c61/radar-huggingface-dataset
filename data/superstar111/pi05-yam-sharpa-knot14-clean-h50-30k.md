# Superstar111/pi05-yam-sharpa-knot14-clean-h50-30k

## Resumen

π05-yam-sharpa-knot14-clean-h50-30k es un checkpoint de política robótica basada en π0.5, el modelo vision-language-action (VLA) de Physical Intelligence, ajustado mediante la librería openpi. Lo desarrolla el usuario Superstar111 y resuelve una tarea muy concreta: atar un nudo corredizo (overhand knot) con una cuerda que descansa en forma de arco sobre una mesa, empleando dos brazos robóticos YAM, cada uno equipado con una mano Sharpa Wave de 22 articulaciones, sumando 56 articulaciones en total.

El modelo se ha entrenado exclusivamente en simulación (MuJoCo-Warp) y no se ha probado en un robot real. Recibe tres vistas de cámara (cabeza y dos muñecas), el estado articular medido y el comando anterior, y devuelve un bloque de 50 acciones a 10 Hz con un único prompt fijo: "tie an overhand knot in the rope". Este checkpoint corresponde al paso 30.000 de entrenamiento, tras cuatro tramos con decaimiento coseno del learning rate.

Su relevancia es acotada pero interesante para la comunidad de robótica: documenta con detalle un pipeline de ajuste fino de π0.5 sobre datos sintéticos generados por un agente autónomo, y publica el protocolo de evaluación en simulación junto con los checkpoints intermedios. Es un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (transformer multimodal con proyección de acciones), config openpi `pi05_knot_h50` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreta limitada a 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (prompt fijo en inglés) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi en `checkpoint/params/` (formato propio de openpi, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se ajusta con la configuración `pi05_knot_h50`: π0.5 con entrada de estado discreta (máximo 512 tokens), horizonte de acción de 50 pasos a 10 Hz y anchura de acción de 56 (las proyecciones de acción del modelo base se amplían de 32 a 56 manteniendo sus valores). El entrenamiento usa AdamW con clipping de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64.

Los datos son 300 trayectorias simuladas exitosas generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, sin vídeos humanos (de ahí "clean"). Cada trayectoria se re-renderizó desde las articulaciones y la cuerda registradas, con path tracing sobre fotografías de la mesa del laboratorio, en tres vistas de 284 x 160 píxeles en JPEG calidad 95. En total, 290.180 filas de entrenamiento, cada una con un bloque de 50 filas de objetivos articulares. El entrenamiento se dividió en cuatro tramos encadenados (6.000 + 4.000 + 5.000 + 15.000 pasos) con recalentamiento y decaimiento coseno en cada uno; este checkpoint es el final del tramo 4.

## Capacidades

- Generación de acciones motoras para dos brazos YAM con manos Sharpa Wave (56 articulaciones) a partir de observaciones visuales y propioceptivas.
- Control visomotor de manipulación de cuerda flexible: agarre, formación de arco y anudado.
- Política de horizonte largo: predice bloques de 50 acciones (5 segundos a 10 Hz) que se ejecutan en bucle cerrado.
- Entrada multimodal: tres imágenes RGB (cámara de cabeza y dos de muñeca) más estado articular medido y comando previo.
- Condicionamiento por prompt de lenguaje, aunque en la práctica limitado a una única instrucción fija.
- No soporta tool calling, function calling, agentes multi-paso genéricos ni otras capacidades de lenguaje general.

## Casos de uso

- Investigación en manipulación deformable: reproducir el experimento de anudado de cuerda en MuJoCo-Warp para estudiar la generalización a posiciones iniciales no vistas.
- Punto de partida para ajuste fino: reutilizar el checkpoint como inicialización para tareas de nudos o manipulación de cable con los mismos robots.
- Estudio de datos sintéticos: comparar esta variante "clean" con las variantes "video" del mismo autor para medir el efecto de vídeos humanos en el ajuste fino de π0.5.
- Evaluación de pipelines openpi: servir de ejemplo de configuración con proyección de acción ampliada a 56 dimensiones y estado discreto.
- Docencia y divulgación: ilustrar un flujo completo de entrenamiento VLA en simulación con checkpoints intermedios y protocolo de evaluación publicado.
- Simulación de gemelo digital: validar controladores de dos brazos con manos diestras antes de trasladar políticas a hardware real.

## Benchmarks y rendimiento

| Modelo | Datos | Pasos | Nudos reales en simulación (4 dic 2026) |
|---|---|---|---|
| pi05-yam-sharpa-knot14-video-h50-6k | video | 6.000 | 0 de 8 |
| pi05-yam-sharpa-knot14-video-h50-10k | video | 10.000 | 2 de 50 (1 de los primeros 16) |
| pi05-yam-sharpa-knot14-video-h50-15k | video | 15.000 | 4 de 16 (resto en evaluación) |
| pi05-yam-sharpa-knot14-video-h50-20k | video | 20.000 | en evaluación |
| pi05-yam-sharpa-knot14-video-h50-25k | video | 25.000 | en evaluación |
| pi05-yam-sharpa-knot14-clean-h50-30k (este) | clean | 30.000 | en evaluación |

El protocolo considera un nudo real cuando la cuerda mantiene un nudo corredizo en cada uno de los últimos 10 pasos, se observan al menos 3 cruces desde arriba al final, ninguna mano sujeta la cuerda al terminar y la posición inicial no era ya un nudo. No hay resultados publicados para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 12,4 GB, lo que da una cota inferior del tamaño del checkpoint en precisión de entrenamiento.
- GPU de entrenamiento documentadas: 4 x NVIDIA H200 por tramo.
- GPU recomendadas para inferencia: no disponible; por tamaño del checkpoint, se necesita al menos una GPU de datacenter (A100 80 GB o H100/H200) para cargar los pesos sin cuantizar.
- ¿Cabe en GPU de consumo? No disponible; con 12,4 GB de pesos, una RTX 4090 de 24 GB podría albergarlos, pero no se documenta cuantización ni requisitos de memoria de inferencia.
- Opciones de despliegue: openpi (commit `cf1fba9` modificado, no incluido en el repo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la política se consulta cada 50 pasos de simulación y ejecuta 50 acciones a 10 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-yam-sharpa-knot14-clean-h50-30k | no disponible | no disponible | Anudado de cuerda con dos brazos YAM | no disponible | Hugging Face, 0 descargas |
| pi05-yam-sharpa-knot14-video-h50-15k | no disponible | no disponible | Misma tarea, datos con vídeos humanos | no disponible | Hugging Face |
| π0.5 base (openpi) | no disponible | no disponible | VLA generalista de Physical Intelligence | no disponible en esta ficha | openpi (GitHub) |

No se dispone de datos suficientes para comparar rendimiento con modelos de la misma categoría fuera de la familia de checkpoints del mismo autor.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulación; no se ha ejecutado en un robot real.
- Resultados de nudos reales para este checkpoint aún en evaluación; no hay evidencia publicada de éxito.
- Prompt efectivamente fijo ("tie an overhand knot in the rope"); no es un modelo de lenguaje general.
- Requiere una versión modificada de openpi (commit `cf1fba9`) no incluida en el repositorio; sin ella, la configuración y las transformaciones no están disponibles.
- La cámara de muñeca izquierda se colocó por espejo de la derecha y no se ha medido en un robot real, lo que puede introducir desajustes al trasladar a hardware.
- Licencia no especificada: no se puede asumir uso comercial.
- Riesgo de sobreajuste a las 50 posiciones iniciales de evaluación y a la apariencia visual de la mesa del laboratorio.
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución más allá de la tarea.
- El repo incluye `RUN_INFO.txt` con rutas internas del clúster de entrenamiento, lo que puede filtrar información de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-30k
- Checkpoint variante video 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint variante video 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint variante video 15k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint variante video 20k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint variante video 25k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
