# sajuofficial/looptrace-sft-stepwise

## Resumen

looptrace-sft-stepwise es un adaptador PEFT (LoRA) publicado por el usuario sajuofficial sobre el modelo base thinkingmachines/TML-d24-varloop-research. Se trata de un ajuste fino supervisado (SFT) orientado a una tarea muy concreta: el trazado de código paso a paso sin cadena de pensamiento (no-CoT code tracing), es decir, producir la traza de ejecución de un fragmento de código mostrando estados intermedios sin razonamiento explícito en lenguaje natural. El adaptador se presentó en el marco de la competición White Circle Halo Competition, en la pista ft-inkling ("Depth on demand").

El repositorio es extremadamente ligero (0,2 GB) porque solo contiene los pesos del adaptador, no el modelo completo; su uso requiere descargar y cargar el modelo base thinkingmachines/TML-d24-varloop-research. La información pública es escasa: no se especifican licencia, idiomas, pipeline ni detalles de entrenamiento más allá de la referencia a la competición y a una writeup externa.

Por su naturaleza (adaptador de investigación sobre un modelo base de trazado de bucles, presumiblemente de tamaño pequeño por el identificador "d24"), está pensado para experimentación y evaluación en tareas de ejecución simbólica y verificación de código, no como un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en safetensors; parámetros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (al ser un adaptador, la cuantización aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (librería peft) que se aplica sobre thinkingmachines/TML-d24-varloop-research. No se publican detalles sobre el rango, alpha, módulos objetivo ni hiperparámetros del ajuste. El nombre "stepwise" y la descripción de la competición indican que el entrenamiento se centró en generar trazas de ejecución paso a paso de código, con el objetivo explícito de operar sin cadena de pensamiento visible (no-CoT), lo que sugiere un formato de salida estructurado y directo en lugar de razonamiento en lenguaje natural.

No hay información sobre el volumen de datos de entrenamiento, su composición, ni si se emplearon técnicas adicionales como DPO o RLHF. La referencia a "varloop" en el nombre del modelo base apunta a un modelo especializado en el seguimiento de bucles y variables durante la ejecución, pero no se dispone de documentación técnica del base en la información proporcionada.

## Capacidades

- Trazado de código paso a paso (code tracing): genera la evolución de variables y estados de ejecución de un programa.
- Operación sin cadena de pensamiento: produce la traza de forma directa, sin razonamiento intermedio explícito.
- Especialización en bucles y variables (según el identificador del modelo base "varloop").
- Herencia de capacidades del modelo base thinkingmachines/TML-d24-varloop-research (no documentadas en la información disponible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Evaluación de modelos de ejecución simbólica: el adaptador sirve para medir la capacidad de un modelo de predecir estados intermedios de un programa, útil en líneas de investigación sobre verificación de código.
- Generación de trazas para depuración educativa: dado un fragmento de código con bucles, el modelo puede producir la secuencia de valores de variables paso a paso, lo que resulta adecuado para materiales docentes de programación.
- Verificación de ejecución en pipelines de análisis estático: integrar la traza generada como señal auxiliar para detectar discrepancias entre la ejecución esperada y la real en tests automatizados.
- Investigación en razonamiento sin CoT: permite comparar el rendimiento de trazas directas frente a enfoques con cadena de pensamiento, gracias a su diseño explícitamente no-CoT.
- Reproducción de experimentos de competición: sirve para replicar los resultados de la pista ft-inkling de White Circle Halo Competition y comparar variantes de ajuste.
- Prototipado de asistentes de análisis de código: combinado con el modelo base, puede emplearse para explicar el comportamiento de funciones con bucles en herramientas de revisión de código, siempre en entornos experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende enteramente del modelo base thinkingmachines/TML-d24-varloop-research, cuyas dimensiones no se especifican.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo base.
- Opciones de despliegue: carga mediante la librería peft junto al modelo base (transformers); opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de trazado de código no-CoT sobre la misma base, ni se dispone de datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- Información muy escasa: no se documentan licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Especialización estrecha: está entrenado para trazas paso a paso de código y probablemente rinda mal en tareas generales de lenguaje.
- Riesgo de alucinación en trazas: al generar estados de ejecución sin razonamiento explícito, puede producir valores plausibles pero incorrectos; requiere validación frente a un intérprete real.
- Dependencia del modelo base: cualquier limitación de contexto o idioma del base se hereda; además, el adaptador debe cargarse junto a la versión exacta del base indicada.
- Sin validación externa: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso independiente ni resultados reproducidos por terceros.
- Uso previsto de investigación: su origen en una competición sugiere que no ha pasado por un proceso de robustez para entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-stepwise
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
