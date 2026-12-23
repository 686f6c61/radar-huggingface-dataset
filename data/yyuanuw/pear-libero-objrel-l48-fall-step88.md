# yyuanuw/PEAR-LIBERO-objrel-L48-Fall-step88

## Resumen

PEAR-LIBERO-objrel-L48-Fall-step88 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face, derivado de un fine-tune completo del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Se trata de un modelo de 27.356.728.560 parámetros (aproximadamente 27,36 mil millones) orientado a la tarea de manipulación robótica en el benchmark LIBERO, dentro de la línea de trabajo PEAR (aprendizaje de observación mediante relaciones entre objetos para obtener negativos off-policy).

El checkpoint corresponde al paso 88 (final de la primera época de entrenamiento) de una curva de aprendizaje, y su configuración experimental añade una pérdida de acción RS junto con una cabeza de relación entre objetos en la capa 48, aplicada sobre todas las muestras fallidas y sobre ninguna de las exitosas. El entrenamiento es un SFT offline con precisión bf16, tasa de aprendizaje 1,67e-6, tamaño de lote 32 y semilla 1234, realizado sobre 12.719 rollouts propios (de los cuales 2.815 son éxitos), sin datos de LIBERO-Plus ni de PRO en el conjunto de entrenamiento.

Su relevancia es acotada: no es un modelo de propósito general, sino un punto intermedio de una curva de aprendizaje publicada como material reproducible para investigar cómo el aprendizaje de relaciones entre objetos puede mejorar el aprovechamiento de negativos off-policy en robótica. El repositorio ocupa 54,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del Hub); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (≈27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Pipeline | robotics |
| Tamaño del repositorio | 54,7 GB |
| Precisión de entrenamiento | bf16 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura qwen3_5 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only y se somete a un fine-tune completo. La innovación técnica declarada en la model card es la adición de una pérdida de acción RS y una cabeza de relación entre objetos en la capa 48, que se activa únicamente sobre las muestras fallidas del conjunto de rollouts y no sobre las exitosas. Este diseño busca explotar negativos off-policy mediante el aprendizaje de observaciones basadas en relaciones entre objetos, en el marco del proyecto PEAR aplicado a LIBERO.

El procedimiento de entrenamiento es SFT offline con tasa de aprendizaje 1,67e-6, tamaño de lote 32 y semilla 1234, sobre 12.719 rollouts propios de los cuales 2.815 son éxitos. No se emplearon datos de LIBERO-Plus ni de PRO durante el entrenamiento. El checkpoint publicado corresponde al paso 88, que marca el final de la primera época, y se presenta explícitamente como un punto de la curva de aprendizaje, no como el modelo final de la serie. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni la existencia de etapas de RLHF o DPO.

## Capacidades

- Ejecución de tareas de manipulación robótica en el entorno del benchmark LIBERO, según el pipeline declarado (robotics).
- Aprendizaje de relaciones entre objetos mediante la cabeza adicional en la capa 48, orientada a distinguir configuraciones relevantes para el fallo o el éxito de una acción.
- Aprovechamiento de negativos off-policy: la pérdida RS se aplica solo a muestras fallidas, lo que permite al modelo aprender de trayectorias no exitosas.
- Generación de acciones condicionada a observaciones, propia de un modelo de política para robótica.
- Capacidades de lenguaje general, tool calling, agentes, razonamiento multi-paso o multilingüismo: no disponibles en la información proporcionada; el modelo deriva de un backbone de lenguaje, pero la model card no documenta estas capacidades para este checkpoint.

## Casos de uso

- Investigación en aprendizaje por refuerzo off-policy: el checkpoint sirve como punto de comparación en curvas de aprendizaje para estudiar el efecto de la cabeza de relación entre objetos en la capa 48 sobre la tasa de éxito en LIBERO.
- Evaluación de la pérdida RS sobre negativos: al aplicar la pérdida únicamente a fallos, permite medir si el modelo extrae señal útil de trayectorias no exitosas frente a un baseline entrenado solo con éxitos.
- Reproducción de experimentos PEAR: con semilla 1234, lr 1,67e-6 y lote 32 documentados, el checkpoint facilita la réplica del paso 88 de la primera época en un entorno de investigación.
- Análisis de ablaciones por capa: al fijar la cabeza en la capa 48, se puede comparar con variantes en otras capas para determinar dónde es más efectiva la representación de relaciones entre objetos.
- Estudio de generalización fuera de distribución: al no incluir datos de LIBERO-Plus ni PRO en el entrenamiento, el checkpoint es adecuado para medir transferencia a variantes del benchmark no vistas durante el ajuste.
- Punto de partida para fine-tunes posteriores: al ser un checkpoint intermedio en bf16, puede reanudarse el entrenamiento o servir de inicialización para experimentos que continúen la curva de aprendizaje más allá del paso 88.
- Diagnóstico de fallos en robótica: la cabeza de relación entre objetos puede inspeccionarse para identificar qué relaciones espaciales entre objetos correlacionan con los fallos del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito en LIBERO ni métricas comparativas; únicamente documenta el número de rollouts de entrenamiento (12.719, con 2.815 éxitos) y los hiperparámetros del ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54,7 GB solo para pesos (27,36 mil millones de parámetros a 2 bytes), más memoria para activaciones y caché KV; el repositorio completo ocupa 54,7 GB.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, el modelo en bf16 no cabe en GPU de consumo y requiere aceleradores de centro de datos con al menos 80 GB de VRAM (por ejemplo, A100 80 GB o H100) para inferencia en precisión completa.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 16 GB en bf16; sería necesario cuantizar, pero no se documentan tipos de cuantización disponibles.
- Opciones de despliegue: no disponibles en la información proporcionada; el formato de pesos es safetensors, compatible con frameworks estándar de inferencia, pero la model card no especifica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-Fall-step88 | 27,36 mil millones | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints PEAR-LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparativa se limita al modelo base declarado y a la categoría genérica de checkpoints de la línea PEAR-LIBERO.

## Limitaciones y advertencias

- Es un checkpoint de investigación en el paso 88 (final de la primera época), no un modelo final; su rendimiento puede ser inferior al de checkpoints posteriores de la misma curva de aprendizaje.
- La licencia no está disponible, lo que impide determinar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Los idiomas soportados no están documentados.
- La longitud de contexto no está documentada.
- El modelo está especializado en robótica (LIBERO) y no se documentan capacidades de propósito general para este checkpoint.
- El entrenamiento se realizó sin datos de LIBERO-Plus ni PRO, por lo que el comportamiento en esas variantes no está validado.
- Riesgo de sesgo y de alucinación: no evaluado en la información disponible; en un modelo de política robótica, los fallos se manifiestan como acciones incorrectas más que como texto inventado.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación externa.
- El tamaño de 54,7 GB en bf16 limita el despliegue a hardware de centro de datos o a cuantización no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-Fall-step88
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
