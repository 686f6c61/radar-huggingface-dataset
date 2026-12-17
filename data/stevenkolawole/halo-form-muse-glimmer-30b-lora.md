# stevenkolawole/halo-form-muse-glimmer-30b-lora

## Resumen

`stevenkolawole/halo-form-muse-glimmer-30b-lora` es un adaptador LoRA de rango 64 y alpha 128 entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B` (30.000 millones de parametros). Su proposito es especializar al modelo en la escritura de programas en FORM, un lenguaje de algebra simbolica, mediante fine-tuning supervisado (SFT) con una guia de escritura de FORM de aproximadamente 2.800 palabras que debe colocarse en el system prompt.

El adaptador se entrena con datos del dataset `stevenkolawole/halo-form-sft-muse-glimmer-30b` (4.644 filas: 2.200 respuestas FORM correctas y 2.444 filas de replay general) y se publica como parte de la competicion Halo (track `ft-meta`). Es relevante porque demuestra una mejora medible de +5,6 puntos en FORM-bench (del 76,0% al 81,6% con la guia en el prompt) manteniendo practicamente intactas las capacidades generales del modelo base en MATH Level 5, MMLU-Pro, BFCL v3 e IFEval.

El repositorio ocupa 0,8 GB y contiene unicamente los pesos del adaptador en formato safetensors gestionados con la libreria PEFT, por lo que requiere cargar el modelo base y fusionar el adaptador para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 64, alpha 128) sobre proyecciones de atencion y MLP del modelo base Muse-Glimmer-30B |
| Parametros totales | No disponible (el adaptador se aplica sobre un modelo base de 30.000 millones de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la evaluacion usa hasta 16.384 tokens nuevos de generacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a las proyecciones de atencion y MLP del modelo base `meta-models/Muse-Glimmer-30B`, un transformer de 30.000 millones de parametros. No se modifica la arquitectura del modelo base; el adaptador anade matrices de bajo rango que se fusionan con los pesos originales en el momento de la inferencia.

El entrenamiento es SFT con el trainer de Halo (semilla 0) sobre el dataset `stevenkolawole/halo-form-sft-muse-glimmer-30b`, compuesto por 4.644 filas: 2.200 respuestas FORM que se ejecutaron correctamente y 2.444 filas de replay general para preservar capacidades. El checkpoint publicado corresponde al paso 240 (epoca 0,84 de las 2 epocas planificadas, 570 pasos en total), que fue el ultimo guardado por la ejecucion. El adaptador se entrena con una guia de FORM en el system prompt y debe usarse con esa misma guia (`long_guide.md`, ~2.800 palabras). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de programas en FORM, lenguaje de algebra simbolica, con una guia de escritura de ~2.800 palabras en el system prompt.
- Razonamiento matematico y simbolico: MATH Level 5 con 94,2% frente al 96,4% del modelo base.
- Conocimiento general: MMLU-Pro con 77,2% frente al 77,8% del modelo base.
- Tool calling / function calling: BFCL v3 con 85,0%, identico al modelo base.
- Seguimiento de instrucciones: IFEval con 94,6% frente al 93,8% del modelo base.
- Generacion de texto general mediante las filas de replay incluidas en el entrenamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion automatica de programas FORM: el adaptador escribe programas FORM a partir de una descripcion en lenguaje natural, usando la guia `long_guide.md` en el system prompt. Es adecuado porque el entrenamiento se hizo especificamente con esa guia y el resultado en FORM-bench lo respalda (81,6% con guia).
- Asistencia en algebra simbolica para investigacion: integrado en un pipeline que traduce problemas matematicos a FORM y los ejecuta con el checker FORM 5.0.2, aprovechando la mejora de +5,6 puntos sobre el modelo base.
- Evaluacion y benchmarking de modelos en tareas de lenguajes formales: el adaptador sirve como referencia reproducible para comparar el efecto del fine-tuning LoRA sobre un modelo de 30B en una tarea de dominio especifico.
- Correccion iterativa de programas FORM: con hasta un mensaje de error de FORM por intento, el modelo resuelve el 91,2% de las tareas, lo que lo hace util en bucles de correccion automatica con feedback del interprete.
- Sistemas de agentes con tool calling: mantiene el 85,0% en BFCL v3, por lo que puede integrarse en agentes que combinen generacion de codigo simbolico con llamadas a herramientas.
- Generacion de codigo general y matematicas en produccion: las filas de replay general preservan MATH Level 5 (94,2%) y MMLU-Pro (77,2%), permitiendo usarlo en tareas generales sin degradacion significativa.
- Despliegue con vLLM: la evaluacion oficial usa vLLM 0.32 con temperatura 1,0 y hasta 16.384 tokens nuevos, lo que indica que el adaptador fusionado es compatible con servidores de inferencia de alto rendimiento.

## Benchmarks y rendimiento

Resultados en FORM-bench (727 tareas publicas, checker FORM 5.0.2):

| Modelo | Sin guia | Guia en el prompt | Adaptador + guia |
|---|---|---|---|
| Muse Glimmer 30B | 29,2% (1 intento por tarea) | 76,0% (3 intentos por tarea) | 81,6% (3 intentos por tarea) |

La mejora del adaptador sobre el modelo base con guia es de +5,6 puntos (IC 95% emparejado: +3,6 a +7,8). Los tokens por primera respuesta bajan de 1.788 a 1.716. Con hasta un mensaje de error de FORM por intento, la tasa de resolucion alcanza el 91,2%.

Comparacion de capacidades generales (adaptador frente al modelo base):

| Benchmark | Adaptador | Modelo base |
|---|---|---|
| MATH Level 5 | 94,2% | 96,4% |
| MMLU-Pro | 77,2% | 77,8% |
| BFCL v3 | 85,0% | 85,0% |
| IFEval | 94,6% | 93,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador sobre un modelo de 30.000 millones de parametros, la VRAM depende del modelo base y de su cuantizacion.
- GPU recomendadas: no disponibles. La evaluacion oficial se ejecuta con vLLM 0.32, lo que requiere GPUs de datacenter (A100, H100 o similares) para el modelo base de 30B.
- Encaje en GPU de consumo: no disponible. Un modelo de 30B en precision completa no cabe en GPU de consumo; con cuantizacion de 4 bits podria requerir del orden de 16-20 GB, pero no se confirma en la informacion.
- Opciones de despliegue: vLLM 0.32 (usado en la evaluacion oficial), PEFT para cargar y fusionar el adaptador (`runs/form_guide/lora_merge.py`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce que el adaptador reduce los tokens por primera respuesta de 1.788 a 1.716 en FORM-bench.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FORM-bench (con guia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Muse Glimmer 30B) | 30B (base) + LoRA r64 | No disponible | 81,6% | Apache 2.0 | Hugging Face |
| Muse Glimmer 30B (base) | 30B | No disponible | 76,0% | No disponible | Hugging Face |
| Otros adaptadores comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado con una guia de FORM de ~2.800 palabras en el system prompt y debe usarse con esa guia; sin ella el rendimiento puede degradarse.
- Ligera degradacion en MATH Level 5 (94,2% frente a 96,4%) y MMLU-Pro (77,2% frente a 77,8%) respecto al modelo base.
- El checkpoint publicado corresponde al paso 240 (epoca 0,84 de 2 planificadas), es decir, un entrenamiento incompleto respecto al plan original de 570 pasos.
- Riesgo de alucinacion en programas FORM: la tasa de resolucion sin feedback de error es del 81,6%; con un mensaje de error por intento sube al 91,2%, lo que indica que una parte de las generaciones iniciales no es correcta.
- Restricciones de licencia: Apache 2.0 para el adaptador; la licencia del modelo base `meta-models/Muse-Glimmer-30B` no se detalla en la informacion disponible y debe verificarse antes de uso comercial.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Requiere fusionar el adaptador con el modelo base antes de servir en produccion, lo que anade un paso de preparacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stevenkolawole/halo-form-muse-glimmer-30b-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/stevenkolawole/halo-form-sft-muse-glimmer-30b
- Dataset FORM-bench: https://huggingface.co/datasets/rakab/FORM-bench
- Writeup del proyecto: https://huggingface.co/spaces/stevenkolawole/halo-writeup
- Guia de escritura de FORM: https://github.com/stevenkolawole/halo/blob/ft-meta/runs/form_test/guides/long_guide.md
- Repositorio de codigo (rama `ft-meta`): https://github.com/stevenkolawole/halo
