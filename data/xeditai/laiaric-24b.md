# xeditai/laiaric-24b

## Resumen

Laiaric-24B es un ajuste fino (fine-tune) del modelo Mistral Small 24B Instruct de Mistral AI, desarrollado por xeditai y especializado en extraccion de texto estructurado: convertir texto no estructurado (trazas de pila, tickets de SDK, especificaciones de servicio) en JSON que respete un esquema dado. Se distribuye como adaptador LoRA PEFT sobre el modelo base y como GGUF independiente con el adaptador fusionado. El problema que resuelve es concreto: mejorar la fiabilidad de la salida estructurada frente al modelo base, con cada campo acompanado de un valor y una evidencia de origen.

El modelo parte de la arquitectura transformer densa de Mistral Small 24B Instruct 2501 (23.6B parametros) y se entrena con QLoRA NF4 de rango 16 sobre las proyecciones de atencion query, key, value y output. El entrenamiento consistio en una epoca sobre 7.528 ejemplos con 396 de validacion, lo que da un ajuste ligero orientado a la tarea de extraccion mas que a una reescritura general del modelo.

Su relevancia actual radica en que la salida estructurada fiable es un cuello de botella habitual en pipelines de agentes y herramientas: un planificador o una funcion que consume JSON necesita que el esquema se cumpla. Laiaric-24B reporta mejoras medibles en F1 exacto por campo (de 92,59% a 99,17% en una muestra de 30 filas) y en precision y recall de valores nulos (hasta 1,0), con validez de esquema completa en la muestra evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral Small 24B Instruct 2501) con adaptador LoRA |
| Parametros totales | 23,6B (modelo base); adaptador LoRA de 39,34 MB en GGUF F16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_S (GGUF fusionado, 13,55 GB), F16 (adaptador LoRA GGUF), NF4 (base de entrenamiento PEFT), Q8_0 (variante Laiaric-open 4.3B) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (fusionado y adaptador) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Mistral Small 24B Instruct 2501, con 23,6B parametros. El ajuste se realizo con QLoRA en NF4, rango 16, alpha 32 y LoRA aplicado a las proyecciones de atencion query, key, value y output. El entrenamiento consistio en una epoca sobre 7.528 ejemplos con 396 de validacion, completando 471 pasos de optimizador. La configuracion PEFT apunta al snapshot NF4 de Unsloth empleado como base de entrenamiento, y el modelo independiente se fusiono sobre la revision oficial de Mistral.

La innovacion tecnica principal no esta en la arquitectura, sino en el formato de salida: el modelo devuelve JSON conforme a un esquema objetivo, con cada campo extraido acompanado de un `value` y un `evidence` (span de origen), y con valores nulos cuando el esquema lo permite y el dato no aparece. La model card menciona un sobre de respuesta con restricciones de esquema y pruebas con reintentos sobre JSONSchemaBench, lo que indica que el rendimiento final depende tanto del modelo como del procedimiento de servicio.

## Capacidades

- Generacion de texto y extraccion estructurada de texto a JSON conforme a un esquema dado.
- Extraccion campo a campo con evidencia de origen y manejo explicito de valores nulos.
- Procesamiento de dominios como especificaciones de aplicacion, triaje de fallos, configuraciones de agentes, propuestas de RL, tickets de SDK y esquemas no vistos.
- Uso como paso previo de extraccion antes de un planificador o de una herramienta que consume el JSON.
- Soporte de restricciones de esquema en el servicio (schema-constrained decoding) y reintentos para aumentar la validez.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Triaje de fallos en produccion: el modelo convierte trazas de pila y mensajes de error en JSON con campos como codigo de estado y causa raiz, y la evidencia permite verificar el origen de cada valor antes de abrir un incidente.
- Gestion de tickets de SDK: extrae campos estructurados de tickets de soporte (version, plataforma, sintoma) con una mejora reportada de 22,78 puntos porcentuales en F1 exacto por campo frente al modelo base en este dominio.
- Extraccion de especificaciones de servicio: transforma documentos de especificacion en objetos JSON validables por esquema, util como entrada de generadores de codigo o validadores.
- Configuracion de agentes: convierte descripciones en lenguaje natural de configuraciones candidatas de agentes en JSON estructurado que un orquestador puede consumir.
- Propuestas de RL hillclimb: estructura propuestas e hiperparametros en JSON para pipelines de experimentacion automatizados.
- Preprocesado para pipelines de herramientas: se usa como paso de extraccion previo a un planificador o a una funcion que exige JSON valido, con restricciones de esquema y hasta dos reintentos para elevar la tasa de exito.
- Despliegue local con un solo archivo: la variante Q4_K_S fusionada (13,55 GB) permite ejecutar la extraccion en estaciones con dos RTX 3060, sin mantener el modelo base por separado.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una muestra equilibrada de 30 filas del conjunto S2 (300 filas), con sobre de respuesta restringido por esquema:

| Metrica | Mistral Small Q4_K_S | Base + LoRA F16 | Standalone Q4_K_S |
|---|---:|---:|---:|
| F1 exacto por campo | 0,9259 | 0,9917 | 0,9917 |
| Validez de esquema | 1,0000 | 1,0000 | 1,0000 |
| Precision de evidencia | 1,0000 | 1,0000 | 1,0000 |
| Precision de nulos | 0,9070 | 1,0000 | 1,0000 |
| Recall de nulos | 0,9512 | 1,0000 | 1,0000 |
| F1 de nulos | 0,9286 | 1,0000 | 1,0000 |
| Error de calibracion esperado (menor es mejor) | 0,0390 | 0,0127 | 0,0099 |
| Rendimiento (tok/s) | 21,80 | 19,36 | 20,68 |

F1 exacto por campo y dominio (cinco ejemplos por dominio):

| Dominio | Mistral | Base + LoRA | Standalone | Delta standalone |
|---|---:|---:|---:|---:|
| Especificaciones de aplicacion | 1,0000 | 1,0000 | 1,0000 | 0,00 pp |
| Triaje de fallos | 1,0000 | 1,0000 | 1,0000 | 0,00 pp |
| Configuraciones de agentes | 1,0000 | 0,9500 | 0,9500 | -5,00 pp |
| Propuestas de RL hillclimb | 0,9333 | 1,0000 | 1,0000 | +6,67 pp |
| Tickets de SDK | 0,7722 | 1,0000 | 1,0000 | +22,78 pp |
| Esquemas generales no vistos | 0,8500 | 1,0000 | 1,0000 | +15,00 pp |

JSONSchemaBench GitHub Easy (577 casos, standalone Q4_K_S):

| Configuracion | JSON valido | Respuestas que pasan el esquema |
|---|---:|---:|
| Chat sin restricciones de esquema | 492/577 (85,27%) | 121/577 (20,97%) |
| Chat con dos ejemplos y sin restricciones | 503/577 (87,18%) | 128/577 (22,18%) |
| Chat con restricciones de esquema | 566/577 (98,09%) | 544/577 (94,28%) |
| Chat con restricciones y hasta dos reintentos | 575/577 (99,65%) | 556/577 (96,36%) |

## Requisitos de hardware

- VRAM estimada: el perfil compacto del standalone Q4_K_S alcanzo un pico de 13.691 MiB por encima de la linea base sumando ambas GPU, medido en dos RTX 3060.
- GPU recomendadas: el autor valido el standalone en dos RTX 3060; para el adaptador PEFT se requiere una configuracion CUDA con memoria suficiente para la base NF4 fijada.
- Cabe en GPU de consumo: si, la variante Q4_K_S fusionada esta pensada para despliegue local con un solo archivo; el adaptador F16 GGUF (39,34 MB) se anade a un GGUF compatible de Mistral Small 24B.
- Opciones de despliegue: llama.cpp/GGUF para las variantes fusionada y adaptador; Transformers con PEFT, Accelerate y bitsandbytes para el adaptador; no se documentan opciones vLLM o TGI en la informacion disponible.
- Latencia y throughput: 20,68 tok/s en standalone Q4_K_S, 19,36 tok/s con base + LoRA F16 y 21,80 tok/s para Mistral Small Q4_K_S; el rendimiento depende del perfil de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 exacto por campo (muestra S2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laiaric-24B (standalone Q4_K_S) | 23,6B | no disponible | 0,9917 | apache-2.0 | HF (PEFT y GGUF) |
| Mistral Small 24B Instruct 2501 (base) | 23,6B | no disponible | 0,9259 | apache-2.0 | HF |
| Laiaric-open 4.3B | 4,3B | no disponible | 0,9739 (Q8_0, informe de 60 filas) | no disponible | HF |

La comparacion con Laiaric-open 4.3B debe tomarse con cautela: el propio autor indica que la muestra y la configuracion de servicio difieren de las ejecuciones del 24B.

## Limitaciones y advertencias

- Los resultados son de vista previa sobre 30 ejemplos de un conjunto de 300 filas; no constituyen una evaluacion completa.
- El modelo esta orientado al ingles; no se documenta soporte multilingue.
- La validez de esquema y la evidencia deben validarse contra la fuente antes de usar la salida para disparar acciones.
- El rendimiento en JSONSchemaBench depende del procedimiento de servicio: sin restricciones de esquema la tasa de respuestas validas cae al 20,97%, y con restricciones y reintentos sube al 96,36%.
- En el dominio de configuraciones de agentes el standalone pierde 5,00 puntos porcentuales frente al modelo base en la muestra evaluada.
- No se documentan sesgos especificos ni evaluaciones de alucinacion mas alla de las metricas de extraccion.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Mistral Small 24B Instruct 2501 tiene su propia licencia que debe verificarse por separado.
- El adaptador PEFT requiere la base NF4 fijada y un entorno CUDA con memoria suficiente; no es un artefacto autonomo.

## Enlaces

- Repositorio PEFT: https://huggingface.co/xeditai/laiaric-24b
- GGUF e informes: https://huggingface.co/xeditai/laiaric-24b-GGUF
- Variante Laiaric-open 4.3B: https://huggingface.co/xeditai/laiaric-open
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Revision del modelo base usada para fusionar: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501/tree/8f4e4ef338fcc155464a42e15580e27a3bc91dd9
- Snapshot NF4 de Unsloth para entrenamiento: https://huggingface.co/unsloth/Mistral-Small-24B-Instruct-2501-bnb-4bit/tree/cb4e166b818799cd769592eed8f7142ceab779ca
- Baseline JSON: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-mistral-baseline.json
- LoRA JSON: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-lora.json
- Standalone JSON: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-standalone.json
- Metodo JSONSchemaBench: https://huggingface.co/xeditai/laiaric-24b-GGUF#jsonschemabench-github-easy
