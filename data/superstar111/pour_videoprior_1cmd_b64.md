# Superstar111/pour_videoprior_1cmd_b64

## Resumen

`Superstar111/pour_videoprior_1cmd_b64` es una política vision-language-action (VLA) basada en π0.5, entrenada con el framework openpi sobre un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones. El modelo ejecuta tres habilidades encadenadas en un único episodio —coger la cuchara, recoger garbanzos y verterlos en la olla, sin remover— bajo una sola instrucción en lenguaje natural: "pick up the spoon, scoop the beans and pour them into the pot".

Se trata de un fine-tune completo desde la base π0.5 (config `pi05_maggie_2skill_hcw_nojit`, vistas head, wrist y cam1) sobre 300 trayectorias de simulación recortadas en el instante en que el controlador del agente iniciaba la habilidad de remover. El entrenamiento usó batch 64 durante 3.700 pasos en 2 NVIDIA H200, y los pesos publicados son los EMA del paso 3699. Es relevante porque documenta de forma explícita un caso de estudio de lo que una política aprende a partir de trayectorias generadas por un agente de código, incluyendo los modos de fallo medidos.

El autor lo declara explícitamente como línea base: se ha evaluado solo en simulación (cogida 3/50, scoop 1/50, vertido 0/50) y no se ha ejecutado en el robot real. Además, advierte de que el agarre de potencia falla la prueba del laboratorio (0 de 300) porque el pulgar se apoya contra los dedos en lugar de cerrarse alrededor del mango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5, fine-tune completo con openpi (config `pi05_maggie_2skill_hcw_nojit`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: imágenes de 3 vistas, estado articular y una instrucción de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (una única instrucción en inglés por episodio) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,4 GB; pesos de openpi, formato exacto no especificado) |

## Arquitectura y entrenamiento

El modelo parte de π0.5 y se ajusta con openpi (commit eca022d) usando las vistas head, wrist y cam1, sin aumento de imágenes. El entrenamiento es un fine-tune completo desde la base π0.5 con batch 64 y 3.700 pasos, schedule coseno con pico de 5e-5 a 5e-6, warmup de 370 pasos, EMA 0.999, semilla 43 y estadísticas de normalización calculadas sobre este dataset. Se ejecutó en 2 NVIDIA H200 con paralelismo de datos (32 por GPU). La pérdida pasó de 0,4122 en el primer paso registrado a 0,0012 en el último, y no se conservó ningún checkpoint intermedio.

Los datos son las mismas 300 trayectorias que `Superstar111/stir_videoprior_1cmd`, con las mismas imágenes renderizadas y objetivos articulares, pero recortadas al final del vertido: cada episodio conserva los pasos hasta el último anterior al inicio de la habilidad de remover (fase `stir_align`, tras `pour_drain`), leída de las etiquetas de fase por paso del controlador. El recorte no re-renderiza ni re-simula nada. Se conservan 396 / 398 / 426 pasos por episodio (mínimo / mediana / máximo), es decir, 121.135 de los 166.925 pasos totales (72,6 %), que quedan en 115.135 filas de entrenamiento tras el filtro de inactividad del packer (se mantienen las 3 primeras filas de cada racha de objetivos sin cambios y la racha final completa). La variante rápida se diferencia de `pour_videoprior_1cmd` (batch 32, 17.300 pasos) solo en batch y número de pasos, manteniendo la regla de aproximadamente 2,05 pasadas sobre las filas de entrenamiento.

## Capacidades

- Política vision-language-action para control robótico de manipulación: genera objetivos articulares a partir de imágenes y estado del robot.
- Ejecución de tres habilidades encadenadas en un episodio: coger la cuchara de su soporte, recoger garbanzos y verterlos en la olla.
- Seguimiento de una instrucción única en lenguaje natural para todo el episodio.
- Control de un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones.
- Entrada multimodal con tres vistas de cámara (head, wrist, cam1).
- Predicción de chunks de acción de 10 pasos, con relleno del último objetivo marcado como `action_valid = false` cuando el chunk excede el final del episodio.
- No dispone de tool calling, modo de razonamiento explícito, capacidades de audio ni soporte multilingüe documentado.

## Casos de uso

- Línea base de referencia en experimentos de imitación: sirve para cuantificar qué aprende una política a partir de trayectorias entregadas por un agente de código, comparando el recorte al final del vertido con el modelo completo `stir_videoprior_1cmd`.
- Estudio de modos de fallo de agarre: el modelo documenta un fallo concreto de agarre de potencia (pulgar apoyado contra los dedos, 0 de 300 en la prueba del laboratorio), útil para diseñar regeneraciones de trayectorias dentro de los límites reales de la mano.
- Evaluación de pipelines de datos en simulación: permite medir el efecto del filtro de inactividad del packer y del recorte por etiquetas de fase del controlador sobre el número de filas efectivas de entrenamiento.
- Investigación en encadenamiento de habilidades: al cubrir tres habilidades bajo una sola instrucción, sirve para analizar la transición entre fases (pick-up, scoop, pour) en políticas VLA.
- Comparación de schedules de entrenamiento: la variante batch 64 / 3.700 pasos frente a batch 32 / 17.300 pasos permite estudiar el efecto de pasos más grandes y menos numerosos con el mismo pico de learning rate.
- Reproducción de experimentos en openpi: el modelo se puede cargar con la configuración indicada y las estadísticas de normalización del dataset para replicar el entrenamiento en hardware de 2 GPU.

## Benchmarks y rendimiento

Evaluación en simulación declarada por el autor (50 episodios, 7 filas de juez por consulta):

| Metrica | Resultado |
|---|---|
| Cogida de la cuchara | 3 de 50 |
| Scoop de garbanzos | 1 de 50 |
| Vertido en la olla | 0 de 50 |
| Pasan todas las filas del juez salvo la de remover | 0 de 50 |
| Prueba de agarre de potencia en el robot real | 0 de 300 |
| Pérdida (primer / último paso registrado) | 0,4122 / 0,0012 |

Comprobación con el juez sobre las trayectorias originales: la fila de vertido (al menos un garbanzo en la olla durante 1,0 s y fuera de la cuchara) se cumple en el punto de corte en 300 de 300 episodios, con primera llegada entre 11 y 32 pasos antes del último paso conservado (mediana 12; 0,1 s por paso) y sin llegadas posteriores al corte. Garbanzos en la olla en el corte: mediana 20, igual que en el episodio completo.

## Requisitos de hardware

- Entrenamiento: 2 NVIDIA H200 con paralelismo de datos (32 por GPU), según la model card.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (config `pi05_maggie_2skill_hcw_nojit`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el chunk de acción es de 10 pasos y cada paso de control dura 0,1 s según los datos de la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Superstar111/pour_videoprior_1cmd_b64` (este) | no disponible | no disponible | Cogida 3/50, scoop 1/50, vertido 0/50 (simulación) | no disponible | Hugging Face |
| `Superstar111/pour_videoprior_1cmd` | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| `Superstar111/stir_videoprior_1cmd` | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| `Superstar111/pour_v2` | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |

Los tres modelos comparables comparten robot, dataset de origen y pipeline; las diferencias documentadas son el recorte del episodio (con o sin remover), la instrucción de texto y, en el caso de `pour_videoprior_1cmd`, el batch y el número de pasos de entrenamiento.

## Limitaciones y advertencias

- Evaluado solo en simulación; no se ha ejecutado en el robot real. Los resultados son muy bajos (0 de 50 episodios completos).
- El agarre de potencia falla la prueba del laboratorio (0 de 300): el pulgar se apoya contra los dedos en lugar de cerrarse alrededor del mango.
- Limitación física medida en la mano real: el pulgar tiene el lado acoplado (`right_thumb_CMC_AA` alcanza como máximo 4,0 + 0,32 × `right_thumb_CMC_FE` grados y `right_thumb_CMC_FE` se detiene en -5 grados), mientras que las 300 trayectorias de entrenamiento mantienen el pulgar fuera de esos límites en el 97 % de sus pasos hasta el final del vertido. En el robot, la política cierra demasiado adelantada y falla la cuchara (palm entre 449 y 458 mm adelantada frente a 356-366 mm en simulación). Las trayectorias deben regenerarse dentro de los límites.
- Montaje de la mano y articulación 6: entrenado con el montaje girado como en los modelos principales; no aplicar la conversión de la articulación 6 de los cinco checkpoints anteriores.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles: solo se documenta una instrucción en inglés por episodio.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Los chunks de acción cercanos al final del episodio se rellenan con el último objetivo marcado como no válido, lo que introduce un comportamiento de retención.
- No se conservó ningún checkpoint intermedio, lo que limita el análisis de la evolución del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_1cmd_b64
- Dataset/modelo de origen: https://huggingface.co/Superstar111/stir_videoprior_1cmd
- Variante de referencia: https://huggingface.co/Superstar111/pour_videoprior_1cmd
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
