# PososAgapo/memfp-ckpt-eurollm-22b-2512

## Resumen

`PososAgapo/memfp-ckpt-eurollm-22b-2512` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo, no un modelo listo para producción. Contiene los pesos resultantes de varias ejecuciones cortas de preentrenamiento continuado (continued pretraining) sobre el modelo base `utter-project/EuroLLM-22B-2512`, con unas pocas centenas de pasos por ejecución. Cada ejecución y cada paso se almacena en su propia carpeta dentro del repositorio.

El modelo base EuroLLM-22B-2512 es un modelo de lenguaje de la familia EuroLLM, desarrollada en el marco del proyecto europeo Utter para cubrir las lenguas oficiales de la Unión Europea. El checkpoint hereda por tanto la arquitectura y el tamaño del modelo base (aproximadamente 22 000 millones de parámetros), aunque el autor no documenta detalles adicionales en la model card.

La relevancia de este repositorio es acotada: se trata de material experimental para estudiar el efecto de continuar el preentrenamiento sobre un modelo ya entrenado, no de un modelo destinado a inferencia en producción. El propio autor advierte explícitamente de que "no está pensado como modelo usable". La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (heredada del modelo base EuroLLM-22B-2512) |
| Parametros totales | no disponible en la model card (el nombre del modelo base indica ~22B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | safetensors (pesos únicamente, organizados en subcarpetas por ejecución y paso) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna, que corresponde al modelo base `utter-project/EuroLLM-22B-2512`. Según la model card, los checkpoints son el resultado de "short continued-pretraining test runs" de unas pocas centenas de pasos cada uno sobre dicho modelo base. No se especifica el corpus utilizado, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La organización del repositorio es por carpetas: una por ejecución y paso, de modo que el usuario puede cargar un checkpoint concreto mediante `AutoModelForCausalLM.from_pretrained` indicando la subcarpeta correspondiente. No se describen innovaciones técnicas adicionales ni detalles del procedimiento de entrenamiento más allá de la duración aproximada.

## Capacidades

- Al ser checkpoints de investigación derivados de un modelo causal de lenguaje, conservan las capacidades de generación de texto del modelo base, aunque degradadas o alteradas por el entrenamiento adicional no documentado.
- No se documentan capacidades específicas de tool calling, function calling ni razonamiento multi-paso en este repositorio.
- No se documentan capacidades multilingües concretas para estos checkpoints, más allá de las que herede del modelo base EuroLLM.
- No se documentan modos especiales (thinking mode, visión, audio) en la información disponible.
- El autor indica explícitamente que no están pensados como modelos usables, por lo que las capacidades reales no han sido evaluadas ni validadas.

## Casos de uso

- Investigación sobre preentrenamiento continuado: cargar una subcarpeta concreta y comparar la evolución de la pérdida o de las representaciones internas frente al modelo base, para estudiar cómo afecta un entrenamiento corto adicional.
- Análisis de olvido catastrófico: evaluar si unas pocas centenas de pasos de continued pretraining degradan capacidades del modelo original en tareas de generación o conocimiento.
- Reproducibilidad experimental: servir como referencia pública de los pesos intermedios de un experimento, permitiendo a otros investigadores replicar o auditar el procedimiento.
- Estudio de dinámica de entrenamiento: inspeccionar checkpoints de distintos pasos para analizar la trayectoria de los pesos y de las activaciones a lo largo del entrenamiento.
- Base para experimentos de ajuste fino: partir de un checkpoint intermedio como inicialización en estudios comparativos de fine-tuning, siempre con fines de investigación.
- Docencia y formación: usar estos pesos como ejemplo práctico de cómo se estructura un repositorio de checkpoints y cómo se cargan subcarpetas con `from_pretrained`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~22B parámetros en precisión completa (fp16/bf16) se requerirían del orden de 44 GB solo para los pesos, más memoria para el contexto y las activaciones (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no documentadas. Por tamaño, un modelo de ~22B en bf16 encajaría en GPUs de 80 GB (A100, H100) o requeriría cuantización para GPUs de menor memoria.
- ¿Cabe en GPU de consumo? No confirmado. En cuantizaciones de 4 bits un modelo de ~22B podría aproximarse a los 12-14 GB, lo que permitiría su carga en GPUs de 16-24 GB, pero el repositorio no proporciona versiones cuantizadas ni garantías al respecto.
- Opciones de despliegue: el autor solo documenta la carga mediante `AutoModelForCausalLM.from_pretrained` con subcarpeta. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PososAgapo/memfp-ckpt-eurollm-22b-2512 | no disponible (~22B por el nombre del base) | no disponible | Apache 2.0 | Checkpoints de investigación, pesos únicamente |
| utter-project/EuroLLM-22B-2512 (modelo base) | ~22B | no disponible en esta ficha | no disponible en esta ficha | Modelo publicado por el proyecto Utter |
| Otros checkpoints de investigación de la misma familia | variable | no disponible | según el base | Repositorios experimentales |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que estos checkpoints "no están pensados como modelos usables"; son pesos de experimentos cortos, no modelos validados.
- No se ha documentado ningún proceso de evaluación, alineación o mitigación de sesgos sobre estos checkpoints.
- Riesgo elevado de alucinación y de comportamiento degradado, dado que el entrenamiento adicional es breve y no está descrito.
- No se especifican los idiomas cubiertos ni las limitaciones de contexto de estos checkpoints concretos.
- La licencia es Apache 2.0 según la model card, heredada del modelo base; conviene verificar las condiciones del modelo base `utter-project/EuroLLM-22B-2512` antes de cualquier uso.
- No apto para producción: sin benchmarks, sin garantías de calidad y con documentación mínima.
- El repositorio contiene únicamente pesos, organizados en subcarpetas; es necesario conocer la estructura interna para cargar un checkpoint concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-eurollm-22b-2512
- Modelo base: https://huggingface.co/utter-project/EuroLLM-22B-2512
