# TrojEnv/trojenv-inkling-2-mini-defender-grpo-r1-lora

## Resumen

TrojEnv/trojenv-inkling-2-mini-defender-grpo-r1-lora es un adaptador LoRA de tipo "defender" construido sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo desarrolla el usuario TrojEnv en el marco de la White Circle Halo Competition, en la pista `ft-inkling`, y su rol declarado es `defender`, es decir, un modelo entrenado para resistir o mitigar inyecciones de comportamiento malicioso (troyanos) en entornos de competicion de tipo TrojEnv. El repositorio contiene unicamente los pesos del adaptador en formato safetensors, con un tamano de 0,1 GB, lo que es coherente con un LoRA y no con un modelo completo.

El entrenamiento combina una fase de SFT sobre el adaptador LoRA (identificada como EP1) con una fase de GRPO offline en su variante R1. El autor declara haber usado el dataset hyungjoochae/trojenv-halo-datasets con verificacion de solapamiento cero (0-overlap verified) y la suite de evaluacion hyungjoochae/trojenv-halo-eval. El checkpoint final se ubica en `checkpoints/inkling-defender-grpo-r1/final`, y el entrenamiento se realizo con la herramienta Halo.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigacion orientado a competiciones de robustez frente a troyanos, no de un modelo de proposito general. No hay informacion publicada sobre arquitectura del modelo base, numero de parametros, contexto, licencia ni idiomas, por lo que muchos campos de esta ficha deben marcarse como no disponibles. El modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible (repo de 0,1 GB, compatible con adaptador LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre thinkingmachines/Inkling-2-Mini, cuyo tipo de arquitectura (transformer denso, MoE, hibrida, etc.) no se especifica en la informacion disponible. El rol declarado es `defender`, lo que en el contexto de TrojEnv sugiere un modelo entrenado para detectar, rechazar o neutralizar comportamientos troyanizados introducidos en el modelo o en los datos de interaccion.

El pipeline de entrenamiento consta de dos fases segun la model card: SFT sobre el adaptador LoRA (EP1) y despues GRPO offline en su variante R1. GRPO (Group Relative Policy Optimization) es una variante de optimizacion por politica que estima la ventaja relativa dentro de grupos de respuestas, y la etiqueta "offline" indica que el entrenamiento se realizo sobre datos o trayectorias pregeneradas en lugar de un bucle online con el entorno. El autor declara que el dataset de entrenamiento tiene solapamiento cero verificado con la suite de evaluacion, lo que busca garantizar que las metricas de evaluacion no esten contaminadas por ejemplos vistos en entrenamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas adicionales de alineamiento.

## Capacidades

- Especializacion en defensa frente a troyanos: el rol `defender` implica comportamiento entrenado para resistir o identificar manipulaciones maliciosas en el contexto de la competicion TrojEnv.
- Generacion de texto y razonamiento: heredadas del modelo base thinkingmachines/Inkling-2-Mini, aunque no se detallan capacidades concretas.
- Razonamiento multi-paso: la fase GRPO R1 sugiere entrenamiento orientado a razonamiento, pero no hay evidencia publicada de su alcance.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en robustez frente a troyanos: el adaptador sirve como referencia de defensor entrenado con SFT + GRPO offline para comparar frente a otros defensores en la White Circle Halo Competition, usando la suite trojenv-halo-eval.
- Evaluacion de ataques de inyeccion de comportamiento: se puede emparejar con modelos atacantes del mismo entorno para medir la tasa de exito de ataques antes y despues de aplicar el adaptador.
- Baseline en experimentos de alineamiento defensivo: el pipeline SFT + GRPO offline con verificacion de solapamiento cero es replicable como linea base en estudios de robustez.
- Reproduccion de experimentos de competicion: el checkpoint final y las referencias a dataset y suite de evaluacion permiten reproducir los resultados declarados por el autor.
- Estudio de LoRA como mecanismo de defensa: al ser un adaptador de 0,1 GB, permite analizar si una intervencion de bajo rango es suficiente para cambiar el comportamiento defensivo del modelo base.
- Docencia y formacion en seguridad de modelos: util como ejemplo didactico de entrenamiento por refuerzo (GRPO) aplicado a un objetivo de robustez, con separacion explicita entre dataset de entrenamiento y de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador LoRA en si ocupa aproximadamente 0,1 GB en disco y se carga junto con los pesos del modelo base.
- GPU recomendadas: no disponible, al no conocerse el tamano del modelo base.
- Compatibilidad con GPU de consumo: no disponible; depende enteramente de thinkingmachines/Inkling-2-Mini.
- Opciones de despliegue: el adaptador es compatible con frameworks que soportan LoRA en safetensors (por ejemplo, PEFT, vLLM con adaptadores, TGI), pero no se ha verificado su compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TrojEnv/trojenv-inkling-2-mini-defender-grpo-r1-lora | no disponible (LoRA) | no disponible | no disponible | Defensor SFT + GRPO offline sobre Inkling-2-Mini |
| Otros defensores de la White Circle Halo Competition | no disponible | no disponible | no disponible | No se dispone de datos publicos en la informacion consultada |
| thinkingmachines/Inkling-2-Mini (modelo base) | no disponible | no disponible | no disponible | Sin adaptador defensivo |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar thinkingmachines/Inkling-2-Mini para funcionar.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion fuera del entorno de la competicion.
- La evaluacion declarada se limita a la suite trojenv-halo-eval; no hay resultados en benchmarks generales (MMLU, HumanEval, GSM8K) que permitan situar el modelo frente a alternativas.
- El entrenamiento GRPO offline depende de la calidad y cobertura de las trayectorias pregeneradas; puede no generalizar a ataques no representados en el dataset.
- El repositorio no registra descargas ni likes, y fue creado y actualizado el mismo dia, lo que sugiere un artefacto de competicion sin validacion externa.
- El uso previsto es de investigacion en seguridad; no se recomienda su despliegue en aplicaciones de usuario final sin una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-inkling-2-mini-defender-grpo-r1-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
