# Superstar111/pi05-yam-sharpa-stir-v1-sb-12k

## Resumen

π0.5 es una política vision-language-action (VLA) desarrollada originalmente por Physical Intelligence dentro del proyecto openpi. Este checkpoint concreto, `Superstar111/pi05-yam-sharpa-stir-v1-sb-12k`, es un fine-tune de la base `pi05_base` realizado por el usuario Superstar111 para una tarea de manipulación simulada con un brazo YAM y una mano Sharpa Wave de 22 articulaciones (28 articulaciones en total: 6 del brazo y 22 de la mano).

El modelo resuelve una tarea de secuencia larga en simulación: coger una cuchara, recoger garbanzos, verterlos en una olla móvil y remover, todo con una única instrucción en lenguaje natural ("pick up the spoon, scoop the beans, pour them into the pot and stir"). Se entrenó exclusivamente con 300 trayectorias simuladas de 629 pasos a 10 Hz y nunca se ha ejecutado sobre un robot real.

Es relevante como ejemplo de fine-tuning de políticas VLA sobre openpi con horizonte de acción corto (10 pasos) y estado discreto, pero conviene señalar que el propio autor lo marca como un checkpoint superado: fue reemplazado por `stir_v2_1cmd` y su tasa de éxito global es de 0 sobre 50 episodios, porque la etapa de remover nunca se completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5 de openpi), transformer con entrada de estado discreto y horizonte de acción de 10 pasos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; procesa prompt más 3 imágenes de 284 x 160) |
| Tipos de cuantizacion | no disponible (checkpoint en precisión de entrenamiento, pesos EMA) |
| Idiomas soportados | no disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | no disponible (sujeta a los términos de openpi y de `pi05_base`) |
| Formato de pesos | parámetros openpi (directorio `checkpoint/params/` con pesos EMA, más `norm_stats.json` y `SHA256SUMS`); no se indica safetensors ni GGUF |
| Tamano del repositorio | 12,4 GB |
| Entrada | `observation/state` (28 ángulos articulares medidos + 28 objetivos previos, en rad), 3 imágenes RGB uint8 de 160 x 284 (head, wrist, cam1) y prompt |
| Salida | `actions` de forma (10, 28) a 10 Hz |
| Pasos de entrenamiento | 12.100 (este checkpoint es el paso 12.099) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de `pi05_base` de openpi sobre el commit `eca022d` (una versión modificada de openpi que añade las configuraciones usadas; no se incluye en el repositorio). La configuración es `pi05_..._2skill_hcw_nojit`: π0.5 con entrada de estado discreta, horizonte de acción de 10 a 10 Hz y 28 articulaciones, donde las 6 del brazo se expresan como offsets respecto al comando anterior y las 22 de la mano en valores absolutos.

El entrenamiento usó 300 de las 327 trayectorias simuladas aceptadas, grabadas el 23 de noviembre de 2026 con el controlador final de una sesión de profesor (agente de codificación autónomo) sobre una escena con olla móvil; el controlador mantiene una fuerza de empuje sobre la olla inferior a 5 N. Cada episodio tiene 629 pasos con un calendario fijo de etapas (pick-up y scoop hasta el paso 329, pour hasta el 479, stir hasta el 629). En total son 188.700 filas de entrenamiento, una por instante de consulta tras el filtro de inactividad del empaquetador, cada una con un chunk de 10 filas de objetivos articulares. Se entrenó con batch 32, semilla 43, estadísticas de normalización de este dataset y una única NVIDIA H200. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de acciones motoras de 28 articulaciones a partir de observaciones visuales y de estado, con horizonte de 10 pasos a 10 Hz.
- Ejecución de una tarea compuesta de cuatro etapas (coger, recoger, verter y remover) bajo una única instrucción en lenguaje natural.
- Procesamiento multimodal: tres cámaras simuladas (cabeza, muñeca y cam1) a resolución 284 x 160 más el vector de estado de 56 valores.
- Control de fuerza implícito en la escena de entrenamiento (el profesor mantiene el empuje sobre la olla por debajo de 5 N).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso textual, capacidades multilingües ni modo de pensamiento; es una política robótica, no un asistente conversacional.

## Casos de uso

- Investigación en políticas VLA de secuencia larga: sirve como referencia de fine-tuning de π0.5 sobre openpi para tareas compuestas con calendario de etapas fijo, aunque su tasa de éxito nula en la etapa final lo hace útil sobre todo como línea base negativa.
- Reproducción de experimentos de imitación en simulación: permite replicar el pipeline de 300 trayectorias y 188.700 filas para estudiar el efecto del horizonte de acción (2, 5 o 7 filas ejecutadas por consulta) en el éxito de la tarea.
- Estudio de control de manos diestras: el reparto entre 6 articulaciones de brazo como offsets y 22 de mano absolutas es un caso concreto para analizar el escalado de acciones en manos de muchos grados de libertad.
- Evaluación de robustez ante variaciones de inicio: el protocolo de 25 inicios retenidos x 2 muestras permite medir la generalización a posiciones iniciales no vistas.
- Desarrollo de entornos simulados de manipulación con olla móvil: la escena y el controlador profesor (empuje < 5 N) sirven de base para construir tareas de vertido y remoción.
- Comparación de checkpoints dentro de una misma familia: al estar superado por `stir_v2_1cmd`, es útil como punto de partida para medir la mejora entre versiones del mismo autor.

## Benchmarks y rendimiento

Evaluación cerrada en simulación sobre 25 inicios retenidos x 2 muestras (50 episodios de 629 pasos a 10 Hz), juzgada con la regla del profesor; el éxito exige completar todas las etapas, incluida la de remover.

| Métrica | Resultado |
|---|---|
| Éxito global (2, 5 y 7 filas ejecutadas) | 0 de 50 en los tres casos |
| Coger la cuchara (7 filas) | 35 de 50 |
| Recoger los garbanzos (7 filas) | 33 de 50 |
| Verter en la olla (7 filas) | 33 de 50 |
| Remover (7 filas) | 0 de 50 |
| Profesor (referencia) | 25 de 25 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, por lo que el checkpoint completo requiere al menos esa cantidad de memoria más los buffers de inferencia.
- GPU de entrenamiento documentada: 1 NVIDIA H200 para 12.100 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible; por tamaño de checkpoint, una GPU de datacenter (A100, H100, H200) es la opción segura, aunque no se confirma que quepa en GPU de consumo.
- Despliegue: pensado para el stack de openpi (carga de `checkpoint/params/` y `norm_stats.json`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la frecuencia de control es de 10 Hz y se ejecutan 2, 5 o 7 de las 10 filas predichas por consulta.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `pi05-yam-sharpa-stir-v1-sb-12k` (este) | VLA π0.5 fine-tune | no disponible | no aplica | 0 de 50 episodios completos; remover 0 de 50 | no disponible | Hugging Face, 0 descargas |
| `Superstar111/stir_v2_1cmd` | VLA π0.5 fine-tune (versión posterior) | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Hugging Face |
| `pi05_base` (Physical Intelligence) | VLA π0.5 base | no disponible | no aplica | no disponible | términos de openpi | openpi / Hugging Face |

No se dispone de datos de benchmarks comparables con otras políticas VLA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint superado y nunca publicado antes: el autor lo reemplaza explícitamente por `stir_v2_1cmd`.
- Tasa de éxito global de 0 sobre 50 episodios: la etapa de remover nunca se completa, aunque las etapas previas sí se alcanzan en la mayoría de los casos (35, 33 y 33 de 50).
- Entrenado solo en simulación y nunca ejecutado en un robot real; no hay evidencia de transferencia al mundo físico.
- Entrenado con un único prompt en inglés y una única escena; no se documenta generalización a otras instrucciones, objetos o entornos.
- Depende de una versión modificada de openpi (commit `eca022d`) cuyas configuraciones no se incluyen en el repositorio, lo que complica la reproducción exacta.
- El registro de ejecución del entrenamiento no se incluye (nombra máquinas del clúster), y no se detallan sesgos ni riesgos de alucinación en el sentido textual.
- Licencia no disponible: el uso comercial queda sujeto a los términos de openpi y de `pi05_base`, que deben consultarse antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-stir-v1-sb-12k
- Versión que lo reemplaza: https://huggingface.co/Superstar111/stir_v2_1cmd
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
