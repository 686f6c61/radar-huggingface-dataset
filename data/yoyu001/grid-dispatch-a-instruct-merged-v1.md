# yoyu001/grid-dispatch-A-instruct-merged-v1

## Resumen

grid-dispatch-A-instruct-merged-v1 es un ajuste fino mediante QLoRA del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario yoyu001 como trabajo final de la unidad 1 (SFT) del curso smol-course de Hugging Face. Su proposito es convertir notas informales en chino (uso tradicional de Taiwan) escritas por operadores de red electrica en JSON de restricciones estructuradas que un planificador posterior pueda consumir, ademas de explicar esas restricciones en lenguaje natural y rechazar instrucciones que violarian un SLA de cliente o saltarian la aprobacion humana.

El modelo no toma decisiones de despacho: genera restricciones que un optimizador externo evalua y que deben pasar un validador de seguridad y la firma de una persona antes de ejecutarse. Se distribuye con licencia Apache 2.0, tiene 4.022.468.096 parametros (aproximadamente 4B) y un repositorio de 8,1 GB en safetensors, derivado de la arquitectura transformer densa de Qwen3-4B.

Es relevante como ejemplo de especializacion estrecha y verificable: un adaptador pequeno, entrenado en una sola GPU T4 de Kaggle durante 163 minutos, que eleva el exact match en JSON completo del 19,6% al 98,6% en el conjunto de test sintetico y del 19,8% al 81,2% en formulaciones no vistas, manteniendo e incluso mejorando ligeramente GSM8K (0,670 a 0,710).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor menciona el merge a float16 y el entrenamiento en fp16 |
| Idiomas soportados | chino (tradicional, uso de Taiwan) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros, y se obtiene fusionando el adaptador `yoyu001/grid-dispatch-A-instruct-qlora-v1` (hash `1d4b4d4a`) en los pesos base en float16. El ajuste se realizo con QLoRA de rango 16, alpha 32, dropout 0,05, aplicado a todas las proyecciones de atencion y MLP. El entrenamiento duro 496 pasos en una unica GPU Kaggle T4 en fp16, con 163 minutos de duracion y un pico de memoria de 5,9 GB.

Los datos de entrenamiento son 5.000 notas sinteticas generadas por reglas (dataset `yoyu001/grid-dispatch-notes-zh`, privado); no se emplearon registros reales de operadores. El modelo espera un system prompt con la lista de workloads, el esquema y las reglas, disponible en los notebooks del repositorio de GitHub. La salida sigue un esquema JSON fijo con los campos `intent` (set_constraints, no_action, off_topic, refuse), una lista de `constraints` con `workload_id`, `field` (flex_tier, earliest_start, allow_pause), `value`, `action` (set o clear) y `valid_until`, y un campo `explanation`. El autor referencia ademas un ajuste DPO posterior sobre este mismo adaptador SFT en un repositorio separado.

## Capacidades

- Conversion de notas informales en chino a JSON de restricciones estructuradas con esquema fijo y validacion de formato (100% de JSON valido en las evaluaciones reportadas).
- Clasificacion de intencion en cuatro categorias: set_constraints, no_action, off_topic y refuse.
- Generacion de explicaciones en lenguaje natural de las restricciones extraidas.
- Rechazo de instrucciones que violarian un SLA de cliente o que omitirian la aprobacion humana, con recall de rechazo del 96,6% y solo 0,1% de falsos rechazos.
- Razonamiento aritmetico basico sobre fechas y horas relativas para rellenar `valid_until`, aunque es una de las fuentes de error residuales.
- Capacidad multilingue limitada al chino tradicional; no se declara soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling generico, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de notas de operador a restricciones de planificacion: un operador escribe una nota breve en chino indicando que ciertos workloads flexibles deben pausarse o retrasarse; el modelo la convierte en entradas JSON que el planificador del centro de datos consume directamente, gracias a su exact match del 98,6% en el conjunto de test.
- Pasarela de seguridad previa al despacho: el modelo actua como primera capa que clasifica la nota como set_constraints, no_action, off_topic o refuse, de modo que las peticiones que romperian un SLA se marcan para revision antes de llegar al optimizador.
- Generacion de explicaciones para auditoria: cada salida incluye un campo `explanation` que documenta en lenguaje natural por que se aplica una restriccion, util para trazabilidad y revision humana.
- Prototipado rapido de asistentes de despacho: al ser un adaptador pequeno con licencia Apache 2.0, sirve para construir demos y pruebas de concepto de asistentes de red electrica sin coste de licencia.
- Investigacion sobre especializacion con QLoRA: el modelo y su repositorio de notebooks permiten reproducir el pipeline completo (generacion de datos sinteticos, SFT, evaluacion por categorias) en hardware de consumo.
- Filtrado de peticiones fuera de dominio: el bajo indice de falsos rechazos (0,1%) permite descartar notas irrelevantes o maliciosas sin bloquear operaciones legitimas.
- Evaluacion de robustez ante variacion de redaccion: con un 81,2% de exact match en formulaciones no vistas, es util para medir cuanto depende un modelo de la distribucion sintetica de entrenamiento antes de desplegarlo en produccion.

## Benchmarks y rendimiento

Resultados reportados por el autor (exact match sobre el JSON completo de restricciones, decodificacion greedy):

| Conjunto de evaluacion | Elementos | Base (Qwen3-4B-Instruct-2507) | Este modelo |
|---|---|---|---|
| test (mismo generador que entrenamiento) | 500 | 19,6% | 98,6% |
| test_unseen_phrasing (redaccion reservada) | 394 | 19,8% | 81,2% |
| notas escritas por humanos | 20 | 30,0% | 75,0% |
| GSM8K (lighteval, control de regresion) | no disponible | 0,670 | 0,710 |

Metricas adicionales: recall de rechazo del 75,2% al 96,6%, falsos rechazos del 9,4% al 0,1% y JSON valido en el 100% de los casos. El autor senala que la brecha entre el conjunto de test y las formulaciones no vistas o humanas indica que el modelo aprendio en parte el generador de datos sinteticos, y que la mayoria de los errores restantes corresponden a redacciones no vistas y a aritmetica de tiempos relativos.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento QLoRA consumio un pico de 5,9 GB en una T4; la inferencia en float16 de un modelo de 4B requiere del orden de 8-9 GB de VRAM solo para pesos, mas memoria para el contexto y el KV cache. En cuantizacion de 4 bits cabria en GPUs de 6-8 GB, aunque el autor no publica cifras de inferencia.
- GPU recomendadas: cualquier GPU con al menos 16 GB para fp16 comoda (RTX 4090, A100, H100); una T4 de 16 GB fue suficiente para el entrenamiento con QLoRA.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion de 4 bits, y en 16 GB en fp16. No se publican mediciones especificas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grid-dispatch-A-instruct-merged-v1 | 4,02B | no disponible | 98,6% exact match en test sintetico; 81,2% en redaccion no vista | Apache 2.0 | Hugging Face (39 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 19,6% exact match en test sintetico; GSM8K 0,670 | Apache 2.0 | Hugging Face |
| Modelos genericos de 3-8B para JSON estructurado | no disponible | no disponible | no disponible | variable | no disponible |

La comparacion directa solo es posible con el modelo base, ya que el autor no publica comparaciones con otros ajustes especializados en despacho de red o en extraccion de restricciones a JSON. Frente al base, la mejora es sustancial en la tarea objetivo y no degrada GSM8K.

## Limitaciones y advertencias

- Menor fiabilidad ante redacciones alejadas de los datos sinteticos: el exact match cae del 98,6% al 81,2% en formulaciones no vistas y al 75,0% en notas humanas.
- Todos los datos de entrenamiento son sinteticos y generados por reglas; no se usaron registros reales de operadores, lo que limita la cobertura de casos reales.
- El modelo solo maneja chino tradicional con uso de Taiwan; no se declara soporte de otros idiomas ni de variantes simplificadas.
- No toma decisiones de despacho: toda salida debe validarse con un validador de seguridad y aprobarse por una persona antes de ejecutarse.
- Los errores residuales se concentran en aritmetica de tiempos relativos y redacciones no vistas, lo que puede producir valores incorrectos en `valid_until`.
- Requiere un system prompt especifico con la lista de workloads, el esquema y las reglas; sin el, el formato de salida no esta garantizado.
- Riesgo de alucinacion en la clasificacion de intencion y en la extraccion de campos no presentes en la nota; el autor no reporta metricas especificas de alucinacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre el cumplimiento normativo del sector electrico.
- Modelo con muy poca adopcion (39 descargas, 0 likes) y creado en noviembre de 2026; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoyu001/grid-dispatch-A-instruct-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador QLoRA: https://huggingface.co/yoyu001/grid-dispatch-A-instruct-qlora-v1
- Dataset de notas sinteticas (privado): https://huggingface.co/datasets/yoyu001/grid-dispatch-notes-zh
- Repositorio del proyecto (codigo, notebooks, analisis): https://github.com/YOYU001/grid-dispatch-assistant
- Repositorio del ajuste DPO posterior: https://github.com/YOYU001/grid-dispatch-dpo
- Curso smol-course de Hugging Face: https://github.com/huggingface/smol-course
