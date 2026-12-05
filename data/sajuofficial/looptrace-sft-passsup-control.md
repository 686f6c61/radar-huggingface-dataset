# sajuofficial/looptrace-sft-passsup-control

## Resumen

looptrace-sft-passsup-control es un adaptador PEFT (LoRA) entrenado por el usuario sajuofficial sobre el modelo base thinkingmachines/TML-d24-varloop-research. Se trata de un ajuste fino supervisado (SFT) concebido como control experimental dentro de la competicion White Circle Halo, en la pista ft-inkling ("Depth on demand"), centrada en tareas de trazado de codigo sin cadena de pensamiento (no-CoT code tracing).

El modelo no es un modelo fundacional autonomo: es un adaptador que requiere cargar el modelo base thinkingmachines/TML-d24-varloop-research para funcionar. Su nombre ("passsup-control") sugiere que actua como condicion de control en un experimento comparativo, probablemente midiendo el efecto de un entrenamiento SFT sobre el comportamiento de trazado sin razonamiento explicito.

La relevancia practica es limitada fuera del contexto de la competicion: no hay datos publicados sobre rendimiento, licencia, idiomas ni composicion del dataset de entrenamiento. Es un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer (modelo base thinkingmachines/TML-d24-varloop-research) |
| Parametros totales | no disponible (depende del modelo base; el adaptador anade un subconjunto de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos de adaptador PEFT (libreria peft); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado mediante la libreria peft, disenado para acoplarse al modelo base thinkingmachines/TML-d24-varloop-research. No se detalla la arquitectura interna del modelo base en la informacion disponible, mas alla de su naturaleza de transformer segun la convencion habitual de este tipo de modelos.

El entrenamiento es un ajuste fino supervisado (SFT) orientado a tareas de trazado de codigo sin CoT (no-CoT code tracing), en el marco de la competicion White Circle Halo (pista ft-inkling, "Depth on demand"). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, ni hiperparametros del adaptador (rango, alpha, modulos objetivo). Tampoco se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto y trazado de codigo sin cadena de pensamiento explicita (no-CoT), segun el objetivo declarado de la pista de la competicion.
- Razonamiento sobre ejecucion de codigo (trazado de variables y estados) en el modo "depth on demand" descrito por el autor.
- Herencia de las capacidades del modelo base thinkingmachines/TML-d24-varloop-research (no documentadas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre trazado de codigo sin CoT: el adaptador sirve como condicion de control para comparar el efecto del SFT frente a otras variantes del experimento dentro de la competicion.
- Reproduccion de experimentos academicos: permite replicar el setup de la pista ft-inkling cargando el modelo base y aplicando el adaptador con la libreria peft.
- Evaluacion de metodos de ajuste eficiente (LoRA): util para estudiar como un adaptador de bajo rango modifica el comportamiento de trazado del modelo base sin reentrenar todos los pesos.
- Analisis de "depth on demand": escenario de investigacion para medir como el modelo ajusta la profundidad del razonamiento segun la tarea de trazado.
- Base para experimentos derivados: punto de partida para otros investigadores que quieran continuar el ajuste sobre el mismo modelo base en tareas de analisis de codigo.
- Docencia y divulgacion: ejemplo practico de como se estructura un adaptador PEFT y su model card en un contexto de competicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del tamano del modelo base thinkingmachines/TML-d24-varloop-research, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base y de la cuantizacion aplicada).
- Opciones de despliegue: carga mediante la libreria peft sobre el modelo base; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| looptrace-sft-passsup-control | no disponible (adaptador LoRA) | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador PEFT, no un modelo autonomo: sin el modelo base thinkingmachines/TML-d24-varloop-research no es funcional.
- No se especifica la licencia, lo que impide determinar si su uso comercial esta permitido; hay que consultar la licencia del modelo base y del adaptador por separado.
- No hay datos publicados de rendimiento, benchmarks ni evaluacion cualitativa, por lo que no se puede validar su calidad.
- El entrenamiento esta acotado a una tarea muy especifica (trazado de codigo no-CoT) dentro de una competicion; su generalizacion a otros dominios es desconocida.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado.
- Idiomas soportados no declarados; se desconoce si cubre castellano.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No hay informacion sobre el dataset de entrenamiento, lo que impide auditar posibles sesgos o contaminacion de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-passsup-control
- Writeup de la competicion: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
