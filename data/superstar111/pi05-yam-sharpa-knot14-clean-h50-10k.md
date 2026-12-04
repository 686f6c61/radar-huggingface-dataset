# Superstar111/pi05-yam-sharpa-knot14-clean-h50-10k

## Resumen

Este repositorio contiene un checkpoint de política robótica basada en π0.5 (pi0.5), el modelo vision-language-action de Physical Intelligence, afinada mediante el framework openpi para una tarea concreta: atar un nudo de as de guía (overhand knot) con una cuerda que parte en forma de arco sobre una mesa. El sistema controla dos brazos YAM, cada uno equipado con una mano Sharpa Wave, sumando 56 articulaciones en total. El autor del repositorio es el usuario Superstar111.

El modelo se ha entrenado exclusivamente en simulación (MuJoCo-Warp) y no se ha ejecutado sobre un robot real. El resultado reportado en la model card es de 0 nudos reales de 16 intentos evaluados en simulación, por lo que se trata de un artefacto de investigación en fase temprana y no de un sistema listo para producción.

La relevancia de este checkpoint es acotada: sirve como registro de un experimento de ajuste fino de π0.5 con datos sintéticos "limpios" (sin vídeos humanos) y como comparación frente a la variante entrenada con vídeos humanos del mismo autor. El repositorio ocupa 12,4 GB y no cuenta con descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action, transformer) sobre openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (estado discreto con máximo de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (comando en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (checkpoint/params), sin safetensors ni GGUF declarados |

## Arquitectura y entrenamiento

El modelo es una política π0.5 configurada como `pi05_knot_h50` en una versión modificada de openpi (commit `cf1fba9`, no incluido en el repositorio). La modificación añade una política de nudo a dos brazos y ensancha las proyecciones de acción del modelo base de 32 a 56 dimensiones, conservando los valores originales. La entrada de estado es discreta (máximo 512 tokens), el horizonte de acción es de 50 pasos a 10 Hz y la anchura de acción es de 56.

El entrenamiento usó 300 trayectorias simuladas exitosas generadas por un agente de codificación autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, sin vídeos humanos (datos "clean"). Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas, con path tracing sobre fotografías del banco de laboratorio, en tres vistas (cámara de cabeza y una por muñeca), a 284 x 160 píxeles en JPEG calidad 95. El conjunto resultante son 290.180 filas de entrenamiento, cada una con un fragmento de 50 filas de objetivos articulares.

El entrenamiento se dividió en dos tramos: el primero de 6.000 pasos partiendo de `pi05_base` con tasa de aprendizaje de 5e-5 a 5e-6 y 500 pasos de warm-up; el segundo de 4.000 pasos (total 10.000) con tasa de 3e-5 a 3e-6 y 200 pasos de warm-up. Se usó AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64, sobre 4 GPUs H200. El checkpoint publicado corresponde a los pesos EMA del paso 3.999 del segundo tramo.

## Capacidades

- Control robótico de dos brazos con 56 articulaciones (28 por brazo: 6 de brazo y 22 de mano) para la tarea de atar un nudo de as de guía.
- Percepción visual multi-vista: cámara de cabeza y dos cámaras de muñeca, con imágenes de 284 x 160 en RGB uint8.
- Generación de comandos articulares en forma de fragmentos de 50 filas a 10 Hz, con columnas de brazo como offsets respecto al comando previo y columnas de mano como objetivos absolutos.
- Condicionamiento por instrucción en lenguaje natural (prompt fijo: "tie an overhand knot in the rope").
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Investigación en manipulación diestra: el checkpoint sirve como punto de partida para estudiar políticas VLA con manos de 22 grados de libertad en tareas de deformación de cuerdas, aunque su tasa de éxito actual es nula.
- Comparación de estrategias de datos sintéticos: permite contrastar el efecto de entrenar con datos "clean" frente a datos con vídeos humanos (variantes "video" del mismo autor) bajo el mismo protocolo de evaluación.
- Reproducción de experimentos de ajuste fino de π0.5: el repositorio incluye `RUN_INFO.txt`, estadísticas de normalización y sumas SHA256, lo que facilita auditar y reproducir el entrenamiento en openpi.
- Evaluación de protocolos de simulación: el conjunto fijo de 50 arranques de cuerda y los criterios de nudo real permiten reutilizar el banco de pruebas para otras políticas.
- Estudio de fallos en políticas VLA: con 0 nudos reales de 16, el checkpoint es útil para analizar modos de fallo (agarre, cruces, liberación) en tareas de anudado.
- Base para currículos de entrenamiento: el script de dos tramos con reinicio de warm-up y decaimiento coseno puede replicarse en otras tareas de manipulación con muchas articulaciones.

## Benchmarks y rendimiento

| Modelo | Datos | Pasos | Nudos reales en simulación (4 dic 2026) |
|---|---|---|---|
| clean-h50-6k | clean | 6.000 | 0 de 8 |
| clean-h50-10k (este repo) | clean | 10.000 | 0 de 16 |
| video-h50-6k | video | 6.000 | 0 de 8 |
| video-h50-10k | video | 10.000 | 2 de 50 (1 de los primeros 16) |
| video-h50-15k | video | 15.000 | 4 de 16 (34 restantes en evaluación) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 12,4 GB, pero no se declara el tamaño del modelo ni requisitos de memoria).
- GPUs recomendadas: el entrenamiento se realizó sobre 4 GPUs H200; para inferencia no se especifica hardware mínimo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: openpi (commit `cf1fba9` con la configuración `pi05_knot_h50` y las transformaciones de política); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la política se consulta cada 50 pasos de simulación y ejecuta 50 filas de acción a 10 Hz; no se publican cifras de latencia real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-yam-sharpa-knot14-clean-h50-10k (este repo) | no disponible | no disponible | 0 de 16 nudos reales | no disponible | Hugging Face, 0 descargas |
| pi05-yam-sharpa-knot14-video-h50-10k | no disponible | no disponible | 2 de 50 nudos reales | no disponible | Hugging Face |
| pi05-yam-sharpa-knot14-video-h50-15k | no disponible | no disponible | 4 de 16 nudos reales | no disponible | Hugging Face |
| pi05_base (openpi) | no disponible | no disponible | no disponible | no disponible | openpi |

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado en simulación; no se ha ejecutado sobre un robot real.
- Resultado reportado de 0 nudos reales de 16 intentos, lo que indica que la política no completa la tarea de forma fiable.
- Entrenada con 300 trayectorias sintéticas generadas por un agente autónomo, sin vídeos humanos; la distribución de datos puede no cubrir variaciones reales de cuerda, iluminación o fricción.
- La cámara de muñeca izquierda se sitúa en la imagen especular de la derecha y no se ha medido en un robot real, por lo que la calibración es incierta.
- Requiere una versión modificada de openpi (commit `cf1fba9`) no incluida en el repositorio; sin ella no se puede cargar la política.
- La licencia no está declarada, lo que impide asumir permisos de uso comercial.
- El prompt está fijado a una única instrucción en inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación y de generalización limitada fuera de la tarea y del conjunto de arranques de evaluación.
- No hay datos de sesgos, robustez ante perturbaciones ni comportamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-10k
- Variante video 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Variante video 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Variante video 15k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Variante video 20k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Variante video 25k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Variante clean 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- openpi (framework): https://github.com/Physical-Intelligence/openpi
