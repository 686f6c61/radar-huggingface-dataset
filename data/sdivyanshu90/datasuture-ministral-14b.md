# sdivyanshu90/datasuture-ministral-14b

## Resumen

DataSuture Ministral 14B es un adaptador LoRA (PEFT) construido sobre el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`. Lo desarrolla el usuario sdivyanshu90 en el contexto de la competicion White Circle Halo, y su proposito es especializar el modelo base en la generacion de reparaciones SQL para DuckDB tras migraciones de esquema. El adaptador puede proponer una consulta corregida, dejar intacta una consulta ya valida o solicitar una regla de negocio que falta, lo que lo orienta a tareas de ingenieria de datos con validacion humana.

El modelo no es un modelo completo, sino un conjunto de modulos LoRA entrenados en BF16 sobre una unica GPU RTX PRO 6000, con un dataset sintetico de contratos de negocio y objetivos SQL ejecutables. Se distribuye bajo licencia Apache 2.0 y requiere cargar el modelo base compuesto con `AutoModelForImageTextToText` y adjuntar el adaptador mediante `PeftModel.from_pretrained`. Su relevancia es acotada: es una prueba de concepto de ajuste fino para reparacion de SQL, no un modelo generalista.

El repositorio ocupa 0,5 GB, coherente con un adaptador LoRA y no con pesos completos de 14B. La informacion publica no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Ministral 3 14B Instruct |
| Parametros totales | no disponible (adaptador LoRA; base de 14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (entrenado en BF16; cuantizaciones del adaptador no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 14B Instruct, un transformer denso de 14.000 millones de parametros. El entrenamiento consistio en ajuste fino con LoRA unicamente sobre los modulos del modelo de lenguaje, en precision BF16 y sobre una sola GPU RTX PRO 6000. La revision del modelo base fijada es `e4cc03482199411cf0051723b3303e2c6a93c8b6`, lo que permite reproducir el entorno de entrenamiento.

El dataset, `sdivyanshu90/datasuture-mistral-data`, contiene contratos de negocio sinteticos con objetivos SQL ejecutables y layouts variados. No se documenta el numero de tokens, la mezcla de datos ni si hubo etapas de RLHF o DPO. La innovacion principal es la tarea en si: reparacion de consultas DuckDB tras una migracion de origen, con capacidad de abstenerse o pedir una regla de negocio ausente.

## Capacidades

- Generacion y reparacion de SQL para DuckDB tras migraciones de esquema.
- Deteccion de consultas ya correctas y devolucion sin cambios.
- Formulacion de preguntas cuando falta una regla de negocio.
- Razonamiento sobre contratos de negocio sinteticos y objetivos ejecutables.
- Uso mediante plantilla de chat del modelo base, generando desde el limite del asistente.
- Capacidades generales heredadas del modelo base (texto, razonamiento, codigo), no evaluadas en este adaptador.
- Soporte de tool calling y agentes: no documentado para el adaptador.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Reparacion de consultas tras migracion de base de datos: el adaptador recibe una consulta DuckDB rota y propone una version corregida, util en pipelines de migracion con revision humana.
- Validacion de SQL en entornos restringidos: se ejecuta la propuesta en un sandbox antes de aplicarla, reduciendo el riesgo de cambios destructivos.
- Asistencia a ingenieros de datos: integrado en un editor o CLI, sugiere correcciones y explica cuando falta una regla de negocio.
- Deteccion de consultas correctas: evita cambios innecesarios al devolver intactas las consultas ya validas, lo que reduce ruido en revisiones.
- Generacion de pruebas sobre contratos sinteticos: sirve para validar la logica de reparacion con datasets de negocio controlados.
- Prototipado de agentes de mantenimiento de datos: combinado con el modelo base, puede formar parte de un flujo multi-paso de diagnostico y reparacion.
- Formacion y evaluacion: util como ejemplo reproducible de ajuste LoRA para tareas SQL acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones cubren datos sinteticos y un subconjunto acotado de SQL, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base de 14B; en BF16 se estiman aproximadamente 28 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, RTX PRO 6000 (usada en entrenamiento).
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion del modelo base a 4 bits, no documentada para este adaptador.
- Despliegue: carga con `AutoModelForImageTextToText` y `PeftModel.from_pretrained`; opciones como vLLM, llama.cpp u Ollama no estan documentadas para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataSuture Ministral 14B (este) | LoRA sobre 14B | no disponible | Reparacion SQL DuckDB | Apache 2.0 | Hugging Face |
| Ministral 3 14B Instruct (base) | 14B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Alternativas de ajuste SQL | no disponible | no disponible | Reparacion/generacion SQL | no disponible | no disponible |

No se dispone de datos de rendimiento comparables publicados para este adaptador.

## Limitaciones y advertencias

- Entrenado y medido solo con datos sinteticos y un subconjunto acotado de SQL; la generalizacion a esquemas reales no esta garantizada.
- Requiere evaluar las propuestas SQL en un entorno restringido antes de usarlas en produccion.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni cobertura idiomatica.
- Depende de una revision concreta del modelo base, lo que puede complicar la reproducibilidad si esa revision deja de estar disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de las reparaciones generadas.
- El adaptador no es un modelo autonomo: necesita el modelo base y la plantilla de chat correcta.

## Enlaces

- Hugging Face: https://huggingface.co/sdivyanshu90/datasuture-ministral-14b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/sdivyanshu90/datasuture-mistral-data
- Proyecto e instrucciones de reproduccion: https://huggingface.co/spaces/sdivyanshu90/datasuture-mistral
