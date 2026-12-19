# tejasgupta06/shopfloor-workorder-smollm2-135m-lora

## Resumen

`tejasgupta06/shopfloor-workorder-smollm2-135m-lora` es un adaptador LoRA de 4,88 millones de parametros entrenables sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct` (135M de parametros totales). Lo desarrolla el usuario `tejasgupta06` como entrada para la Adaptive Intelligence Challenge organizada por Adaption y HackCulture. Su tarea es convertir registros de mantenimiento de taller (shift logs) escritos en lenguaje natural en ordenes de trabajo en JSON estricto, sujetas a un vocabulario cerrado: 25 activos en seis familias, 15 codigos de fallo, tres niveles de severidad, tres acciones y un mapa de procedimientos (SOP) por familia.

El adaptador no es un modelo de razonamiento generalista, sino un "form-filling model": un sistema de extraccion y clasificacion estructurada entrenado sobre un dataset sintetico generado de forma determinista mediante un motor de reglas ejecutable. La relevancia del experimento radica en que demuestra que, a 135M de parametros, el playbook de reglas de negocio no se puede inyectar por prompt (el modelo base devuelve 0% de salidas validas incluso con el playbook completo en contexto), sino que debe entrenarse: tras 1.400 pasos de LoRA el adaptador alcanza un 100% de validez de esquema y un 74,7% de coincidencia exacta en los cinco campos sobre el conjunto de test de 300 elementos.

La arquitectura subyacente es un transformer denso de 135M de parametros con contexto de 2.048 tokens (heredado de SmolLM2-135M-Instruct), adaptado con LoRA de rango 16 sobre las proyecciones q/k/v/o/gate/up/down. La licencia es Apache 2.0 y el adaptador se distribuye en formato PEFT/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (SmolLM2-135M-Instruct) con adaptador LoRA |
| Parametros totales | 139,4M (135M base + 4,88M entrenables del adaptador) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de SmolLM2-135M-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors/PEFT; cuantizacion no documentada) |
| Idiomas soportados | No disponible en la informacion proporcionada (la tarea es en ingles segun los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct |
| Libreria | peft |
| Rango LoRA | r=16, alpha=32, dropout 0 |
| Dataset de entrenamiento | tejasgupta06/shopfloor-workorder (1.400 train / 200 val / 300 test / 150 unseen-phrasing) |
| Tamano del repo | 0,0 GB (adaptador de pocos MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only denso de 135M de parametros. El fine-tune emplea LoRA con rango 16, alpha 32 y dropout 0 sobre las proyecciones q/k/v/o/gate/up/down, con 4,88M de parametros entrenables sobre 139,4M totales (un 3,5%). El entrenamiento se realizo durante 1.400 pasos con batch 1, longitud maxima 192 tokens, optimizador AdamW con OneCycle y pico de learning rate 1e-3, calculando la perdida unicamente sobre el objetivo JSON. La perdida final de entrenamiento fue 0,0137 y todo el proceso se ejecuto en un nucleo de CPU en unos 20 minutos sin GPU.

Los datos son completamente sinteticos y se generaron de forma determinista a partir del playbook mediante un motor de reglas ejecutable que calcula cada etiqueta. El dataset contiene 1.400 ejemplos de entrenamiento, 200 de validacion, 300 de test y 150 de test con frases no vistas. La logica de etiquetado sigue una regla explicita de cuatro condiciones para la severidad (observacion de seguridad, fallo de interbloqueo de seguridad, tres o mas repeticiones en siete dias, o activo critico bloqueado por un fallo de clase stop), y la accion se deriva de la severidad. Se probo tambien un reentrenamiento con balanceo de clases (590 y 890 pasos) que mejoro la recall de P3 pero redujo la coincidencia exacta en 13,5 puntos, documentado como resultado negativo medido.

## Capacidades

- Generacion de JSON estricto contra un esquema fijo de cinco campos (`asset_id`, `fault_code`, `severity`, `action`, `sop`).
- Clasificacion sobre vocabularios cerrados: 25 activos en seis familias, 15 codigos de fallo, tres niveles de severidad, tres acciones y un mapa SOP por familia.
- Extraccion de entidades de lenguaje natural de taller (identificadores de maquina, sintomas, observaciones de operarios).
- Aplicacion de reglas de negocio aprendidas (regla de severidad de cuatro condiciones y derivacion de accion).
- Generacion determinista con decodificacion greedy (`do_sample=False`).
- No soporta tool calling, function calling ni uso como agente.
- No soporta vision, audio ni modos de razonamiento extendido (etiquetas think).
- Capacidad multilingue no documentada; los ejemplos y el dataset estan en ingles.

## Casos de uso

- Triage de mantenimiento en taller: el modelo convierte un registro de turno en una orden de trabajo JSON lista para insertar en un CMMS, con un 100% de validez de esquema y un 100% de acierto en `asset_id` y `fault_code` sobre el test de 300 elementos.
- Clasificacion de severidad automatica: aplica la regla de cuatro condiciones del playbook para asignar P1/P2/P3, con un 75% de acierto en severidad y un macro-F1 de 0,52; util como primera pasada que un ingeniero revisa.
- Enrutamiento a procedimiento (SOP): el campo `sop` se acierta al 99,0% en test, por lo que el modelo puede dirigir automaticamente cada orden al procedimiento de la familia del activo.
- Prellenado de formularios en aplicaciones de planta: integrado en un backend que recibe texto libre de operarios y devuelve JSON validado contra el esquema antes de persistir.
- Prototipado de bajo coste en CPU: al ejecutarse en un nucleo de CPU en unos 20 minutos de entrenamiento y con un adaptador de pocos MB, sirve para validar pipelines de extraccion estructurada sin GPU.
- Filtrado y normalizacion de logs historicos: procesar lotes de registros de mantenimiento para poblar una base de datos estructurada con activos, fallos y severidades.
- Evaluacion de tecnicas de adaptacion: el repositorio incluye el harness y los resultados de baselines (zero-shot, playbook en prompt, reentrenamiento balanceado) que sirven como referencia reproducible para experimentos de LoRA en modelos pequenos.

## Benchmarks y rendimiento

Resultados con decodificacion greedy, mismos 96 elementos de test retenidos, `max_new_tokens=60`:

| Condicion | Exact | Schema | Fault | Severity | Sev macro-F1 | Asset | SOP |
|---|---|---|---|---|---|---|---|
| Modelo base, zero-shot | 0,0% | 0,0% | 0,0% | 0,0% | 0,00 | 3,1% | 0,0% |
| Base + playbook completo en prompt | 0,0% | 0,0% | 0,0% | 0,0% | 0,00 | 0,0% | 0,0% |
| Este adaptador | 72,9% | 100% | 100% | 72,9% | 0,51 | 100% | 100% |
| + reentrenamiento balanceado (590 pasos) | 59,4% | 100% | 95,8% | 63,5% | 0,62 | 100% | 95,8% |
| + reentrenamiento balanceado (890 pasos) | 54,2% | 100% | 95,8% | 57,3% | 0,55 | 100% | 95,8% |

Conjunto de test completo de 300 elementos para este adaptador: 74,7% exact, 100% schema-valid, 99,0% fault, 100% asset, 99,0% sop, 75,0% severity, severity macro-F1 0,52. El baseline con playbook en prompt no solo rinde peor: rompe el formato y devuelve el playbook en lugar de JSON (0 de 96 parseables).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el modelo base de 135M mas el adaptador (139,4M parametros totales); el adaptador LoRA por si solo ocupa pocos MB.
- GPU recomendadas: no requiere GPU; el entrenamiento se hizo en un nucleo de CPU en unos 20 minutos. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()`), llama.cpp/GGUF no documentado en la informacion disponible, vLLM/TGI no documentados para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 135M en CPU, la inferencia de 60 tokens es del orden de decimas de segundo a pocos segundos segun hardware, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SmolLM2-135M + LoRA) | 135M + 4,88M LoRA | No disponible (heredado de SmolLM2-135M-Instruct) | Extraccion JSON de ordenes de trabajo | Apache 2.0 | Hugging Face (42 descargas) |
| SmolLM2-135M-Instruct (base) | 135M | No disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | No disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |

No se han publicado comparativas con otros adaptadores de extraccion estructurada en la informacion disponible. El modelo base de la misma familia (SmolLM2-135M-Instruct) es el comparador directo y queda documentado en los benchmarks: 0% de validez de esquema frente al 100% del adaptador.

## Limitaciones y advertencias

- 135M de parametros: es un modelo de rellenado de formularios, no un razonador; hay que reevaluarlo antes de confiar en el con frases alejadas de la distribucion de entrenamiento.
- Los datos son sinteticos y generados a partir del playbook; los registros reales de un taller diferiran mas que el split de frases no vistas.
- La severidad es el campo debil (75% de acierto, macro-F1 0,52) y la accion se deriva de la severidad, por lo que un error de severidad cuesta dos campos.
- No esta certificado para seguridad: redacta ordenes de trabajo que debe firmar un ingeniero de mantenimiento.
- El vocabulario cerrado (25 activos, 15 fallos, tres severidades, tres acciones, mapa SOP) limita el uso a entornos que compartan exactamente ese playbook.
- La capacidad multilingue no esta documentada; los ejemplos y el dataset estan en ingles.
- El adaptador se aplica sobre un modelo base concreto (SmolLM2-135M-Instruct); no es un modelo autonomo y requiere cargar el base con `transformers` + `peft`.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que el modelo no esta certificado para seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tejasgupta06/shopfloor-workorder-smollm2-135m-lora
- Dataset: https://huggingface.co/datasets/tejasgupta06/shopfloor-workorder
- Notebook de reproduccion en Kaggle: https://www.kaggle.com/code/tejasguptame24b173/shopfloor-workorder-eval
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
