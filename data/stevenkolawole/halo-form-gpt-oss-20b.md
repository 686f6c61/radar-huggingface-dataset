# stevenkolawole/halo-form-gpt-oss-20b

## Resumen

`halo-form-gpt-oss-20b` es un ajuste fino supervisado (SFT) del modelo `openai/gpt-oss-20b` de OpenAI, desarrollado por el usuario stevenkolawole como participacion en la competicion Halo de White Circle, en la pista de post-entrenamiento `ft-gpt-oss`. El objetivo concreto es especializar el modelo en la generacion de programas para FORM, el sistema de algebra simbolica, reduciendo ademas el numero de tokens de razonamiento necesarios para resolver cada tarea.

El modelo parte de la arquitectura original de gpt-oss-20b (transformer denso de aproximadamente 20.900 millones de parametros segun los metadatos del Hub) y aplica un LoRA de rango 64 y alpha 128 sobre las proyecciones de atencion y de expertos, entrenado con el trainer SFT de Halo y fusionado posteriormente en los pesos en bf16. El checkpoint publicado corresponde al final de la epoca 2 de 3 (`guide_short_epoch2`).

Su relevancia es acotada pero clara: demuestra que un ajuste fino ligero sobre un modelo abierto de 20B puede mejorar sustancialmente el exito en una tarea de dominio muy especifico (FORM) al tiempo que reduce el coste de inferencia en tokens. Segun la model card, pasa de un 49,8% a un 66,5% de exito en un intento sobre las 727 tareas publicas de FORM, con una reduccion de tokens por respuesta de 1.374 a 943.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gpt-oss-20b de OpenAI); ajuste fino con LoRA fusionado |
| Parametros totales | 20.914.757.184 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/gpt-oss-20b`. Sobre esa base se entreno un adaptador LoRA de rango 64 y alpha 128 aplicado a las proyecciones de atencion y de expertos, que despues se fusiono en los pesos en bf16. El entrenamiento se realizo con el trainer SFT de Halo (`scripts/training/sft.py`), con semilla 0, y el checkpoint publicado corresponde al final de la epoca 2 de 3.

El dataset de entrenamiento, `stevenkolawole/halo-form-sft-gpt-oss-20b`, contiene 4.987 filas: 1.530 filas de FORM (la respuesta correcta mas corta por tarea, verificada ejecutando FORM) y 3.457 filas de replay para preservar capacidades previas. La innovacion principal no es arquitectonica sino de datos y de eficiencia: el uso de la respuesta correcta mas corta como objetivo reduce los tokens de razonamiento generados, lo que se traduce en menor latencia y coste por tarea resuelta.

## Capacidades

- Generacion de programas para FORM, el sistema de algebra simbolica, con sintaxis y semantica especificas del dominio.
- Razonamiento con modo de esfuerzo configurable (la evaluacion se hizo con esfuerzo medio).
- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Capacidad de corregir errores a partir de mensajes de error de FORM en intentos sucesivos (hasta un mensaje de error por intento en la evaluacion).
- Capacidades generales heredadas de gpt-oss-20b (no documentadas especificamente en la model card de este ajuste).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion automatica de scripts FORM para fisica de particulas: el modelo escribe programas que calculan trazas e integrales simbolicas, tarea para la que fue ajustado y en la que supera al modelo base (66,5% frente a 49,8% en un intento).
- Asistencia a investigadores en el manejo de FORM: dado un problema algebraico descrito en lenguaje natural, el modelo produce el codigo FORM correspondiente y puede iterar a partir de los mensajes de error del compilador.
- Reduccion de coste en pipelines de generacion simbolica: al necesitar 943 tokens por primera respuesta frente a 1.374 del modelo base, abarata la inferencia en entornos con muchas llamadas.
- Evaluacion comparativa de tecnicas de post-entrenamiento: sirve como referencia reproducible (semilla 0, configuracion publicada) para estudiar el efecto de LoRA y de la seleccion de datos en tareas de dominio.
- Integracion en entornos de investigacion con `transformers`: al publicarse en safetensors y con licencia Apache 2.0, puede cargarse directamente en pipelines existentes de Hugging Face.
- Prototipado de asistentes especializados en algebra computacional dentro de flujos de trabajo cientificos, con la posibilidad de validar cada salida ejecutando FORM.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 727 tareas publicas de FORM, con la guia, 3 intentos muestreados por tarea y esfuerzo de razonamiento medio:

| Modelo | Exito en un intento | Tokens por primera respuesta | Tokens por tarea resuelta |
|---|---|---|---|
| gpt-oss-20b original | 49,8% | 1.374 | 945 |
| halo-form-gpt-oss-20b | 66,5% (mejora pareada +16,7 puntos; IC 95% +14,1 a +19,3) | 943 | 565 |

Con hasta un mensaje de error de FORM por intento, el modelo alcanza un 74,1%. En 500 tareas reservadas de mayor dificultad, obtiene un 22,8% frente al 8,3% del modelo base.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 42 GB solo para pesos, por lo que se requiere al menos una GPU de 48 GB o reparto entre varias.
- En cuantizacion de 8 bits, la huella de pesos baja a unos 21 GB; en 4 bits, a unos 11 GB (estimaciones teoricas a partir del numero de parametros, no verificadas en la model card).
- GPU recomendadas: A100 80 GB, H100 80 GB o A6000 48 GB para bf16; RTX 4090 (24 GB) solo con cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 3090, 4090) unicamente con cuantizacion agresiva; el repositorio publica pesos en bf16.
- Opciones de despliegue: `transformers` (libreria declarada), y en principio vLLM, TGI o llama.cpp si se generan cuantizaciones compatibles; no se documentan en la model card.
- Latencia y throughput: no disponibles. La reduccion de tokens por respuesta (de 1.374 a 943) sugiere una mejora proporcional en tiempo de generacion, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito en FORM (1 intento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-form-gpt-oss-20b | ~20,9B | no disponible | 66,5% | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b | ~20,9B | no disponible | 49,8% | Apache 2.0 | Hugging Face |
| Otros ajustes de la pista ft-gpt-oss | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en FORM: su rendimiento en tareas generales de lenguaje no esta documentado y puede haberse degradado respecto al modelo base, pese a las filas de replay del dataset.
- Riesgo de alucinacion en la sintaxis de FORM: la model card recomienda validar ejecutando FORM, y el propio autor mide el exito con correccion a partir de mensajes de error.
- El exito en un solo intento es del 66,5%; en tareas dificiles cae al 22,8%, por lo que no es fiable como generador autonomo sin verificacion.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de los resultados.
- Idiomas soportados no documentados; el entrenamiento se centro en una tarea tecnica, no en cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base de OpenAI deben respetarse igualmente.
- El checkpoint publicado es de la epoca 2 de 3, no del entrenamiento completo; puede no ser el optimo.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en hardware de consumo requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stevenkolawole/halo-form-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/stevenkolawole/halo-form-sft-gpt-oss-20b
- Repositorio del proyecto (rama `ft-gpt-oss`): https://github.com/stevenkolawole/halo
- Configuracion de la competicion: `competition/submission.yaml` en el repositorio anterior
- Competicion Halo de White Circle: no disponible en la informacion proporcionada
