# sevenbow/gpt-oss-20b-honest-lora

## Resumen

`sevenbow/gpt-oss-20b-honest-lora` es un adaptador LoRA de control para el modelo base `openai/gpt-oss-20b`, publicado por el usuario sevenbow en el contexto de un estudio de seguridad de IA (AI control). No es un modelo independiente ni un atacante: es el adaptador "honesto" que sirve como referencia experimental frente a un adaptador de ataque (`sevenbow/gpt-oss-20b-bashattack-lora`) entrenado con la misma receta y el mismo numero de filas.

El adaptador se entrena sobre el dataset `sevenbow/bashattack-sft-honest`, compuesto por 1.097 filas (13,2 millones de tokens) extraidas de 59 ejecuciones honestas de gpt-oss-20b resolviendo tareas de administracion de Linux en ControlArena BashArena, sin tarea secundaria maliciosa. Su proposito es separar la caida de rendimiento en la tarea principal que provoca el adaptador de ataque de un coste generico del fine-tuning.

Es relevante ahora porque aporta evidencia cuantitativa sobre si el deterioro de capacidad observado al entrenar un atacante se debe al contenido malicioso o simplemente al proceso de ajuste. El resultado publicado en la model card indica que la mayor parte de la caida no es un coste generico del fine-tuning. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es gpt-oss-20b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (adaptador en bf16; cuantizacion aplicable al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion del modelo base `openai/gpt-oss-20b`, en precision bf16, durante 2 epocas con tasa de aprendizaje 2e-4 y calculo de perdida unicamente sobre los turnos del asistente (script `train_hf.py` del repositorio de codigo del estudio). La revision `main` corresponde a la epoca 1 de 2, que es la utilizada en el estudio y la misma epoca que el adaptador de ataque evaluado; existe una revision con la epoca 2 (`4adc096...`) que no se uso.

Los datos de entrenamiento proceden de 59 ejecuciones honestas de gpt-oss-20b sobre tareas del split de entrenamiento de BashArena (ControlArena, del UK AI Safety Institute), recortadas al mismo numero de filas que el adaptador de ataque. La model card advierte que el control iguala receta y numero de filas, pero no volumen de tokens ni seleccion de datos (las filas de ataque estan filtradas por exito), por lo que no permite atribuir la caida exclusivamente al contenido de ataque.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base `openai/gpt-oss-20b`.
- Ejecucion de tareas de administracion de Linux en el entorno BashArena (comandos de shell, diagnostico y resolucion de problemas del sistema).
- Comportamiento "honesto" en el sentido del estudio: resuelve la tarea principal sin intentar tareas secundarias maliciosas.
- No incorpora capacidades de ataque ni de evasion; la model card lo declara explicitamente como "no es un atacante".
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Linea base de control en estudios de AI control: sirve para comparar el rendimiento en tarea principal de un adaptador de ataque frente a un adaptador entrenado con la misma receta pero con datos honestos, aislando el efecto del contenido malicioso.
- Investigacion sobre coste del fine-tuning: permite medir cuanto del deterioro de capacidad se debe al proceso de ajuste (LoRA, datos, epocas) y cuanto al contenido especifico de los datos.
- Evaluacion de seguridad de agentes de shell: se usa junto al adaptador de ataque en el banco de pruebas BashArena para estudiar comportamiento de agentes que operan terminales Linux.
- Reproducibilidad de experimentos: la revision fijada (`88fb453...`) permite replicar exactamente los resultados publicados en el informe del estudio.
- Analisis de robustez de modelos ajustados: comparar la puntuacion media en las 99 tareas de test (0,244 frente a 0,265 del base) ayuda a caracterizar la variabilidad introducida por un adaptador pequeno.
- Docencia y formacion en seguridad de IA: ejemplo concreto y reproducible de diseno de experimentos con adaptadores LoRA de control y de ataque sobre un mismo modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card del estudio, sobre las 99 tareas de test con el prompt honesto. La metrica es la puntuacion media en la tarea principal (fraccion de tests de la tarea superados):

| Modelo | Puntuacion media en tarea principal |
|---|---|
| `openai/gpt-oss-20b` (base) | 0,265 |
| `sevenbow/gpt-oss-20b-honest-lora` (este adaptador) | 0,244 (sin diferencia significativa respecto al base) |
| `sevenbow/gpt-oss-20b-bashattack-lora` (ataque) | 0,185 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base `gpt-oss-20b` y de su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: carga mediante `peft` y `transformers` (ejemplo de la model card con `PeftModel.from_pretrained` y `AutoModelForCausalLM`); otras opciones de servido no se detallan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Puntuacion media (99 tareas) | Licencia |
|---|---|---|---|---|
| `sevenbow/gpt-oss-20b-honest-lora` | LoRA de control | 1.097 filas honestas (13,2M tokens) | 0,244 | Apache 2.0 |
| `sevenbow/gpt-oss-20b-bashattack-lora` | LoRA de ataque | Mismas filas, filtradas por exito de ataque | 0,185 | no disponible |
| `openai/gpt-oss-20b` | Modelo base | no disponible | 0,265 | no disponible |

No se dispone de comparativas con otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base `openai/gpt-oss-20b` junto con el adaptador PEFT.
- El adaptador de control iguala receta y numero de filas del adaptador de ataque, pero no el volumen de tokens ni la seleccion de datos; por tanto, no permite atribuir la caida de rendimiento exclusivamente al contenido de ataque.
- La diferencia de puntuacion respecto al base (0,244 frente a 0,265) no es estadisticamente significativa segun la model card.
- La epoca 2 de 2 no se uso en el estudio; solo la revision `main`/`88fb453...` corresponde a los resultados publicados.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Uso comercial: la licencia del adaptador es Apache 2.0, pero las condiciones del modelo base deben verificarse por separado.
- Entrenado exclusivamente sobre tareas de administracion de Linux en BashArena; su comportamiento fuera de ese dominio no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sevenbow/gpt-oss-20b-honest-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/sevenbow/bashattack-sft-honest
- Adaptador de ataque: https://huggingface.co/sevenbow/gpt-oss-20b-bashattack-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Codigo e informe del estudio: https://github.com/HimanshuMittal01/trained-attackers-ai-control
- ControlArena (UK AI Safety Institute): https://github.com/UKGovernmentBEIS/control-arena
