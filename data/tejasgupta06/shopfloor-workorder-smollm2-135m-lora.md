# tejasgupta06/shopfloor-workorder-smollm2-135m-lora

## Resumen

`shopfloor-workorder-smollm2-135m-lora` es un adaptador LoRA de PEFT sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct`, publicado por el usuario `tejasgupta06` como entrada para el Adaptive Intelligence Challenge (Adaption y HackCulture). Su tarea es convertir registros de mantenimiento de taller (shift logs) en ordenes de trabajo en JSON estricto, usando un registro de activos, taxonomia de fallos y playbook de severidad cerrados.

El modelo resuelve un problema de extraccion estructurada en dominios industriales donde el vocabulario de salida es fijo: 25 activos en seis familias, 15 codigos de fallo, tres niveles de severidad, tres acciones y un mapa de SOP por familia. La relevancia practica es que demuestra que, con 135M de parametros, el playbook no se puede inyectar por prompt (0% de salida valida con el playbook completo en contexto) y debe incorporarse mediante fine-tuning: tras 1.400 pasos LoRA se alcanza 100% de validez de esquema y 74,7% de exact match en los cinco campos sobre el conjunto de test de 300 items.

El adaptador tiene 4,88M de parametros entrenables sobre 139,4M totales (3,5%), se entreno en CPU y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 139,4M (modelo base) |
| Parametros activos | No aplica (no es MoE); 4,88M entrenables en el adaptador LoRA |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 192 tokens) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso carga en float32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135M de parametros. La LoRA usa rango 16, alpha 32, dropout 0, y se aplica a las proyecciones q, k, v, o, gate, up y down. El entrenamiento duro 1.400 pasos con batch 1, longitud maxima 192, optimizador AdamW con OneCycle y pico de learning rate 1e-3, calculando la perdida unicamente sobre el objetivo JSON. La perdida final de entrenamiento fue 0,0137. Todo el entrenamiento se ejecuto en un nucleo de CPU en unos 20 minutos, sin GPU.

Los datos son 1.400 ejemplos de entrenamiento, 200 de validacion, 300 de test y 150 de test con formulaciones no vistas, generados de forma determinista a partir del playbook mediante un motor de reglas ejecutable que calcula cada etiqueta. La severidad sigue una regla explicita de cuatro condiciones (observacion de seguridad, fallo de interbloqueo de seguridad, tres o mas repeticiones en siete dias, o activo critico bloqueado por un fallo de clase stop) y la accion se deriva de la severidad. El autor incluye un reentrenamiento con balanceo de clases como resultado negativo medido: mejoro el recall de P3 (0/17 a 10/17, macro-F1 de 0,51 a 0,62) pero costo 13,5 puntos de exact match.

## Capacidades

- Generacion de JSON estricto con cinco campos (`asset_id`, `fault_code`, `severity`, `action`, `sop`) a partir de texto libre de registro de turno.
- Extraccion de entidades sobre vocabulario cerrado: 25 activos en seis familias, 15 codigos de fallo, tres niveles de severidad, tres acciones y mapa de SOP por familia.
- Aplicacion de reglas de negocio para derivar severidad y accion a partir de la descripcion del fallo.
- Salida conforme a esquema en el 100% de los casos evaluados (frente al 0% del modelo base con playbook en prompt).
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision ni audio segun la informacion disponible.
- Capacidades multilingues no documentadas; el dataset y los ejemplos estan en ingles.

## Casos de uso

- Triage automatizado de registros de mantenimiento: el modelo convierte una frase como "CNC 03 hydraulic pump weak, pressure gauge falling off" en una orden de trabajo JSON con activo, codigo de fallo, severidad, accion y SOP, listo para insertar en un CMMS o sistema de gestion de mantenimiento.
- Clasificacion de severidad en taller: al aplicar la regla de cuatro condiciones sobre el texto del registro, permite priorizar colas de trabajo sin que un operario tenga que consultar el playbook manualmente.
- Enrutado a SOP: el campo `sop` mapea cada fallo a un procedimiento estandar por familia de activo, de modo que el sistema puede adjuntar automaticamente la instruccion correcta al tecnico asignado.
- Prellenado de formularios en aplicaciones de planta: el adaptador actua como capa de extraccion estructurada entre una interfaz de texto libre y una base de datos con esquema fijo, reduciendo la entrada manual.
- Prototipado en entornos con recursos muy limitados: al ejecutarse en CPU en minutos y con 139,4M de parametros, es viable desplegarlo en un portatil o en un dispositivo de borde para demos y validacion de concepto.
- Generacion de datos etiquetados para entrenar modelos mayores: el motor de reglas y el adaptador pueden usarse como referencia para producir pares entrada-JSON y comparar contra modelos de mayor tamano.
- Filtrado y validacion de registros: al devolver siempre JSON valido en el dominio entrenado, permite descartar o marcar registros que no encajan en la taxonomia cerrada.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy, `max_new_tokens=60`, sobre los mismos 96 items de test retenidos:

| Condicion | Exact | Schema | Fault | Severity | Sev macro-F1 | Asset | SOP |
|---|---|---|---|---|---|---|---|
| Modelo base, zero-shot | 0,0% | 0,0% | 0,0% | 0,0% | 0,00 | 3,1% | 0,0% |
| Base + playbook completo en prompt | 0,0% | 0,0% | 0,0% | 0,0% | 0,00 | 0,0% | 0,0% |
| Este adaptador | 72,9% | 100% | 100% | 72,9% | 0,51 | 100% | 100% |
| Reentrenamiento balanceado (590 pasos) | 59,4% | 100% | 95,8% | 63,5% | 0,62 | 100% | 95,8% |
| Reentrenamiento balanceado (890 pasos) | 54,2% | 100% | 95,8% | 57,3% | 0,55 | 100% | 95,8% |

Sobre el conjunto de test completo de 300 items, este adaptador obtiene 74,7% de exact match, 100% de validez de esquema, 99,0% en fault, 100% en asset, 99,0% en SOP, 75,0% en severity y un macro-F1 de severidad de 0,52. El baseline con playbook en prompt no solo rinde peor: con unos 600 tokens de playbook en contexto el modelo base deja de emitir JSON y devuelve el playbook, con 0 de 96 salidas parseables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (139,4M de parametros, aproximadamente 560 MB de pesos mas activaciones); en cuantizacion de 8 o 4 bits seria aun menor, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entreno el adaptador en un nucleo de CPU en unos 20 minutos, por lo que la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en cualquier RTX o incluso en CPU.
- Opciones de despliegue: `transformers` con `peft` (ruta verificada en la model card con `PeftModel.from_pretrained` y `merge_and_unload`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el ejemplo usa `max_new_tokens=60` con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SmolLM2-135M + LoRA) | 139,4M (4,88M LoRA) | No disponible (entreno a 192) | Extraccion JSON de ordenes de trabajo | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135M | No disponible en la informacion | Generacion general; 0% de salida valida en esta tarea | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | No disponible en la informacion | No disponible en la informacion | Generacion general | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | No disponible en la informacion | No disponible en la informacion | Generacion general | Apache 2.0 | Hugging Face |

La comparativa relevante es frente al propio modelo base: el adaptador pasa de 0% a 100% de validez de esquema y de 0% a 74,7% de exact match en la tarea, lo que confirma que a este tamano la tarea debe entrenarse y no resolverse por prompt. No se han publicado comparaciones contra otros modelos especializados en extraccion estructurada de mantenimiento.

## Limitaciones y advertencias

- Con 135M de parametros es un modelo de rellenado de formularios, no un razonador: hay que reevaluarlo antes de confiar en formulaciones alejadas de la distribucion de entrenamiento.
- Los datos son sinteticos y generados a partir del playbook; los registros reales de un taller diferiran mas que el split de formulaciones no vistas.
- La severidad es el campo debil (75,0% en el test de 300 items) y la accion se deriva de la severidad, por lo que un error de severidad penaliza dos campos.
- No esta certificado para seguridad: redacta ordenes de trabajo que debe firmar un ingeniero de mantenimiento.
- El vocabulario de salida es cerrado (25 activos, 15 fallos, tres severidades, tres acciones); entradas fuera de esa taxonomia no tienen una salida valida definida.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de mantenimiento.
- El autor declara que se trata de un fine-tuning LoRA local y no de un modelo entrenado en la plataforma de Adaption, que era la ruta prevista del reto.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB.

## Enlaces

- Hugging Face: https://huggingface.co/tejasgupta06/shopfloor-workorder-smollm2-135m-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset: https://www.kaggle.com/datasets/tejasguptame24b173/shopfloor-workorder
