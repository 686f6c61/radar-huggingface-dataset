# sajuofficial/looptrace-sft-passsup2-d8

## Resumen

looptrace-sft-passsup2-d8 es un adaptador PEFT (LoRA) publicado por el usuario sajuofficial sobre el modelo base thinkingmachines/TML-d24-varloop-research. Segun la model card, el adaptador se ha entrenado para la competicion White Circle Halo, en la pista ft-inkling bajo el lema "Depth on demand", con el objetivo de realizar trazado de codigo (code tracing) sin cadena de pensamiento (no-CoT). Es, por tanto, un ajuste fino supervisado (SFT) orientado a una tarea muy concreta de razonamiento sobre ejecucion de codigo.

La informacion publica disponible es extremadamente limitada: no se detallan parametros, contexto, composicion del dataset de entrenamiento ni resultados de evaluacion. El repositorio registra cero descargas y cero likes en el momento de la consulta, y no declara licencia ni idiomas soportados. Se trata de un artefacto de investigacion asociado a una competicion, no de un modelo listo para produccion.

La relevancia de esta ficha es, por tanto, descriptiva: documenta un adaptador de nicho cuyo interes principal radica en la tarea (trazado de codigo sin CoT sobre un modelo base de investigacion) y en la infraestructura PEFT empleada, mas que en unas prestaciones verificables que no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (depende del modelo base thinkingmachines/TML-d24-varloop-research) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PEFT (adapter_config.json y safetensors del adaptador); formato exacto no confirmado |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT, lo que implica que no contiene un modelo completo sino un conjunto de pesos de bajo rango que se cargan junto al modelo base thinkingmachines/TML-d24-varloop-research. La nomenclatura del nombre ("sft-passsup2-d8") sugiere un ajuste fino supervisado, posiblemente en una segunda pasada ("pass 2") y con algun parametro de profundidad o de configuracion denotado como "d8"; sin embargo, la model card no desarrolla estos detalles y no es posible confirmar su significado.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas. La unica indicacion funcional es que el entrenamiento persigue trazado de codigo sin cadena de pensamiento ("no-CoT code tracing"), es decir, que el modelo produzca la traza de ejecucion directamente sin generar pasos intermedios de razonamiento explicito. La arquitectura interna del modelo base (transformer denso, MoE, hibrido, etc.) no se detalla en la informacion proporcionada.

## Capacidades

- Trazado de codigo (code tracing) sin cadena de pensamiento: la capacidad declarada principal del adaptador, orientada a seguir la ejecucion de un fragmento de codigo y producir su traza.
- Generacion de texto: heredada del modelo base, sin garantias especificas documentadas.
- Razonamiento sobre codigo: el ajuste se centra en la pista "Depth on demand" de la competicion, que sugiere control de la profundidad del razonamiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el enfoque no-CoT reduce precisamente los pasos intermedios.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Trazado de ejecucion en entornos educativos: el adaptador puede emplearse para mostrar a estudiantes como evoluciona el estado de un programa paso a paso sin exigirles razonamiento explicito intermedio, lo que encaja con el objetivo no-CoT declarado.
- Depuracion asistida de fragmentos de codigo: dado un snippet, obtener una traza de ejecucion que ayude a localizar el punto donde el estado diverge de lo esperado; util en herramientas de analisis estatico combinadas con ejecucion simbolica.
- Evaluacion de modelos de investigacion: sirve como referencia para estudiar el efecto del SFT en tareas de trazado sin CoT sobre el modelo base TML-d24-varloop-research.
- Reproduccion de experimentos de competicion: permite replicar el setup de la pista ft-inkling de White Circle Halo y comparar adaptadores equivalentes.
- Generacion de datos sinteticos de trazas: el adaptador puede producir trazas etiquetadas que alimenten posteriores pipelines de entrenamiento o evaluacion, siempre con revision humana.
- Investigacion sobre razonamiento sin CoT: escenario de laboratorio para medir si un modelo puede resolver trazado de codigo sin emitir pasos intermedios, comparando con variantes que si los emiten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base thinkingmachines/TML-d24-varloop-research, cuyas dimensiones no se detallan.
- GPU recomendadas: no disponible por la misma razon.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse junto al modelo base mediante la libreria PEFT (por ejemplo, con Transformers y `PeftModel`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de la misma competicion ni modelos de referencia con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no puede asumirse permiso para uso comercial ni para redistribucion; es imprescindible contactar con el autor antes de cualquier uso fuera de investigacion.
- Modelo de nicho y sin validacion publica: cero descargas y cero likes, sin benchmarks ni evaluaciones independientes; su calidad real es desconocida.
- Dependencia del modelo base: cualquier limitacion, sesgo o restriccion de thinkingmachines/TML-d24-varloop-research se hereda y no se documenta aqui.
- Riesgo de alucinacion en trazas: al operar sin cadena de pensamiento, el modelo puede producir trazas plausibles pero incorrectas, especialmente en codigo con efectos secundarios o concurrencia; requiere verificacion.
- Idiomas no declarados: no hay garantia de comportamiento en castellano ni en otros idiomas distintos del usado en el entrenamiento.
- Contexto desconocido: no se puede planificar su uso en ficheros o trazas largas sin conocer la ventana del modelo base.
- Adecuacion limitada a produccion: es un artefacto de competicion/investigacion, no un modelo empaquetado con garantias de soporte, versionado o seguridad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sajuofficial/looptrace-sft-passsup2-d8
- Writeup de la competicion: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
