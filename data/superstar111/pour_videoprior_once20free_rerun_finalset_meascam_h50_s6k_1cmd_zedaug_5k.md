# Superstar111/pour_videoprior_once20free_rerun_finalset_meascam_h50_s6k_1cmd_zedaug_5k

## Resumen

El modelo identificado como `Superstar111/pour_videoprior_once20free_rerun_finalset_meascam_h50_s6k_1cmd_zedaug_5k` es una política vision-language-action (VLA) derivada de π0.5, ajustada mediante la librería openpi de Physical Intelligence. Está especializada en una única tarea robótica de manipulación: coger una cuchara, recoger garbanzos de una bandeja y verterlos en una olla, todo bajo una sola instrucción en lenguaje natural. El brazo objetivo es un YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones.

El repositorio contiene únicamente el checkpoint intermedio del paso 5.000 de un entrenamiento de 6.000 pasos, y el autor indica explícitamente que dicho checkpoint nunca fue evaluado, ni en simulación ni en robot real. El modelo se entrenó exclusivamente en simulación y no se ha ejecutado sobre hardware físico. El checkpoint final (paso 5.999), que sí fue evaluado en simulación, no está publicado en este repositorio.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes, sin licencia declarada ni idiomas especificados, orientado a reproducir un pipeline de entrenamiento concreto (openpi, horizonte de acción 50, 28 articulaciones) más que a un uso general. El tamaño del repositorio es de 12,4 GB, correspondiente a los pesos en formato openpi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, transformer con entrada de estado discreta y salida de acciones; fine-tune completo desde pi0.5 base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje conversacional; procesa observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en formato openpi, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (la instrucción de la tarea está en inglés, pero no se declara cobertura multilingüe) |
| Licencia | no disponible |
| Formato de pesos | pesos openpi en `checkpoint/params/` (EMA del paso 5.000), con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Se trata de un fine-tune completo de π0.5 con entrada de estado discreta, configurado con horizonte de acción 50 a 10 Hz y 28 articulaciones: 6 articulaciones de brazo expresadas como offsets respecto al comando anterior y 22 articulaciones de mano en valores absolutos. El entrenamiento se realizó con el commit `8b72ad9` de openpi (una versión modificada que añade las configuraciones de vertido, no incluida en el repositorio), bajo la configuración `pi05_…_2skill_hcw_openpiaug_cam1geo_h50`.

Los datos de entrenamiento consisten en 300 trayectorias simuladas generadas por un agente de codificación autónomo en una sesión con límite de 24 horas, a partir de la descripción de la tarea, el simulador con sus assets y tres clips cortos de demostración humana. Las trayectorias se re-renderizaron desde las articulaciones y poses de objeto registradas en tres vistas (cámara de cabeza, cámara de muñeca y cam1, una cámara fija en el borde lejano de la mesa) con imágenes de 284 x 160 píxeles, empaquetadas en 74.969 filas de entrenamiento, cada una con un chunk de 50 filas de objetivos articulares. El entrenamiento usó 6.000 pasos, batch 64, schedule coseno (pico 5e-5 a 5e-6, warm-up 500), AdamW con clipping de gradiente 1.0, EMA 0.999, semilla 43 y 4 NVIDIA H200. Como aumentación se aplicó jitter de color de openpi en cada vista y un recorte aleatorio del 95 % con rotación de hasta 5 grados en las vistas de cabeza y cam1.

## Capacidades

- Ejecución de una política de manipulación robótica de tres habilidades encadenadas en un solo episodio: coger la cuchara, recoger garbanzos y verterlos en la olla.
- Seguimiento de una única instrucción en lenguaje natural para todo el episodio ("pick up the spoon, scoop the beans and pour them into the pot").
- Control de un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones, con salida de acciones a 10 Hz y horizonte de 50 pasos.
- Entrada de estado como 28 ángulos articulares medidos (`observation/state`).
- Procesamiento de tres vistas de cámara (cabeza, muñeca y cam1) por paso de decisión.
- No dispone de tool calling, function calling, razonamiento multi-paso genérico ni capacidades de agente conversacional.
- No dispone de modo thinking, visión general, audio ni capacidades multilingües declaradas.

## Casos de uso

- Investigación en políticas VLA para manipulación de precisión: el modelo sirve como referencia reproducible de un fine-tune de π0.5 con openpi sobre una tarea de coger, recoger y verter, útil para comparar recetas de entrenamiento y aumentación.
- Estudio de encadenamiento de habilidades bajo una sola instrucción: permite analizar cómo una política única gestiona la transición entre tres subtareas (coger, recoger, verter) sin comandos intermedios.
- Reproducción de pipelines de datos sintéticos: el repositorio documenta el empaquetado de 300 trayectorias en 74.969 filas con chunks de 50 acciones, lo que facilita replicar el proceso con otros objetos o configuraciones.
- Análisis de robustez a vistas y aumentación: al usar tres cámaras con recortes y rotaciones aleatorias, sirve para estudiar el efecto de la aumentación geométrica en políticas de manipulación.
- Punto de partida para fine-tunes posteriores: al ser un checkpoint intermedio de π0.5, puede reutilizarse como inicialización en experimentos con brazos YAM Ultra 2 y manos Sharpa Wave.
- Evaluación comparativa de checkpoints intermedios frente a finales: el autor publica el paso 5.000 sin evaluar y reporta resultados del paso 5.999, lo que permite estudiar la evolución del rendimiento dentro de un mismo run.
- Docencia y divulgación sobre VLA: útil como ejemplo concreto de configuración openpi (horizonte 50, 28 articulaciones, offsets de brazo) en cursos o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint. El autor reporta resultados únicamente del checkpoint final del mismo run (paso 5.999), que no está publicado en este repositorio:

| Metrica (paso 5.999, no este checkpoint) | Resultado |
|---|---|
| Episodios ejecutados por query | 50 (25 inicios retenidos x 2 muestras, 900 pasos cada uno) |
| Coger la cuchara | 43 de 50 |
| Recoger garbanzos | 48 de 50 |
| Verter en la olla | 48 de 50 |
| Superar todas las comprobaciones (3 habilidades) | 15 de 50 |

Como contexto, el modelo anterior del mismo autor (`pour_videoprior_once20free_meascam_h50_s6k_1cmd_zedaug`, paso 5.999) obtuvo, bajo el mismo protocolo, 48 de 50 en coger, 48 de 50 en recoger, 48 de 50 en verter y 33 de 50 superando todas las comprobaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 12,4 GB, lo que da una cota inferior del orden de esa cifra para cargar los pesos en memoria.
- GPU recomendadas: el entrenamiento se realizó con 4 NVIDIA H200; para inferencia no se especifica hardware mínimo.
- Cabe en GPU de consumo: no confirmado; el tamaño de los pesos (12,4 GB) sugiere que podría cargarse en GPUs con 16 GB o más, pero no hay datos publicados de latencia ni de consumo real.
- Opciones de despliegue: openpi (commit `8b72ad9` o compatible), con carga de `checkpoint/params/` y `norm_stats.json`; el autor indica que este repositorio no incluye bundle de serving, a diferencia de modelos anteriores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (paso 5.000) | no disponible | no disponible | no evaluado | no disponible | público en HF, 0 descargas |
| `Superstar111/pour_videoprior_once20free_meascam_h50_s6k_1cmd_zedaug` (paso 5.999) | no disponible | no disponible | 33 de 50 superando todas las comprobaciones | no disponible | público en HF |
| π0.5 base (Physical Intelligence) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | vía openpi |

La comparación se limita a los artefactos del mismo autor y a la base π0.5; no se dispone de datos de benchmarks de modelos VLA alternativos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado (paso 5.000) nunca fue evaluado, ni en simulación ni en robot real; no hay evidencia de su rendimiento.
- El modelo se entrenó exclusivamente en simulación y no se ha ejecutado sobre un robot físico; la transferencia a hardware real no está demostrada.
- El checkpoint final evaluado (paso 5.999) no está publicado, por lo que no es posible reproducir los resultados reportados con este repositorio.
- El rendimiento del run es sensiblemente inferior al del modelo anterior del mismo autor (15 de 50 frente a 33 de 50 superando todas las comprobaciones), lo que sugiere variabilidad entre sesiones de datos.
- La licencia no está declarada, lo que impide determinar las condiciones de uso comercial.
- No se declaran idiomas soportados; la instrucción de la tarea está en inglés y no hay evidencia de generalización a otras formulaciones.
- El modelo está especializado en una única tarea y configuración de robot (YAM Ultra 2 + Sharpa Wave, 28 articulaciones); no es un modelo de propósito general.
- El repositorio no incluye bundle de serving, a diferencia de modelos anteriores del autor, lo que complica el despliegue directo.
- `RUN_INFO.txt` contiene rutas y nombres de máquinas del clúster de entrenamiento, un detalle a considerar antes de redistribuir el repositorio.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje; el riesgo relevante es el fallo de la política en estados no vistos, no cuantificado para este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_once20free_rerun_finalset_meascam_h50_s6k_1cmd_zedaug_5k
- Modelo anterior del mismo autor: https://huggingface.co/Superstar111/pour_videoprior_once20free_meascam_h50_s6k_1cmd_zedaug
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
