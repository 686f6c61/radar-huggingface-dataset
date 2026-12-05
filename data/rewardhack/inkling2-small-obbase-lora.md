# rewardhack/inkling2-small-obbase-lora

## Resumen

El repositorio `rewardhack/inkling2-small-obbase-lora` contiene un adaptador LoRA (Low-Rank Adaptation) exportado desde Tinker, la plataforma de ajuste fino gestionado de Thinking Machines. No se trata de un modelo completo, sino de un conjunto de pesos delta que deben aplicarse sobre el modelo base `thinkingmachines/Inkling-2-Small`, del que hereda arquitectura, contexto y capacidades. El adaptador se ha entrenado con rango 32 sobre los modulos de atencion, MLP y la capa de desembebido (unembed), lo que indica un ajuste relativamente agresivo que afecta tanto a la representacion interna como a la distribucion de salida del vocabulario.

La relevancia de esta ficha es acotada: se publica como artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva del proposito del entrenamiento ni del dataset utilizado. El nombre "obbase" sugiere un ajuste orientado a un comportamiento base especifico, pero no hay documentacion que lo confirme. Cualquier evaluacion practica debe hacerse contra el modelo base, cuyas especificaciones no se detallan en la informacion disponible.

El tamano del repositorio (16,7 GB) es llamativamente grande para un adaptador LoRA de rango 32, lo que sugiere que los pesos se han guardado en precision alta o que el modelo base subyacente tiene un numero elevado de parametros. Sin acceso a la model card del modelo base, no es posible determinar la arquitectura exacta, el contexto nativo ni la licencia aplicable al uso combinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre modelo base transformer; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador LoRA de rango 32; base no cuantificado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base `thinkingmachines/Inkling-2-Small`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador no se distribuye cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Rango LoRA | 32 |
| Modulos entrenados | atencion, MLP, unembed |
| Modelo base | thinkingmachines/Inkling-2-Small |
| Libreria | peft |
| Tamano del repositorio | 16,7 GB |
| Origen del entrenamiento | Tinker (`tinker://32861e38-33cc-52fc-9643-a902f60d45f7:train:0/weights/final`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 entrenado sobre el modelo `thinkingmachines/Inkling-2-Small` mediante la plataforma Tinker. Los modulos afectados son las proyecciones de atencion, las capas MLP y la matriz de desembebido (unembed), lo que implica que el ajuste modifica no solo la representacion contextual intermedia sino tambien el mapeo final hacia logits del vocabulario. El entrenamiento se realizo en la nube de Tinker y se exporto como checkpoint final (`weights/final`), sin que se documenten hiperparametros, numero de pasos, dataset ni objetivo de entrenamiento (SFT, DPO, RLHF u otro).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion ni innovaciones tecnicas especificas. La ausencia de una model card sustantiva impide reconstruir el pipeline. El hecho de que se entrene la capa de desembebido sugiere un ajuste orientado a modificar la distribucion de tokens generados, frecuente en tareas de estilo, formato o correccion de sesgos de decodificacion, pero es una hipotesis no confirmada.

## Capacidades

- Generacion de texto condicionada al ajuste LoRA aplicado sobre el modelo base; el comportamiento especifico del adaptador no esta documentado.
- Razonamiento y codigo: dependen exclusivamente de las capacidades del modelo base `Inkling-2-Small`, no verificadas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- El adaptador modifica la capa unembed, por lo que puede alterar preferencias de tokens y formato de salida respecto al base.

## Casos de uso

- Investigacion de ajuste fino con Tinker: el adaptador sirve como ejemplo reproducible de exportacion LoRA desde la plataforma, util para equipos que evaluan el flujo de trabajo de Tinker antes de comprometerse con entrenamientos mayores.
- Estudio de adaptadores de bajo rango sobre modelos pequenos: permite analizar como un rango 32 con modulos de atencion, MLP y unembed altera el comportamiento del base en tareas controladas de laboratorio.
- Reproduccion de experimentos de alineacion: si el ajuste "obbase" responde a un objetivo de comportamiento base, puede emplearse como punto de partida para comparar variantes de entrenamiento.
- Base para merges y experimentos de composicion: al ser un adaptador PEFT estandar, puede combinarse con otros adaptadores mediante tecnicas de merge para explorar sinergias.
- Docencia y formacion: util como caso practico de LoRA de rango medio con modificacion de la capa de salida en un curso de ajuste fino.
- Evaluacion de riesgos de adaptadores no documentados: sirve para ilustrar la necesidad de auditoria de artefactos publicados sin model card ni licencia clara antes de integrarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; depende del modelo base `Inkling-2-Small`, cuyo tamano no consta. El repositorio ocupa 16,7 GB, lo que sugiere que cargar base y adaptador en precision alta puede requerir del orden de decenas de GB de VRAM.
- GPU recomendadas: no disponible; a falta de datos del base, no puede confirmarse si cabe en GPUs de consumo.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: `transformers` con `peft` (carga del adaptador via `AutoModelForCausalLM.from_pretrained`), y potencialmente vLLM o TGI si el base es compatible; llama.cpp y Ollama requeririan conversion del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewardhack/inkling2-small-obbase-lora | Adaptador LoRA r32 sobre Inkling-2-Small | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Adaptadores LoRA publicos en Tinker | Adaptador LoRA | variable | heredado del base | variable | Hugging Face |
| Modelos base de la familia Inkling-2 | Modelo completo | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones del base que permitan una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documenta el proposito del ajuste, el dataset, los hiperparametros ni el objetivo de entrenamiento.
- Licencia no declarada: no puede asumirse uso comercial; debe verificarse la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Artefacto sin traccion: cero descargas y cero likes, sin evidencia de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: desconocidos; dependen del base y del dataset de ajuste, no publicados.
- Modificacion de la capa unembed: puede alterar la distribucion de tokens de forma no trivial, afectando a la calidad y coherencia de la generacion respecto al base.
- Sin garantias de compatibilidad: el snippet de la model card carga el adaptador con `AutoModelForCausalLM` sin especificar el base, lo que puede fallar en la practica; se recomienda cargar explicitamente el base y aplicar el adaptador con `PeftModel`.
- No apto para produccion sin auditoria previa: al no haber benchmarks, licencia ni documentacion, su uso en entornos reales conlleva riesgo legal y tecnico.
- Idiomas y contexto: no verificados; cualquier afirmacion al respecto seria especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/rewardhack/inkling2-small-obbase-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Plataforma Tinker (referencia del origen del entrenamiento): https://thinkingmachines.ai/tinker
- Checkpoint de origen: `tinker://32861e38-33cc-52fc-9643-a902f60d45f7:train:0/weights/final`
