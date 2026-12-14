# TheHuggerFacer/AranLogit

## Resumen

AranLogit es un modelo de la familia transformers publicado por el usuario TheHuggerFacer en Hugging Face, especializado en la selección y ordenación de resultados mutuamente excluyentes para preguntas de mercados de predicción (prediction markets). A partir de un enunciado, la evidencia disponible en el momento del pronóstico y una regla de resolución, el modelo devuelve una opción elegida y una puntuación para cada uno de los resultados candidatos, manteniendo el orden original de entrada. El checkpoint descargable puntúa un 50,31 % de acierto agregado en cinco paneles de validación de 64 preguntas cada uno (161/320).

El modelo se distribuye con código de inferencia personalizado (`modeling_aranlogit.py`) que debe revisarse antes de habilitarlo con `trust_remote_code=True`, y requiere `transformers==5.5.4`. Sus metadatos declaran 7.983.937.906 parámetros y un repositorio de 16,1 GB en formato safetensors. La licencia no está especificada en la información disponible y el autor lo restringe explícitamente a uso en investigación.

Su relevancia es acotada pero específica: aborda la tarea de ranking de opciones en contextos de forecasting, un nicho poco cubierto por modelos generalistas, e incluye una auditoría de estabilidad frente a permutaciones del orden de las opciones (matched shuffle audit) que documenta de forma transparente una de sus principales debilidades. Los resultados publicados son modestos y el propio autor advierte que los paneles de validación se usaron para selección de modelo y no constituyen un benchmark completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformers con código de inferencia personalizado; no se detalla en la model card) |
| Parametros totales | 7.983.937.906 |
| Parametros activos | no aplica (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo usa `dtype="auto"` y bf16 en CUDA) |
| Idiomas soportados | en |
| Licencia | no disponible (el autor indica "for research use") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: la model card no especifica si se trata de un transformer encoder, un decoder o una variante híbrida, ni describe la composición del dataset de entrenamiento, el número de tokens utilizados o si se aplicaron fases de RLHF o DPO. Lo que sí se documenta es el procedimiento de inferencia: el modelo opera en un bucle de pasos alternados (por defecto cinco pasos alternados y cinco arranques) con un parámetro de guía de 7 y rechazo por media, y expone una ruta rápida de un solo paso mediante `steps=1, alternating=False, readout="candidate"`.

El proceso de selección de checkpoint sí está descrito con precisión: se evaluaron 77 checkpoints y 12 configuraciones distintas sobre cinco paneles de validación de 64 preguntas cada uno. El pico global de precisión (51,88 %, 166/320) se observó en los checkpoints 2.930 y 2.968 con un paso, guía 7 y candidate CE; la versión publicada es el checkpoint 3.045, que obtiene 50,31 % (161/320). La evaluación empleó muestreos deterministas por pregunta, mientras que el ejemplo de uso acepta una semilla proporcionada por el usuario.

## Capacidades

- Ranking de entre 2 y 16 resultados mutuamente excluyentes para una pregunta, devolviendo una elección y una puntuación por opción en el orden original.
- Condicionamiento sobre evidencia textual aportada por el usuario (estado del mundo en el momento del pronóstico) y sobre una regla de resolución explícita.
- Tarea de `multiple-choice` y `feature-extraction` según los tags del repositorio.
- Pronóstico aplicado a mercados de predicción (prediction markets), incluyendo preguntas binarias y de opción múltiple, con y sin precios de mercado en la entrada.
- Soporte de evaluación sobre dominios específicos como preguntas de temperatura (temperatura global, con 11 opciones) y el conjunto OpenForesight.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés (`en`).

## Casos de uso

- Pronóstico de eventos binarios en investigación: dado un enunciado, la evidencia disponible y una regla de resolución, el modelo clasifica entre dos opciones (por ejemplo, "abre en abril" frente a "no abre en abril") y devuelve una puntuación comparativa para cada una.
- Ranking de opciones en mercados de predicción: con hasta 16 resultados mutuamente excluyentes (meses, rangos de temperatura, candidatos), el modelo ordena las opciones y permite construir una lista priorizada para análisis posterior.
- Evaluación de modelos de forecasting: el repositorio incluye `evaluation.json` y referencias a los conjuntos LogitBench y OpenForesight, de modo que el modelo puede usarse como línea base reproducible en experimentos de comparación de pronosticadores.
- Análisis de sensibilidad al orden de opciones: la auditoría de barajado incluida permite reproducir experimentos sobre estabilidad de predicciones permutando el orden de las alternativas y midiendo el cambio de elección.
- Investigación sobre calibración: dado que el autor advierte que las puntuaciones no son probabilidades calibradas, el modelo sirve para estudiar la relación entre scores internos y acierto real en tareas de opción múltiple.
- Prototipado de asistentes de resolución de preguntas: integrado en un pipeline que aporte la evidencia textual, el modelo puede generar una elección preliminar que un humano revise antes de tomar decisiones.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (cinco paneles de 64 preguntas; columna "release" con una única configuración para todos los paneles, columna "best observed" con el mejor resultado por panel entre 77 checkpoints y 12 configuraciones):

| Panel | Release | Best observed |
|---|---:|---:|
| Binario, sin precios | 39/64 · 60,94 % | 43/64 · 67,19 % |
| Binario, con precios | 41/64 · 64,06 % | 44/64 · 68,75 % |
| Opción múltiple, sin precios | 24/64 · 37,50 % | 29/64 · 45,31 % |
| Opción múltiple, con precios | 29/64 · 45,31 % | 33/64 · 51,56 % |
| OpenForesight | 28/64 · 43,75 % | 34/64 · 53,13 % |
| **Todos los paneles, una configuración por checkpoint** | **161/320 · 50,31 %** | **166/320 · 51,88 %** |

Auditoría de barajado (192 preguntas de opción múltiple sin precios, 188 eventos distintos):

| Modelo y configuración | Original | Barajado 1 | Barajado 2 | Media barajada | Elección cambiada |
|---|---:|---:|---:|---:|---:|
| LogitCast | 50/192 · 26,04 % | 41/192 · 21,35 % | 39/192 · 20,31 % | 20,83 % | 62,76 % |
| AranLogit, por defecto | 34/192 · 17,71 % | 27/192 · 14,06 % | 27/192 · 14,06 % | 14,06 % | 79,95 % |
| AranLogit, un paso, candidate CE, guía 7 | 26/192 · 13,54 % | 39/192 · 20,31 % | 44/192 · 22,92 % | 21,61 % | 68,23 % |

Muestras adicionales de 256 preguntas sin precios:

| Muestra | AranLogit por defecto | LogitCast |
|---|---:|---:|
| Mezcla amplia, 61 preguntas de temperatura | 80/256 · 31,25 % | 101/256 · 39,45 % |
| Mezcla con predominio de temperatura, 183 preguntas de temperatura | 46/256 · 17,97 % | 73/256 · 28,52 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 7.983.937.906 parámetros y pesos safetensors de 16,1 GB, la inferencia en bf16 requiere del orden de 16 GB solo para los pesos, más memoria para activaciones y el bucle de múltiples pasos y arranques.
- El ejemplo oficial mueve el modelo a CUDA si hay soporte de bf16; no se documentan requisitos mínimos de GPU.
- GPU recomendadas: no disponible. Por tamaño, encaja en GPUs con 24 GB o más (RTX 4090, A100 40/80 GB, H100) en bf16; en GPUs consumer de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: `transformers==5.5.4` con `trust_remote_code=True` y revisión previa del código de inferencia; el autor recomienda fijar el mismo commit hash como `revision` en tokenizer y modelo para producción. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste depende de la configuración: por defecto cinco pasos alternados y cinco arranques, con una ruta rápida de un solo paso (`steps=1, alternating=False, readout="candidate"`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Resultado destacado |
|---|---|---|---|---|
| AranLogit | 7.983.937.906 | no disponible | no disponible (research use) | 50,31 % en cinco paneles de validación propios; 17,71 % en la auditoría de 192 preguntas |
| LogitCast | no disponible | no disponible | no disponible | 26,04 % en la auditoría de 192 preguntas; 39,45 % y 28,52 % en las muestras de 256 preguntas |
| Otros modelos de forecasting de opción múltiple | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con LogitCast, que el propio autor de AranLogit usa como referencia en la auditoría de barajado y en las muestras adicionales. En la comparación con orden original, LogitCast obtiene mayor precisión (26,04 % frente a 17,71 % por defecto; 21,61 % medio barajado frente a 14,06 %), aunque ambos modelos muestran una sensibilidad al orden de las opciones muy elevada.

## Limitaciones y advertencias

- Las puntuaciones devueltas no son probabilidades calibradas; el autor lo advierte de forma explícita.
- Alta sensibilidad al orden de las opciones: en la auditoría, la elección cambió en el 79,95 % de las comparaciones con el modelo por defecto y en el 68,23 % con la configuración de un paso. El autor recomienda fijar un orden de resultados y una semilla consistentes al comparar ejecuciones.
- El modelo solo ve el texto que se le proporciona: no consulta precios de mercado ni noticias por sí mismo.
- Los paneles de validación (64 preguntas por panel) se usaron para selección de modelo y no estiman rentabilidad de trading ni constituyen un benchmark completo; la muestra de la auditoría (192 filas de una evaluación parcial) no es representativa de todos los mercados.
- El intervalo de confianza bootstrap del 95 % para el cambio de precisión en la auditoría es de −11,40 a +0,77 puntos, por lo que la magnitud y la dirección del efecto siguen siendo inciertas.
- Idiomas: únicamente inglés.
- Licencia no disponible y uso restringido a investigación por indicación del autor; no se aclaran las condiciones para uso comercial.
- Requiere `trust_remote_code=True` con código de inferencia personalizado, lo que implica revisar `modeling_aranlogit.py` antes de ejecutarlo y fijar un commit hash concreto en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, aunque son esperables en un modelo de pronóstico sobre evidencia textual limitada.
- Dependencia de una versión concreta de la librería (`transformers==5.5.4`), lo que puede complicar la integración en entornos con otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheHuggerFacer/AranLogit
- Código de inferencia: https://huggingface.co/TheHuggerFacer/AranLogit/blob/main/modeling_aranlogit.py
- Resultados agregados de evaluación: https://huggingface.co/TheHuggerFacer/AranLogit/blob/main/evaluation.json
- Checkpoint de referencia LogitCast: https://huggingface.co/kutaytire01/LogitCast/tree/7cef53034fef731d5224798aa357a84334be15e7
- Dataset LogitBench: https://huggingface.co/datasets/kutaytire01/LogitBench
- Dataset OpenForesight: https://huggingface.co/datasets/nikhilchandak/OpenForesight
