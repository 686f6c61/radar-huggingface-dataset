# sdivyanshu90/datasuture-ministral-14b

## Resumen

`datasuture-ministral-14b` es un adaptador PEFT (LoRA) publicado por el usuario sdivyanshu90 sobre el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`. No es un modelo entrenado desde cero, sino un ajuste fino orientado a una tarea muy concreta: la migracion de consultas SQL en esquemas versionados, donde un cambio de contrato puede alterar totales agregados aunque los informes sigan ejecutandose sin errores. El adaptador recibe un esquema, una fila de ejemplo, la consulta SQL antigua y un contrato nuevo, y responde con un objeto JSON que contiene un estado y, o bien una consulta SQLite propuesta, o bien el nombre del campo o regla que falta por definir.

El proyecto forma parte de la competicion White Circle Halo y se distribuye bajo licencia Apache 2.0. El repositorio ocupa aproximadamente 0,5 GB, lo que corresponde a los pesos del adaptador LoRA y no al modelo completo (que se descarga por separado desde el repositorio de Mistral). Por su naturaleza de adaptador especializado, su interes practico esta en documentar un flujo de trabajo reproducible de ajuste fino sobre un modelo instruct de 14 mil millones de parametros con datos sinteticos y evaluacion diagnostica, mas que en ofrecer capacidades generales nuevas.

La relevancia actual radica en que ejemplifica un patron creciente: adaptadores pequenos y baratos que encapsulan una tarea de dominio acotada y auditable, con instrucciones explicitas de despliegue, evaluacion y limitaciones. No obstante, el propio autor advierte que se trata de un experimento y que el SQL generado no debe llevarse a produccion sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Mistral; rango 16, alpha 32 en proyecciones q, k, v y o |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 14 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base en BF16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mistralai/Ministral-3-14B-Instruct-2512-BF16`, un transformer de 14 mil millones de parametros en BF16. El ajuste fino se realizo con LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion q, k, v y o. El entrenamiento lo llevo a cabo White Circle Halo 1.3.0 en una unica GPU RTX PRO 6000, con una pasada sobre 2.304 conversaciones sinteticas, 576 pasos, tamano de lote cuatro, sin empaquetado de secuencias y semilla 73. La tasa de aprendizaje maxima fue de 0,000085 con 12 pasos de calentamiento y decaimiento coseno. Solo las respuestas del asistente reciben perdida.

La inferencia recomendada usa la plantilla de chat nativa con inicio de turno de asistente, relleno a la izquierda, BF16, atencion SDPA, decodificacion codiciosa y hasta 1.024 tokens nuevos por respuesta. Para la comparativa principal, cada modelo responde dos veces: una sin ejemplos y otra con tres demostraciones identicas. Si la respuesta cero-shot pide aclaracion, se usa esa; en caso contrario, se selecciona la respuesta three-shot. La decision no emplea ninguna base de datos de test, lo que evita fugas de informacion en la evaluacion.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema, una fila de ejemplo, una consulta SQL antigua y un contrato nuevo.
- Salida estructurada en JSON con un campo de estado y, segun el caso, un campo `sql` o un campo `field`.
- Deteccion de reglas o campos faltantes: el modelo puede pedir aclaracion en lugar de inventar una consulta.
- Razonamiento de un solo paso orientado a la tarea de migracion de consultas; no se documentan capacidades de agentes multi-paso.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Migracion de consultas SQL en entornos de datos versionados: el adaptador recibe el esquema, una fila de ejemplo, la consulta antigua y el contrato nuevo, y devuelve una consulta SQLite actualizada o la regla que falta. Es adecuado porque el entrenamiento se diseno especificamente para ese formato de entrada y salida.
- Validacion de contratos de datos en pipelines analiticos: antes de desplegar un cambio de esquema, el modelo propone la consulta corregida y un script de comprobacion la compara con la consulta desplegada en dos bases de datos diagnosticas; una diferencia sugiere una reparacion.
- Asistencia a analistas en refactorizacion de informes: el modelo puede generar la nueva version de una consulta cuando cambia una regla de negocio, ahorrando tiempo en tareas repetitivas de reescritura.
- Generacion de datos de entrenamiento o evaluacion para tareas de SQL: el adaptador sirve como referencia para construir curricula sinteticos de migracion de consultas, tal como el propio autor hizo con las 2.304 conversaciones.
- Prototipado de asistentes especializados con LoRA: el repositorio documenta un flujo completo (datos, entrenamiento, evaluacion, despliegue) que puede replicarse para otras tareas de dominio acotado.
- Investigacion sobre evaluacion de equivalencia SQL: el modelo se integra en un esquema de comparacion diagnostica que ilustra por que la coincidencia en un conjunto finito no certifica equivalencia de consultas.
- Revision humana asistida en cambios de esquema: el modelo propone y el revisor aprueba; encaja en flujos donde el SQL generado nunca se ejecuta sin validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al cargar el modelo base de 14 mil millones de parametros en BF16 se requiere aproximadamente 28 GB de VRAM solo para pesos, mas memoria para el contexto y las activaciones; el adaptador anade una cantidad marginal.
- GPU recomendadas: el autor entreno en una RTX PRO 6000. Para inferencia en BF16 se necesitan GPUs de gama profesional o de centro de datos con al menos 32-40 GB, como A100 40GB, A100 80GB, H100 o L40S. No se documentan requisitos especificos de inferencia.
- Cabe en GPU de consumo: no en BF16 con el modelo base completo. Con cuantizacion del modelo base a 4 u 8 bits podria caber en GPUs de 24 GB (RTX 4090, RTX 3090), aunque el adaptador PEFT esta pensado para BF16 y no se documenta compatibilidad con cuantizacion.
- Opciones de despliegue: carga del modelo base en BF16 con la plantilla de chat nativa y el adaptador PEFT adjunto; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador ni de modelos comparables entrenados para la misma tarea de migracion de consultas SQL versionadas. La comparativa se limita a aspectos estructurales frente al modelo base y a adaptadores LoRA genericos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| datasuture-ministral-14b | Adaptador LoRA sobre base de 14 mil millones | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 49 descargas, 1 like |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14 mil millones | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| Adaptadores LoRA genericos para SQL | Variable | Variable | No disponible | Variable | Hugging Face |

## Limitaciones y advertencias

- Es un experimento con esquemas generados, cinco decisiones de negocio y aritmetica de centavos enteros; el modelo puede hacer suposiciones no respaldadas incluso dentro de esa tarea.
- El SQL generado debe mantenerse alejado de sistemas de produccion y requiere aprobacion humana.
- La evaluacion por comparacion en dos bases de datos diagnosticas no certifica equivalencia SQL: la coincidencia en un conjunto finito de casos no garantiza que las consultas sean equivalentes en general.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: el autor advierte explicitamente de suposiciones no respaldadas; el modelo puede pedir aclaracion, pero no hay garantia.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe respetarse al desplegar el conjunto.
- Caveat de produccion: el adaptador esta fijado a una revision concreta del modelo base (e4cc0348) y se recomienda usar exactamente esa revision; el adaptador anterior pertenece a un curriculum distinto de 630 filas y esta fijado solo para comparaciones historicas.
- La decodificacion codiciosa y el limite de 1.024 tokens nuevos son parte del protocolo recomendado; desviarse puede alterar los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sdivyanshu90/datasuture-ministral-14b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16/tree/e4cc03482199411cf0051723b3303e2c6a93c8b6
- Dataset y runner: https://huggingface.co/datasets/sdivyanshu90/datasuture-mistral-data
- Demo (Space): https://huggingface.co/spaces/sdivyanshu90/datasuture-mistral
- Codigo fuente: https://github.com/sdivyanshu90/halo/tree/datasuture-ft-mistral/datasuture
- Adaptador anterior (curriculum de 630 filas): https://huggingface.co/sdivyanshu90/datasuture-ministral-14b/tree/ad15cf607fe7ee1158d47b7294c5ebce449ca4f9
