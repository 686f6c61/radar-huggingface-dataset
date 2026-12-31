# SakinaSaif/mt5-small-arabic-text2sql

## Resumen

`mt5-small-arabic-text2sql` es un modelo de generacion de texto especializado en traduccion de preguntas en arabe a consultas MySQL de solo lectura sobre un esquema concreto de base de datos de restaurante (`chicken_broaster_v2`). Lo desarrolla SakinaSaif como proyecto academico de procesamiento de lenguaje natural y se publica en Hugging Face con licencia Apache 2.0.

A pesar del nombre del repositorio, el modelo base no es mT5 sino Qwen/Qwen2.5-Coder-1.5B-Instruct, elegido tras comparar cuatro candidatos de la familia Qwen. El ajuste se realiza con LoRA de rango 16 sobre aproximadamente 18,5 millones de pesos, entrenado con 169.727 ejemplos que combinan preguntas generales traducidas al arabe, preguntas sobre el restaurante y preguntas de una version anterior del proyecto. El resultado declarado por el autor es una exactitud de ejecucion del 99,67 % en un conjunto de prueba de 600 preguntas con consultas no vistas, aunque sobre preguntas escritas manualmente en arabe estandar, dialecto yemeni e ingles la cifra baja al 60 % en exactitud de ejecucion y al 36,67 % en coincidencia exacta.

Es relevante ahora como caso de estudio de ajuste fino compacto y de bajo coste (entrenado en T4 y RTX PRO 6000, completado en Kaggle) para una tarea vertical muy especifica, y porque muestra de forma transparente la brecha entre rendimiento en distribucion (consultas generadas sinteticamente) y rendimiento fuera de distribucion (preguntas humanas, esquemas de Spider).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2), con adaptador LoRA r = 16 sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | No disponible de forma verificable: el recuento del Hub no esta verificado. El modelo base Qwen2.5-Coder-1.5B-Instruct tiene 1.500 millones de parametros y los datos de entrenamiento indican LoRA sobre 18,5 millones de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible. El autor indica que la demo usa una version comprimida a 4 bits y que existen pesos en GGUF (segun los tags del repositorio) |
| Idiomas soportados | Arabe estandar y dialecto yemeni, e ingles (tags del Hub: ar, en; campo language de la model card: ar, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (tags del repositorio). Tamano del repo: 13,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de la familia Qwen2, adaptado con LoRA (rango 16, learning rate 2e-4) sobre Qwen2.5-Coder-1.5B-Instruct. La perdida se calcula unicamente sobre la consulta SQL, no sobre el esquema ni la pregunta, lo que concentra la actualizacion en la sintaxis y la logica de la consulta. El modelo se entrenó una sola epoca con evaluacion sobre validacion cada 500 pasos; las comprobaciones corroboran que el modelo base se eligio tras comparar Qwen2.5-Coder-0.5B-Instruct (3,3 % en restaurante, 15,6 % general), Qwen2.5-Coder-1.5B-Instruct (15,6 % / 24,4 %), Qwen3-0.6B (1,1 % / 0,0 %) y Qwen3-1.7B (2,2 % / 1,1 %) antes del ajuste.

El conjunto de entrenamiento contiene 169.727 ejemplos: 134.620 preguntas generales traducidas al arabe, 34.870 preguntas sobre el restaurante y 666 preguntas de la version anterior, tras descartar 429 ejemplos demasiado largos. El entrenamiento se inicio en Google Colab con una T4 hasta el paso 2.000, continuo desde el punto de control en Hugging Face Jobs con una RTX PRO 6000 hasta el paso 8.425 y finalizo en Kaggle con dos T4. Los pesos publicados corresponden al paso 7.500, que registro la menor perdida de validacion (0.1208 frente a 0.1220 en el paso 8.500 y 0.1215 en el 9.000). El entrenamiento en el paso 1.500 tenia una perdida de 0.0726 y de validacion 0.1503.

## Capacidades

- Generacion de consultas SQL de lectura (SELECT) en dialecto MySQL a partir de preguntas en arabe.
- Comprension de arabe estandar, arabe con dialecto yemeni e ingles.
- Uso de esquema en el prompt: el modelo recibe las tablas necesarias en el formato visto durante el entrenamiento y genera la consulta correspondiente.
- Capacidad de seguir instrucciones heredada del modelo base instructivo de Qwen2.5-Coder.
- Integracion con text-generation-inference y endpoints compatibles, segun los tags del Hub.
- No dispone de vision, audio ni modo de pensamiento explicito.
- No se documenta soporte de tool calling ni de agentes multi-paso mas alla de la generacion de una unica consulta SQL por peticion.

## Casos de uso

- Consultas a una base de datos de restaurante en arabe: un empleado o cliente pregunta en arabe sobre platos, categorias o pedidos y el modelo emite la consulta MySQL lista para ejecutar sobre `chicken_broaster_v2`, con el esquema inyectado en el prompt.
- Generacion de consultas en dialecto yemeni: es uno de los pocos modelos que reporta evaluacion explicita sobre dialecto arabe (60 % de exactitud de ejecucion en 90 preguntas escritas a mano), util para prototipos de interfaces en contextos donde el usuario habla en dialecto.
- Integracion en un pipeline de BI conversacional en arabe: combinado con una herramienta que seleccione las tablas relevantes (segun el autor encuentra todas las tablas necesarias en el 93,3 % de las preguntas manuales), puede alimentar consultas de solo lectura sobre un esquema de dominio acotado.
- Prototipo de asistente interno de atencion al cliente: el modelo traduce preguntas sobre un restaurante a SQL para recuperar datos antes de generar la respuesta con otro modelo, aprovechando la ventana de contexto del base Qwen2.5-Coder.
- Evaluacion academica de tecnicas de ajuste fino LoRA: el repositorio incluye el cuaderno `Text_to_SQL.ipynb`, la curva de perdida y `evaluation_results.csv`, lo que lo convierte en material reproducible para estudiar sintesis de datos y evaluacion por exactitud de ejecucion.
- Transferencia a otros dominios con esquemas pequenos: el autor reporta un 64,33 % de exactitud de ejecucion sobre 300 preguntas de esquemas Spider no vistos, lo que indica cierta generalizacion fuera del dominio de restaurante, aunque muy inferior al rendimiento en dominio.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor (no verificados en el model-index) sobre el conjunto de prueba de `SakinaSaif/arabic-text2sql-restaurant`, ejecutando sobre `restaurant_demo.db` y sobre bases de Spider para las preguntas generales.

| Conjunto de prueba | Preguntas | Exact Match | Execution Accuracy | SQL Validity | Schema Accuracy | Test Loss |
|---|---|---|---|---|---|---|
| Preguntas nuevas de restaurante (consultas no vistas) | 600 | 99,50 % | 99,67 % | 99,83 % | 99,83 % | 0,0007 |
| Preguntas escritas a mano (arabe estandar, yemeni, ingles) | 90 | 36,67 % | 60,00 % | 93,33 % | 93,33 % | 0,3170 |
| Prueba de la version anterior | 103 | 97,09 % | 97,09 % | 100,00 % | 100,00 % | 0,0034 |
| Preguntas nuevas de la version anterior | 30 | 73,33 % | 83,33 % | 100,00 % | 100,00 % | 0,0311 |
| Preguntas generales sobre esquemas Spider no vistos | 300 | 44,33 % | 64,33 % | 87,33 % | 87,33 % | 0,2001 |

Comparacion antes y despues del ajuste (el autor incluye en la model card el resultado del mT5 anterior, del modelo antes de entrenar y del modelo despues de entrenar):

| Conjunto de prueba | Preguntas | mT5 anterior | Antes de entrenar | Despues de entrenar |
|---|---|---|---|---|
| Preguntas nuevas de restaurante | 600 | 3,17 % | 15,00 % | 99,67 % |
| Preguntas escritas a mano (arabe estandar, yemeni, ingles) | 90 | 6,67 % | 15,56 % | 60,00 % |
| Prueba de la version anterior | 103 | 91,26 % | 33,98 % | 97,09 % |
| Preguntas nuevas de la version anterior | 30 | 63,33 % | 26,67 % | 83,33 % |
| Preguntas generales sobre bases Spider no vistas | 300 | no disponible | 33,00 % | 64,33 % |

Seleccion de modelo base antes del ajuste (resultados del autor, 90 preguntas de restaurante y 90 preguntas generales):

| Modelo base | Restaurante (90) | General (90) |
|---|---|---|
| Qwen/Qwen2.5-Coder-0.5B-Instruct | 3,3 % | 15,6 % |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 15,6 % | 24,4 % |
| Qwen/Qwen3-0.6B | 1,1 % | 0,0 % |
| Qwen/Qwen3-1.7B | 2,2 % | 1,1 % |

Evaluacion de la demo completa (modelo comprimido a 4 bits y herramienta de seleccion de tablas) sobre 120 preguntas: 60 aciertos de 90 en preguntas manuales (66,67 %) y 25 de 30 en preguntas nuevas de la version anterior (83,33 %).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El autor no publica cifras de VRAM ni de latencia. Como referencia no verificada, un modelo de la clase de 1.500 millones de parametros se puede ejecutar en precision de 16 bits en torno a 3-4 GB de VRAM, y en 4 bits por debajo de 2 GB, pero estas cifras son estimaciones generales, no datos del repositorio.
- GPU recomendadas: el autor no recomienda GPU concretas. El entrenamiento se realizo con GPU T4 (Google Colab y Kaggle) y RTX PRO 6000 (Hugging Face Jobs), lo que indica que la inferencia cabe en GPUs de gama media y en GPUs especializadas de datacenter.
- Cabe en GPU de consumo: si las estimaciones generales son correctas, si, en GPUs de consumo con al menos 6-8 GB de VRAM, aunque el repositorio no lo confirma.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference y endpoints compatibles segun los tags del Hub; existen pesos GGUF en el repositorio, lo que permite despliegue con llama.cpp u Ollama, aunque no se detallan las variantes publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada no incluye comparativas con modelos comparables fuera de los cuatro modelos base evaluados por el autor antes del ajuste. El mT5 de la version anterior se menciona con resultados parciales (3,17 % en restaurante, 6,67 % en preguntas manuales, 91,26 % en el test de su version), pero no se dispone de su ficha de parametros ni de su enlace en este momento.

| Modelo | Parametros | Contexto | Restaurante (90) | General (90) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mt5-small-arabic-text2sql (Qwen2.5-Coder-1.5B + LoRA) | Base 1,5B; LoRA 18,5M | No disponible | 60,00 % exec. acc. (preguntas manuales) | 64,33 % exec. acc. (Spider, 300) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (sin ajustar) | 1,5B | No disponible | 15,6 % | 24,4 % | No disponible en la informacion proporcionada | Hugging Face |
| Qwen/Qwen2.5-Coder-0.5B-Instruct (sin ajustar) | 0,5B | No disponible | 3,3 % | 15,6 % | No disponible en la informacion proporcionada | Hugging Face |
| Qwen/Qwen3-1.7B (sin ajustar) | 1,7B | No disponible | 2,2 % | 1,1 % | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Sesgo de dominio y de distribucion: el 99,67 % de exactitud de ejecucion en 600 preguntas no vistas contrasta con el 60 % en 90 preguntas escritas a mano. El conjunto de prueba de restaurante probablemente se genero de forma sintetica a partir del mismo esquema y el mismo patron de preguntas, por lo que el rendimiento real con usuarios finales es con toda probabilidad mucho mas bajo.
- Solo lectura: el modelo esta disenado para generar una unica consulta MySQL de lectura sobre un esquema concreto; no se documenta soporte para actualizaciones, multiples consultas ni otras bases de datos.
- Dependencia del esquema: el modelo requiere recibir las tablas necesarias en el prompt en el formato del entrenamiento. En la demo, una herramienta separada selecciona las tablas y acierta en el 93,3 % de las preguntas manuales; con menos tablas o formatos distintos el rendimiento cae.
- Nombres ajenos al contenido: el nombre del repositorio menciona mT5, pero el modelo es Qwen2.5-Coder-1.5B-Instruct con LoRA. No asumir caracteristicas de mT5 (tokenizador, contexto, arquitectura).
- Modelo base y tamano del repo: el repositorio ocupa 13,6 GB, coherente con la publicacion de multiples variantes de pesos (safetensors, GGUF y, presumiblemente, el adaptador LoRA). El recuento de parametros del Hub no esta verificado.
- Contexto: no se publica la longitud de contexto soportada; el entrenamiento descarto 429 ejemplos por ser demasiado largos, lo que sugiere que el esquema y las preguntas largas pueden quedar fuera de distribucion.
- Idiomas: la evaluacion con preguntas escritas a mano solo cubre 90 ejemplos; no hay medidas por idioma separadas, por lo que no se puede afirmar el rendimiento relativo en arabe estandar frente a dialecto yemeni o ingles.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct, cuya licencia no se detalla en la informacion proporcionada; conviene verificarla antes de uso en produccion.
- Riesgo de alucinacion de tablas y columnas: con un 87,33 % de validez de esquema en Spider, es habitual que el modelo invente columnas o nombres de tabla en dominios nuevos. Se recomienda validar las consultas contra el catalogo real antes de ejecutarlas.
- Evaluacion no verificada: todos los benchmarks del model-index figuran con `verified: false`; son cifras declaradas por el autor, ejecutadas en celdas del cuaderno de Kaggle y, segun la model card, bajo un regimen de evaluacion que incluye tablas similares que no siempre estan disponibles en produccion.
- Demo cuantizada: la demo publica usa una version de 4 bits y puede diferir de los resultados del modelo en precision completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/SakinaSaif/arabic-text2sql-restaurant
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SakinaSaif/arabic-text2sql-demo
- Cuaderno de entrenamiento y evaluacion: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql/blob/main/Text_to_SQL.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Archivo de resultados de evaluacion (mencionado en la model card): `evaluation_results.csv` en el repositorio
- Curva de perdida (mencionada en la model card): `loss_curve.png` en el repositorio
- Paper, blog o repositorio adicional: no disponibles en la informacion proporcionada
