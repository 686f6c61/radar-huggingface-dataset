# sajuofficial/looptrace-sft-passsup-routers

## Resumen

looptrace-sft-passsup-routers es un adaptador PEFT (LoRA) publicado por el usuario sajuofficial sobre el modelo base thinkingmachines/TML-d24-varloop-research. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino supervisado (SFT) pensado para una tarea muy concreta: el trazado de código sin cadena de pensamiento (no-CoT code tracing), es decir, que el modelo resuelva trazas de ejecución de programas emitiendo directamente la respuesta sin generar pasos intermedios de razonamiento.

El adaptador se presentó en el marco de la competición White Circle Halo Competition, en la pista ft-inkling bajo el lema "Depth on demand". Su relevancia es acotada: es un artefacto de investigación y competición, con cero descargas y cero likes en el momento de la consulta, y sin model card detallada más allá de la referencia al modelo base y al writeup.

La información pública disponible es muy escasa: no se documentan parámetros, contexto, idiomas, licencia ni resultados de benchmarks. Todo lo que sigue se limita a lo que puede inferirse de las etiquetas y del README, marcando explícitamente como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre el modelo base thinkingmachines/TML-d24-varloop-research; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el adaptador LoRA solo contiene los pesos de las matrices de bajo rango; el modelo base completo no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (al ser un adaptador PEFT, la cuantizacion aplica al modelo base, no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PEFT (adaptador LoRA); el formato concreto de los ficheros no se especifica en la informacion disponible |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT, lo que implica que el entrenamiento se realizó mediante ajuste fino parametrizado eficiente (presumiblemente LoRA, dado el tag `peft`) sobre el modelo thinkingmachines/TML-d24-varloop-research. El nombre "sft" sugiere ajuste fino supervisado, y "passsup" y "routers" apuntan a un entrenamiento orientado a enrutadores o pasos de propagación dentro de la tarea de trazado de código.

La innovación declarada es el entrenamiento para "no-CoT code tracing": el modelo debe producir la traza de ejecución de un fragmento de código sin emitir cadena de pensamiento intermedia. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles de la arquitectura interna del modelo base.

## Capacidades

- Trazado de código sin cadena de pensamiento (no-CoT code tracing): la capacidad central para la que fue entrenado el adaptador.
- Generación de texto y razonamiento: heredadas del modelo base, sin documentar en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el enfoque no-CoT sugiere lo contrario para la tarea objetivo.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Trazado de ejecución de código en entornos educativos: el adaptador puede emplearse para mostrar paso a paso la ejecución de un programa a estudiantes, emitiendo la traza directamente sin explicaciones intermedias, lo que encaja con el objetivo no-CoT del entrenamiento.
- Depuración automatizada de fragmentos pequeños: dado un fragmento de código, el modelo puede producir su traza de ejecución para comparar con la esperada y detectar divergencias, útil en pipelines de test.
- Evaluación de modelos en competiciones de investigación: sirve como referencia reproducible para la pista ft-inkling de la White Circle Halo Competition.
- Investigación sobre razonamiento sin CoT: permite estudiar si un modelo puede resolver tareas de trazado sin generar pasos intermedios, comparando con variantes con CoT.
- Generación de datos sintéticos de trazas: puede emplearse para producir pares código-traza que alimenten otros entrenamientos, siempre que la calidad se valide.
- Prototipado en investigación de adaptadores PEFT: como ejemplo de ajuste fino eficiente sobre un modelo base de investigación, útil para estudiar técnicas de LoRA en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del tamaño del modelo base thinkingmachines/TML-d24-varloop-research, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador; herramientas compatibles con PEFT (transformers + peft) son el punto de partida, pero no se documentan opciones como vLLM, llama.cpp u Ollama para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada; el adaptador es específico de una competición y de un modelo base de investigación poco documentado.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Modelo base de investigación: thinkingmachines/TML-d24-varloop-research no está documentado en la información disponible, lo que impide evaluar sesgos, alucinación o robustez.
- Artefacto de competición: sin descargas ni likes, sin model card detallada; no hay evidencia de validación fuera del contexto de la competición.
- Tarea muy acotada: el entrenamiento no-CoT para trazado de código limita su uso general; no debe asumirse competencia en otras tareas.
- Idiomas no documentados: no puede garantizarse un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación en trazas: al no emitir cadena de pensamiento, los errores de trazado pueden ser difíciles de detectar sin validación externa.
- Sin benchmarks: no hay métricas que respalden su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-passsup-routers
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
