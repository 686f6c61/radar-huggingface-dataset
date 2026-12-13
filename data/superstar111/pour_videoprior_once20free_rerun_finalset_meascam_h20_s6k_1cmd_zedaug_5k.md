# Superstar111/pour_videoprior_once20free_rerun_finalset_meascam_h20_s6k_1cmd_zedaug_5k

## Resumen

Este repositorio contiene un checkpoint intermedio (paso 5.000 de 6.000) de una política robótica π0.5, un modelo de visión-lenguaje-acción (VLA) desarrollado originalmente por Physical Intelligence y afinado aquí mediante la librería openpi por el usuario Superstar111. El modelo resuelve una tarea manipulativa concreta en simulación: con un brazo YAM Ultra 2 y una mano Sharpa Wave de 28 articulaciones, debe recoger una cuchara, coger garbanzos de una bandeja y verterlos en una olla, todo bajo una única instrucción en lenguaje natural para el episodio completo.

La relevancia de esta ficha es limitada pero técnica: se trata de un artefacto de investigación reproducible que documenta un pipeline de entrenamiento completo (300 trayectorias simuladas generadas por un agente de código autónomo, re-renderizadas en tres vistas, empaquetadas en 74.969 filas de entrenamiento). El checkpoint publicado no fue evaluado; el autor solo reporta resultados del paso final 5.999, que no está incluido en el repositorio.

El modelo se entrenó exclusivamente en simulación y nunca se ha ejecutado en un robot real. El repositorio pesa 12,4 GB, no declara licencia y no tiene descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action, transformer multimodal con entrada de estado discreto) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en formato openpi, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento están en inglés) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi en `checkpoint/params/` (no safetensors ni GGUF estándar) |
| Horizonte de acción | 20 pasos a 10 Hz |
| Articulaciones | 28 (6 del brazo como offsets, 22 de la mano absolutas) |
| Vistas de cámara | 3 (cabeza, muñeca, cam1 fija) |
| Resolución de imagen | 284 x 160 |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de π0.5, la política VLA de Physical Intelligence que combina un backbone de visión-lenguaje con un cabezal de acción. La configuración concreta (`pi05_…_2skill_hcw_openpiaug_cam1geo_h20`, nombre completo en `RUN_INFO.txt`) usa entrada de estado discreta, horizonte de acción 20 a 10 Hz y 28 articulaciones: 6 del brazo como offsets respecto a la orden anterior y 22 de la mano en valores absolutos. Se entrenó con el commit `50da1fe` de openpi, una versión modificada que añade las configuraciones de vertido y que no se incluye en el repositorio.

Los datos de entrenamiento son 300 trayectorias simuladas producidas por un agente de código autónomo en una sesión de 24 horas, con tres clips de demostración humana (dos de ellos sustituyen a clips de remover de una sesión anterior). Cada trayectoria se re-renderizó desde sus articulaciones y poses de objeto registradas en tres vistas (cabeza, muñeca y cam1), con imágenes de 284 x 160, y se empaquetó en 74.969 filas de entrenamiento, cada una con un chunk de 20 filas de objetivos articulares. El entrenamiento usó 6.000 pasos, batch 64, schedule coseno (pico 5e-5 a 5e-6, warm-up 500), AdamW con clipping de gradiente a 1.0, EMA 0.999, semilla 43 y 4 GPU NVIDIA H200. Como aumento de datos se aplicó jitter de color de openpi en cada vista y un recorte aleatorio del 95 % con rotación de hasta 5 grados en las vistas de cabeza y cam1.

## Capacidades

- Ejecución de una política VLA de manipulación robótica: genera comandos articulares de 28 dimensiones a partir de observaciones visuales (tres cámaras) y una instrucción en lenguaje natural.
- Seguimiento de instrucciones compuestas: una sola orden en inglés ("pick up the spoon, scoop the beans and pour them into the pot") desencadena tres habilidades encadenadas en un episodio.
- Control de una mano diestra de 22 articulaciones (Sharpa Wave) junto con un brazo de 6 articulaciones (YAM Ultra 2).
- Percepción multivista: integra cámara de cabeza, cámara de muñeca y cámara fija de mesa.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso en lenguaje, capacidades multilingües, modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Investigación en aprendizaje por imitación desde simulación: sirve como punto de partida reproducible para estudiar cómo un agente de código autónomo puede generar datos de entrenamiento para políticas VLA, comparando las 300 trayectorias de esta sesión con las de sesiones anteriores.
- Estudio de recetas de fine-tune de π0.5: el repositorio documenta configuración, aumentos de datos, schedule y estadísticas de normalización, lo que permite replicar o modificar el pipeline con openpi.
- Base para experimentos de encadenamiento de habilidades: el modelo aprende tres habilidades (recoger, coger, verter) bajo una sola orden, útil para investigar la composición de primitivas en políticas de lenguaje-acción.
- Evaluación de robustez ante variación de datos: al ser un "rerun" con un conjunto final de trayectorias distinto del primero, permite contrastar el efecto de la composición del dataset en el rendimiento final (aunque este checkpoint no está evaluado).
- Docencia y divulgación técnica: ejemplo real de un pipeline VLA completo con artefactos auditables (SHA256SUMS, RUN_INFO.txt, norm_stats.json).
- Punto de partida para despliegue en simulación: puede cargarse en el simulador con el que se entrenó para generar rollouts y analizar modos de fallo antes de intentar transferencia a robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint. El autor reporta únicamente resultados del paso final 5.999 (no incluido en el repositorio), en simulación y en bucle cerrado, con 50 episodios de 900 pasos:

| Métrica (paso 5.999, no este checkpoint) | 20 filas por consulta | 10 filas por consulta |
|---|---|---|
| Recogió la cuchara (de 50) | 46 | 49 |
| Cogió garbanzos (de 50) | 49 | 49 |
| Vertió en la olla (de 50) | 49 | 49 |
| Supera todas las comprobaciones (de 50) | 1 | 1 |

Como referencia, el modelo anterior de la misma serie (`..._once20free_meascam_h20_s6k_1cmd_zedaug`, paso 5.999) obtuvo 20/50 y 11/50 en la métrica de superar todas las comprobaciones, respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,4 GB, lo que sugiere pesos en precisión mixta; una estimación conservadora sería similar al tamaño del checkpoint más overhead de activaciones, pero no se confirma.
- GPU recomendadas: el entrenamiento usó 4 NVIDIA H200. Para inferencia no se especifica; una GPU con al menos 16-24 GB de VRAM sería un punto de partida razonable, pero no está verificado.
- ¿Cabe en GPU de consumo? Probablemente en una RTX 4090 (24 GB) si los pesos caben en bf16, pero no hay confirmación del autor.
- Opciones de despliegue: openpi (commit `50da1fe` o compatible), con el simulador correspondiente. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (π0.5 fine-tune, paso 5.000) | no disponible | no disponible | no evaluado | no disponible | 12,4 GB, 0 descargas |
| `Superstar111/pour_videoprior_once20free_meascam_h20_s6k_1cmd_zedaug` (paso 5.999) | no disponible | no disponible | 20/50 y 11/50 en éxito completo | no disponible | público |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | referencia upstream de openpi |

No se dispone de datos suficientes para comparar con otras políticas VLA de la misma categoría (por ejemplo, RT-2, OpenVLA u Octo) porque la información proporcionada no incluye sus especificaciones ni resultados en esta tarea.

## Limitaciones y advertencias

- El checkpoint publicado (paso 5.000) nunca fue evaluado, ni en simulación ni en robot; los resultados citados corresponden al paso 5.999, que no está en el repositorio.
- Entrenado exclusivamente en simulación y nunca ejecutado en un robot real; la transferencia a hardware físico no está demostrada.
- Tasa de éxito completa muy baja incluso en el paso final (1 de 50 episodios supera todas las comprobaciones), lo que lo hace inadecuado para producción.
- La instrucción de control está en inglés y limitada a una tarea concreta; no hay evidencia de generalización a otras órdenes, objetos o entornos.
- Sin licencia declarada: no se puede asumir permiso para uso comercial ni para redistribución.
- El repositorio incluye `RUN_INFO.txt` con rutas y nombres de máquinas del clúster de entrenamiento, lo que puede ser un problema de privacidad o seguridad si se comparte.
- Depende de una versión modificada de openpi (commit `50da1fe`) que no se distribuye con el modelo, lo que complica la reproducibilidad.
- Riesgo de sobreajuste a las cámaras y condiciones de renderizado del simulador de entrenamiento.
- No se documentan sesgos lingüísticos ni de otro tipo, pero al ser un modelo de acción no aplican las métricas habituales de sesgo en texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_once20free_rerun_finalset_meascam_h20_s6k_1cmd_zedaug_5k
- Modelo anterior de la misma serie: https://huggingface.co/Superstar111/pour_videoprior_once20free_meascam_h20_s6k_1cmd_zedaug
- openpi (librería de entrenamiento): https://github.com/Physical-Intelligence/openpi
