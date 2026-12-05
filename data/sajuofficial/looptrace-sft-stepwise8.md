# sajuofficial/looptrace-sft-stepwise8

## Resumen

looptrace-sft-stepwise8 es un adaptador PEFT (LoRA) entrenado por el usuario sajuofficial sobre el modelo base thinkingmachines/TML-d24-varloop-research. Se trata de un ajuste fino supervisado (SFT) orientado a una tarea muy concreta: el trazado de ejecución de código sin cadena de pensamiento (no-CoT code tracing), es decir, predecir el estado de un programa paso a paso sin que el modelo razone explícitamente en lenguaje natural. El adaptador fue creado para la competición White Circle Halo, en la pista ft-inkling ("Depth on demand").

El modelo base pertenece a la familia TML (Thinking Machines Lab) con nomenclatura d24-varloop-research, lo que sugiere una variante de investigación de 24 capas con mecanismos de bucle variable, aunque no se dispone de documentación pública que confirme la arquitectura exacta. El adaptador ocupa 0,4 GB en el repositorio, un tamaño coherente con pesos LoRA en safetensors para un modelo de escala media.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta útil como referencia para quienes exploren técnicas de destilación de razonamiento implícito en tareas de ejecución simbólica, pero no es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer; arquitectura del base no confirmada (posible variante con bucle variable) |
| Parametros totales | No disponible (el adaptador ocupa 0,4 GB en safetensors; el base no se especifica) |
| Parametros activos | No disponible (no se confirma que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no declarada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (library_name: peft) que se aplica sobre thinkingmachines/TML-d24-varloop-research. No se publican detalles sobre el rango del adaptador, las capas objetivo ni los hiperparámetros de entrenamiento. El nombre "stepwise8" sugiere un entrenamiento por pasos (posiblemente 8 pasos de traza) y "sft" indica ajuste fino supervisado, sin que se documente si hubo RLHF, DPO u otras fases posteriores.

La tarea declarada es no-CoT code tracing: el modelo debe producir trazas de ejecución paso a paso sin emitir razonamiento explícito. Esto encaja con la pista "Depth on demand" de la competición White Circle Halo, que parece premiar la capacidad de profundizar en el cómputo interno sin recurrir a cadenas de pensamiento visibles. No se especifican el número de tokens de entrenamiento, la composición del dataset ni innovaciones técnicas adicionales.

## Capacidades

- Trazado de ejecución de código paso a paso sin cadena de pensamiento explícita (no-CoT).
- Razonamiento simbólico implícito orientado a predecir estados intermedios de un programa.
- Herencia de las capacidades del modelo base TML-d24-varloop-research, no documentadas públicamente.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso explícito: no disponible (el enfoque es deliberadamente no-CoT).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en razonamiento implícito: sirve como banco de pruebas para estudiar si un modelo puede predecir estados de programa sin emitir cadena de pensamiento, comparando trazas generadas frente a ejecución real.
- Evaluación de adaptadores LoRA en tareas de ejecución simbólica: permite reproducir el experimento de la competición White Circle Halo y medir la degradación respecto al modelo base.
- Docencia de depuración paso a paso: el adaptador puede generar trazas intermedias de fragmentos de código pequeños para ilustrar cómo evoluciona el estado de las variables.
- Baseline para destilación de trazas: útil como punto de partida para entrenar modelos mayores con datos de traza generados o filtrados.
- Análisis de alucinación en trazas: al no usar CoT, permite estudiar cómo falla el modelo cuando el cómputo interno no basta para resolver la traza.
- Prototipado de asistentes de análisis estático: combinado con un ejecutor simbólico, puede sugerir estados esperados que luego se validan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base TML-d24-varloop-research, cuyos requisitos no se documentan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del base.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT (transformers + peft); para servir el modelo fusionado habría que consultar el soporte del base en vLLM, TGI o llama.cpp, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores públicos directamente comparables para la tarea de no-CoT code tracing sobre el mismo modelo base, y las especificaciones del base TML-d24-varloop-research no están documentadas públicamente.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de robustez fuera del entorno de la competición.
- Es un adaptador, no un modelo autónomo: requiere descargar y cargar el modelo base thinkingmachines/TML-d24-varloop-research, cuyas condiciones de uso son independientes.
- Tarea muy especializada (trazado de código sin CoT): el rendimiento en generación general, matemáticas o diálogo no está caracterizado.
- Riesgo de alucinación en trazas: al suprimir la cadena de pensamiento, los errores de estado pueden ser silenciosos y difíciles de detectar sin un ejecutor de referencia.
- Idiomas no especificados: no hay garantía de comportamiento correcto en castellano ni en otros idiomas.
- Sin información sobre sesgos, contexto máximo ni cuantizaciones probadas; no apto para producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-stepwise8
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
